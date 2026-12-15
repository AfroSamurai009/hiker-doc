---
title: Python SDK
description: Official Python client for HikerAPI with sync and async classes. Installation, first request, pagination, error handling and a CSV export recipe.
---

# Python SDK

Official Python client for HikerAPI, with a sync and an async class.

## Installation

```bash
pip install hikerapi
```

## Quick start

```python
from hikerapi import Client

cl = Client(token="YOUR_TOKEN")

# Get user profile
user = cl.user_by_username_v1("cristiano")
print(user["follower_count"])  # 679338327

# Get user's recent media
page = cl.user_medias_g2(user_id=user["pk"])
for media in page["response"]["items"]:
    print(media["code"], media["like_count"])
```

`Client()` without arguments reads the key from the `HIKERAPI_TOKEN` environment variable. Requests time out after 10 seconds, change it with `Client(timeout=30)`.

## Async client

```python
import asyncio
from hikerapi import AsyncClient


async def main():
    cl = AsyncClient(token="YOUR_TOKEN")
    user = await cl.user_by_username_v1("cristiano")
    followers, end_cursor = await cl.user_followers_chunk_gql(user_id=user["pk"])
    print(f"Got {len(followers)} followers")


asyncio.run(main())
```

## Pagination

Every call returns one page. Pass the cursor of the previous page to get the next one, and limit the number of pages: each one is a request.

```python
cl = Client(token="YOUR_TOKEN")
posts = []
cursor = None

for _ in range(3):  # at most 3 pages = 3 requests
    page = cl.user_medias_g2(user_id="173560420", next_page_id=cursor)
    posts.extend(page["response"]["items"])
    cursor = page["next_page_id"]
    if not cursor:
        break

print(len(posts), "posts")
```

The cursor parameter is named differently on some methods, see [Pagination](../guides/pagination.md).

## Errors

The client does not raise on an HTTP error. It returns the error body as a dict, so check the answer before you use it:

```python
user = cl.user_by_username_v1("this_user_does_not_exist_9f3k2q")
if "exc_type" in user or "error" in user:
    print("Failed:", user)
    # Failed: {'detail': "We're sorry, we couldn't find that.", 'exc_type': 'UserNotFound'}
```

What each error means is in [Response codes](../api-reference/response-codes.md).

## Export profiles to CSV

```python
import csv
from hikerapi import Client

cl = Client(token="YOUR_TOKEN")
user_ids = ["173560420", "787132"]

with open("users.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=[
        "pk", "username", "full_name", "is_private",
        "is_verified", "follower_count", "following_count",
    ])
    writer.writeheader()
    for uid in user_ids:
        user = cl.user_by_id_v1(uid)
        writer.writerow({k: user.get(k) for k in writer.fieldnames})
```

## Method naming

SDK methods map 1:1 to API endpoints:

| Endpoint | Method |
|----------|--------|
| `GET /v1/user/by/username` | `cl.user_by_username_v1()` |
| `GET /g2/user/followers` | `cl.user_followers_g2()` |
| `GET /gql/user/followers/chunk` | `cl.user_followers_chunk_gql()` |

Pattern: `endpoint_path_version()`. Each endpoint in the [API reference](../api-reference/index.md) shows its method on the "Python SDK" tab.

## Source code

- PyPI: [hikerapi](https://pypi.org/project/hikerapi/) — the latest version and changelog
