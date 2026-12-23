"""FUZZY configuration."""

from dataclasses import dataclass, field


@dataclass(slots=True)
class ScanConfig:
    """Settings for one controlled laboratory scan."""

    concurrency: int = 10
    per_host_concurrency: int = 5

    timeout: float = 10.0
    queue_size: int = 100

    method: str = "GET"
    user_agent: str = "FUZZY/1.0 (Authorized Lab Scanner)"

    headers: dict[str, str] = field(default_factory=dict)

    request_interval: float = 0.0

    def validate(self) -> None:
        """Validate resource limits and request settings."""

        if not 1 <= self.concurrency <= 100:
            raise ValueError("Concurrency must be between 1 and 100.")

        if not 1 <= self.per_host_concurrency <= self.concurrency:
            raise ValueError(
                "Per-host concurrency must be between 1 and total concurrency."
            )

        if not 1 <= self.queue_size <= 10000:
            raise ValueError("Queue size must be between 1 and 10000.")

        if not 0.1 <= self.timeout <= 120:
            raise ValueError("Timeout must be between 0.1 and 120 seconds.")

        if self.method not in {"GET", "HEAD"}:
            raise ValueError("Only GET and HEAD are supported.")

        if not 0 <= self.request_interval <= 60:
            raise ValueError("Request interval must be between 0 and 60.")
