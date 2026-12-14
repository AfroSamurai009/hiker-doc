---
title: Rate limits
description: HikerAPI limits requests per second per account. How to read your limit, pace requests and retry 429 and 5xx answers without losing data or money.
---

# Rate limits

Each account has a limit of requests per second. It is shared by all keys of the account.

## Limits by plan

| Plan | Price per request | Requests included | Rate limit |
|------|-------------------|-------------------|------------|
| **Free trial** | free | 100 | 1 per second |
| **Start** | $0.02 | 1,000 | 15 per second |
| **Standard** | $0.001 | 100,000 | 15 per second |
| **Business** | $0.00069 | 434,000 | 15 per second |
| **Ultra** | $0.0006 | ~1,000,000 | 15 per second |

Current plans and prices are on the [pricing page](https://hikerapi.com/p/7it8oc2i?utm_source=docs&utm_medium=cta&utm_content=rate-limits-pricing){ target=_blank }. Need more than 15 requests per second? [Contact us](../support/contacts.md) about a custom limit.

## Check your limit { #check-your-current-rate-limit }

```bash
curl -H "x-access-key: YOUR_TOKEN" "https://api.hikerapi.com/sys/balance"
```

The `rate` field of the answer is your limit in requests per second. The call is free.

## What happens over the limit { #handling-rate-limits }

The API first holds back a request that is over the limit, for up to about 15 seconds. If the limit is still exceeded after that, it answers **429 Too Many Requests** with a `Retry-After` header:

```json
{"state": false, "error": "Too many requests", "exc_type": "RateLimited"}
```

A `429` is not charged. So going over the limit costs you time, not money: requests get slower before they start to fail.

## How to stay under it

1. **Pace the requests.** Start at most `rate` requests per second. Limiting only the number of parallel requests is not enough: fast answers would still push you over.
2. **Retry `429` and `5xx`**, with a pause and a limit on the number of attempts.
3. **Do not retry the rest.** `401`, `402`, `404` and other `4xx` answers will not change, see [Response codes](../api-reference/response-codes.md#what-to-retry).

## Example: pace requests and retry { #example-async-with-rate-limiting }

```python
import asyncio
import os
import random
import time

import httpx

API = "https://api.hikerapi.com"
HEADERS = {"x-access-key": os.environ["HIKERAPI_TOKEN"]}
MAX_ATTEMPTS = 5


class Pacer:
    """Lets requests start one by one, at least 1/rate seconds apart."""

    def __init__(self, rate: float):
        self.interval = 1 / rate
        self.next_slot = time.monotonic()
        self.lock = asyncio.Lock()

    async def wait(self):
        # The lock is held while sleeping: the next task starts counting
        # from the moment this one was really let through.
        async with self.lock:
            delay = self.next_slot - time.monotonic()
            if delay > 0:
                await asyncio.sleep(delay)
            self.next_slot = time.monotonic() + self.interval


async def get(client: httpx.AsyncClient, pacer: Pacer, path: str, params: dict):
    for attempt in range(MAX_ATTEMPTS):
        await pacer.wait()
        try:
            response = await client.get(path, params=params)
        except httpx.TransportError:
            await asyncio.sleep(2**attempt + random.random())
            continue
        if response.status_code == 429 or response.status_code >= 500:
            pause = float(response.headers.get("retry-after", 2**attempt))
            await asyncio.sleep(pause + random.random())
            continue
        response.raise_for_status()  # 401, 402, 404...: a retry will not help
        return response.json()
    raise RuntimeError(f"{path}: gave up after {MAX_ATTEMPTS} attempts")


async def main():
    async with httpx.AsyncClient(base_url=API, headers=HEADERS, timeout=30) as client:
        balance = (await client.get("/sys/balance")).json()
        pacer = Pacer(balance["rate"])

        usernames = ["cristiano", "natgeo", "nasa"]
        users = await asyncio.gather(
            *(
                get(client, pacer, "/v1/user/by/username", {"username": name})
                for name in usernames
            )
        )
        for user in users:
            print(user["username"], user["follower_count"])


asyncio.run(main())
```

The same `Pacer` works for any number of tasks: they wait for their turn in one queue and are let through one at a time, so a pause in your program cannot release a burst of them at once.
