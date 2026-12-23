
# FUZZY Architecture

## Overview

FUZZY uses an asynchronous producer-consumer architecture.

## Request lifecycle

1. Validate the local URL template.
2. Read words from the configured wordlist.
3. Substitute the selected placeholder.
4. Validate each resulting URL.
5. Add requests to a bounded queue.
6. Process requests with bounded workers.
7. Apply per-host concurrency controls.
8. Record response metadata.
9. Apply configured filters.
10. Export results.

## Resource management

- asyncio TaskGroup manages worker lifecycle.
- asyncio.Queue applies backpressure.
- asyncio.Semaphore limits per-host requests.
- aiohttp.ClientSession provides connection pooling.
- aiohttp.ClientTimeout limits request duration.

## Security

The initial implementation only accepts loopback destinations.

Redirects are recorded but not followed.

DNS destinations are checked before requests.

## Error handling

Transient network failures are recorded as failed requests.

Cancellation propagates to worker tasks.

The engine does not intentionally retry requests.

## Reporting

Results support JSON, JSONL and CSV.
