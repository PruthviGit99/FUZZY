"""Typed data models used by the FUZZY engine."""

from dataclasses import asdict, dataclass, field
from datetime import UTC, datetime
from typing import Any


@dataclass(frozen=True, slots=True)
class ScanRequest:
    """An individual discovery request."""

    url: str
    word: str
    target: str


@dataclass(slots=True)
class Finding:
    """A completed HTTP discovery result."""

    target: str
    url: str
    status: int | None
    response_size: int
    content_length: int | None
    content_type: str
    response_time: float
    redirect: str | None
    timestamp: str = field(default_factory=lambda: datetime.now(UTC).isoformat())
    error: str | None = None

    def to_dict(self) -> dict[str, Any]:
        """Return a JSON-serializable representation."""
        return asdict(self)


@dataclass(slots=True)
class ScanStatistics:
    """Mutable statistics owned by a scan."""

    completed: int = 0
    failed: int = 0
    findings: int = 0
    started_at: float = 0.0
    elapsed: float = 0.0
