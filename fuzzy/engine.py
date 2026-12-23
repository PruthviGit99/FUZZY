"""Asynchronous FUZZY discovery engine."""

import asyncio
import time
from collections.abc import AsyncIterator, Callable
from urllib.parse import urlsplit

import aiohttp

from fuzzy.config import ScanConfig
from fuzzy.exceptions import TargetValidationError
from fuzzy.filters import FilterConfig, matches_filters
from fuzzy.models import Finding, ScanRequest, ScanStatistics
from fuzzy.scheduler import bounded_map
from fuzzy.validators import validate_target


class FuzzyEngine:
    """Run controlled discovery against validated local targets."""

    def __init__(
        self,
        config: ScanConfig,
        filters: FilterConfig | None = None,
    ) -> None:
        config.validate()

        self.config = config
        self.filters = filters or FilterConfig()

        self.statistics = ScanStatistics()
        self.results: list[Finding] = []

        self._result_lock = asyncio.Lock()
        self._host_semaphores: dict[str, asyncio.Semaphore] = {}

    def _host_semaphore(self, url: str) -> asyncio.Semaphore:
        """Get the semaphore for a URL's hostname."""

        hostname = urlsplit(url).hostname or ""

        if hostname not in self._host_semaphores:
            self._host_semaphores[hostname] = asyncio.Semaphore(
                self.config.per_host_concurrency
            )

        return self._host_semaphores[hostname]

    async def _requests(
        self,
        template: str,
        words: AsyncIterator[str],
        placeholder: str,
        target: str,
    ) -> AsyncIterator[ScanRequest]:
        """Generate requests from a word stream."""

        if not placeholder or placeholder not in template:
            raise ValueError("Placeholder must appear in the URL template.")

        async for word in words:
            url = template.replace(placeholder, word)

            yield ScanRequest(
                url=url,
                word=word,
                target=target,
            )

    async def _process(
        self,
        request: ScanRequest,
        session: aiohttp.ClientSession,
        on_result: Callable[[Finding], None] | None = None,
    ) -> None:
        """Perform and record one HTTP request."""

        started = time.perf_counter()

        finding: Finding

        try:
            # Validate every substituted URL, not just its template.
            await validate_target(request.url)

            semaphore = self._host_semaphore(request.url)

            async with semaphore:
                if self.config.request_interval:
                    await asyncio.sleep(self.config.request_interval)

                async with session.request(
                    self.config.method,
                    request.url,
                    allow_redirects=False,
                ) as response:
                    body = await response.read()

                    finding = Finding(
                        target=request.target,
                        url=request.url,
                        status=response.status,
                        response_size=len(body),
                        content_length=response.content_length,
                        content_type=response.headers.get("Content-Type", ""),
                        response_time=time.perf_counter() - started,
                        redirect=response.headers.get("Location"),
                    )

        except asyncio.CancelledError:
            raise

        except (
            TargetValidationError,
            aiohttp.ClientError,
            TimeoutError,
            OSError,
            ValueError,
        ) as exc:
            finding = Finding(
                target=request.target,
                url=request.url,
                status=None,
                response_size=0,
                content_length=None,
                content_type="",
                response_time=time.perf_counter() - started,
                redirect=None,
                error=str(exc),
            )

        async with self._result_lock:
            if on_result is not None:
                on_result(finding)

            self.statistics.completed += 1

            if finding.error:
                self.statistics.failed += 1
            elif matches_filters(finding, self.filters):
                self.results.append(finding)
                self.statistics.findings += 1

    async def scan(
        self,
        template: str,
        words: AsyncIterator[str],
        *,
        placeholder: str = "FUZZ",
        on_result: Callable[[Finding], None] | None = None,
    ) -> list[Finding]:
        """Run a scan against one validated local URL template."""

        if not placeholder or placeholder not in template:
            raise ValueError("Invalid URL placeholder.")

        await validate_target(template.replace(placeholder, "validation"))

        self.results.clear()
        self.statistics = ScanStatistics()
        self.statistics.started_at = time.perf_counter()

        target = urlsplit(template).netloc

        timeout = aiohttp.ClientTimeout(total=self.config.timeout)

        connector = aiohttp.TCPConnector(
            limit=self.config.concurrency,
            limit_per_host=self.config.per_host_concurrency,
            ttl_dns_cache=60,
        )

        headers = {
            "User-Agent": self.config.user_agent,
            **self.config.headers,
        }

        try:
            async with aiohttp.ClientSession(
                timeout=timeout,
                connector=connector,
                headers=headers,
                trust_env=False,
            ) as session:
                requests = self._requests(
                    template,
                    words,
                    placeholder,
                    target,
                )

                await bounded_map(
                    requests,
                    lambda request: self._process(request, session, on_result),
                    workers=self.config.concurrency,
                    queue_size=self.config.queue_size,
                )

        except asyncio.CancelledError:
            raise

        finally:
            self.statistics.elapsed = time.perf_counter() - self.statistics.started_at

        return list(self.results)
