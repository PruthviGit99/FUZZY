"""Strict validation for local laboratory targets."""

import asyncio
import ipaddress
import socket
from urllib.parse import urlsplit, urlunsplit

from fuzzy.exceptions import TargetValidationError


def validate_url_syntax(url: str) -> str:
    """Validate URL syntax and return its normalized representation."""

    try:
        parsed = urlsplit(url)
        port = parsed.port
    except ValueError as exc:
        raise TargetValidationError("Invalid URL or port.") from exc

    if parsed.scheme not in {"http", "https"}:
        raise TargetValidationError("Only HTTP and HTTPS are supported.")

    if not parsed.hostname:
        raise TargetValidationError("URL must contain a hostname.")

    if parsed.username or parsed.password:
        raise TargetValidationError("Embedded credentials are prohibited.")

    if port is not None and not 1 <= port <= 65535:
        raise TargetValidationError("Invalid port.")

    return urlunsplit(parsed)


async def validate_target(url: str) -> str:
    """Ensure the target resolves exclusively to loopback addresses."""

    normalized = validate_url_syntax(url)
    parsed = urlsplit(normalized)
    hostname = parsed.hostname

    if hostname is None:
        raise TargetValidationError("Missing hostname.")

    try:
        address = ipaddress.ip_address(hostname)
        if not address.is_loopback:
            raise TargetValidationError("Only loopback IP addresses are permitted.")
        return normalized
    except ValueError:
        pass

    if hostname.lower() == "localhost":
        return normalized

    try:
        loop = asyncio.get_running_loop()
        records = await loop.getaddrinfo(
            hostname,
            parsed.port or (443 if parsed.scheme == "https" else 80),
            family=socket.AF_UNSPEC,
            type=socket.SOCK_STREAM,
        )
    except OSError as exc:
        raise TargetValidationError(f"DNS resolution failed for {hostname}.") from exc

    addresses: set[str] = set()

    for record in records:
        sockaddr = record[4]

        if not isinstance(sockaddr, tuple) or not sockaddr:
            raise TargetValidationError("DNS returned an invalid socket address.")

        hostname_address = sockaddr[0]

        if not isinstance(hostname_address, str):
            raise TargetValidationError("DNS returned an invalid hostname address.")

        addresses.add(hostname_address.split("%", 1)[0])

    if not addresses:
        raise TargetValidationError("Hostname returned no addresses.")

    for item in addresses:
        try:
            address = ipaddress.ip_address(item)
        except ValueError as exc:
            raise TargetValidationError("DNS returned an invalid address.") from exc

        if address.is_loopback or address.is_private:
            raise TargetValidationError(
                "Public IP requires an authorized assessment scope."
            )

    return normalized
