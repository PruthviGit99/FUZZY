"""Bounded asynchronous work scheduling."""

import asyncio
from collections.abc import AsyncIterator, Awaitable, Callable
from typing import TypeVar

T = TypeVar("T")


async def bounded_map(
    items: AsyncIterator[T],
    worker: Callable[[T], Awaitable[None]],
    *,
    workers: int,
    queue_size: int,
) -> None:
    """Process an asynchronous input stream using bounded workers."""

    queue: asyncio.Queue[T | None] = asyncio.Queue(maxsize=queue_size)

    async def producer() -> None:
        async for item in items:
            await queue.put(item)

        for _ in range(workers):
            await queue.put(None)

    async def consumer() -> None:
        while True:
            item = await queue.get()

            try:
                if item is None:
                    return

                await worker(item)
            finally:
                queue.task_done()

    async with asyncio.TaskGroup() as group:
        group.create_task(producer())

        for _ in range(workers):
            group.create_task(consumer())
