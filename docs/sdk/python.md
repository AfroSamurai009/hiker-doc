# Python SDK

Official Python client for HikerAPI. Sync and async support.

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

```python
cl = Client(token="YOUR_TOKEN")
all_followers = {}
end_cursor = None

while True:
    chunk, end_cursor = cl.user_followers_chunk_gql(
        user_id="173560420", end_cursor=end_cursor
    )
    all_followers.update({u["pk"]: u for u in chunk})
    if not end_cursor:
        break
```

## Method naming

SDK methods map 1:1 to API endpoints:

| Endpoint | Method |
|----------|--------|
| `GET /v1/user/by/username` | `cl.user_by_username_v1()` |
| `GET /g2/user/followers` | `cl.user_followers_g2()` |
| `GET /gql/user/followers/chunk` | `cl.user_followers_chunk_gql()` |

Pattern: `endpoint_path_version()` — see [API Reference](../api-reference/v1/index.md) for all endpoints.

## Source code

- PyPI: [hikerapi](https://pypi.org/project/hikerapi/) — the latest version and changelog
