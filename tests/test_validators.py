"""Target validation tests."""

import pytest

from fuzzy.exceptions import TargetValidationError
from fuzzy.validators import validate_url_syntax


def test_localhost_allowed():
    assert validate_url_syntax("http://localhost:8000/FUZZ")


def test_loopback_allowed():
    assert validate_url_syntax("http://127.0.0.1:8000/FUZZ")


def test_public_address_rejected_syntax_stage_is_async():
    from fuzzy.validators import validate_target

    async def check():
        with pytest.raises(TargetValidationError):
            await validate_target("http://8.8.8.8/FUZZ")

    import asyncio

    asyncio.run(check())


def test_unsupported_scheme():
    with pytest.raises(TargetValidationError):
        validate_url_syntax("ftp://localhost/file")


def test_embedded_credentials_rejected():
    with pytest.raises(TargetValidationError):
        validate_url_syntax("http://user:pass@localhost/")
