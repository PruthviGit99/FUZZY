"""Response filter tests."""

from fuzzy.filters import FilterConfig, matches_filters
from fuzzy.models import Finding


def sample():
    return Finding(
        target="localhost",
        url="http://localhost/admin",
        status=200,
        response_size=120,
        content_length=120,
        content_type="text/html",
        response_time=0.02,
        redirect=None,
    )


def test_status_filter():
    assert matches_filters(
        sample(),
        FilterConfig(include_status={200}),
    )


def test_excluded_status():
    assert not matches_filters(
        sample(),
        FilterConfig(exclude_status={200}),
    )


def test_size_filter():
    assert matches_filters(
        sample(),
        FilterConfig(min_size=100, max_size=200),
    )


def test_content_type_filter():
    assert matches_filters(
        sample(),
        FilterConfig(include_content_types=("html",)),
    )


def test_wrong_content_type():
    assert not matches_filters(
        sample(),
        FilterConfig(include_content_types=("application/json",)),
    )
