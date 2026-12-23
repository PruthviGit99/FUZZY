"""Response filtering."""

from dataclasses import dataclass, field

from fuzzy.models import Finding


@dataclass(slots=True)
class FilterConfig:
    """Response inclusion and exclusion settings."""

    include_status: set[int] = field(default_factory=set)
    exclude_status: set[int] = field(default_factory=set)

    min_size: int | None = None
    max_size: int | None = None

    min_content_length: int | None = None
    max_content_length: int | None = None

    include_content_types: tuple[str, ...] = ()
    exclude_content_types: tuple[str, ...] = ()


def matches_filters(
    finding: Finding,
    config: FilterConfig,
) -> bool:
    """Return True when a finding passes all configured filters."""

    if finding.status is None:
        return False

    status = finding.status
    size = finding.response_size
    length = finding.content_length
    content_type = finding.content_type.lower()

    if config.include_status and status not in config.include_status:
        return False

    if status in config.exclude_status:
        return False

    if config.min_size is not None and size < config.min_size:
        return False

    if config.max_size is not None and size > config.max_size:
        return False

    if config.min_content_length is not None:
        if length is None or length < config.min_content_length:
            return False

    if config.max_content_length is not None:
        if length is None or length > config.max_content_length:
            return False

    if config.include_content_types:
        if not any(
            item.lower() in content_type for item in config.include_content_types
        ):
            return False

    if any(item.lower() in content_type for item in config.exclude_content_types):
        return False

    return True
