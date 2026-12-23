"""Asynchronous engine tests."""

from collections.abc import AsyncIterator

import pytest

from fuzzy.config import ScanConfig
from fuzzy.engine import FuzzyEngine
from fuzzy.exceptions import TargetValidationError
from fuzzy.filters import FilterConfig


async def words() -> AsyncIterator[str]:
    for word in ["admin", "missing", "redirect"]:
        yield word


@pytest.mark.asyncio
async def test_engine_discovers_local_paths(mock_server):
    engine = FuzzyEngine(
        ScanConfig(concurrency=2, per_host_concurrency=1),
        FilterConfig(),
    )

    findings = await engine.scan(
        f"{mock_server}/FUZZ",
        words(),
    )

    assert len(findings) == 3
    assert engine.statistics.completed == 3
    assert engine.statistics.failed == 0


@pytest.mark.asyncio
async def test_redirect_is_reported_not_followed(mock_server):
    engine = FuzzyEngine(ScanConfig())

    findings = await engine.scan(
        f"{mock_server}/FUZZ",
        _single("redirect"),
    )

    assert findings[0].status == 302
    assert findings[0].redirect == "/admin"


async def _single(word: str) -> AsyncIterator[str]:
    yield word


@pytest.mark.asyncio
async def test_invalid_external_target_rejected():
    engine = FuzzyEngine(ScanConfig())

    with pytest.raises(TargetValidationError):
        await engine.scan(
            "http://8.8.8.8/FUZZ",
            _single("admin"),
        )


@pytest.mark.asyncio
async def test_concurrency_configuration():
    config = ScanConfig(
        concurrency=5,
        per_host_concurrency=2,
    )

    config.validate()

    assert config.concurrency == 5
    assert config.per_host_concurrency == 2
