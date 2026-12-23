"""Shared pytest fixtures."""

import asyncio

import pytest
from aiohttp import web


@pytest.fixture
async def mock_server(unused_tcp_port: int):
    """Start a local mock HTTP server."""

    async def handler(request: web.Request) -> web.Response:
        if request.path == "/admin":
            return web.Response(text="admin panel")

        if request.path == "/redirect":
            raise web.HTTPFound(location="/admin")

        if request.path == "/missing":
            raise web.Response(status=404, text="not found")

        return web.Response(text="hello fuzzy")

    app = web.Application()
    app.router.add_route("*", "/{tail:.*}", handler)

    runner = web.AppRunner(app)
    await runner.setup()

    site = web.TCPSite(
        runner,
        "127.0.0.1",
        unused_tcp_port,
    )

    await site.start()

    try:
        yield f"http://127.0.0.1:{unused_tcp_port}"
    finally:
        await runner.cleanup()
        await asyncio.sleep(0)
