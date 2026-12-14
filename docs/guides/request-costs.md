---
title: Request costs
description: How HikerAPI counts requests, which endpoints take more than one, how force=true lowers the cost and which responses are free.
---

# Request costs

Your balance is counted in requests. Most endpoints take **1 request** per call. A few do extra work for you, such as looking up a user ID by username or checking that the account is public, and take 2 or 3.

## See what a call cost

Every response carries the number in the `x-hiker-info` header:

```bash
curl -s -o /dev/null -D - -H "x-access-key: YOUR_TOKEN" \
  "https://api.hikerapi.com/v1/user/stories?user_id=787132" | grep -i x-hiker-info
```

```
x-hiker-info: {"reqs":2}
```

## Endpoints that take more than one request { #multi-request-endpoints }

| Endpoint | Requests per call | With `force=true` |
|----------|-------------------|-------------------|
| [`/a2/user`](../api-reference/v2/user.md#get-a2user) | 2 | — |
| [`/g2/user/followers/search`](../api-reference/gql/index.md#get-g2userfollowerssearch) | 2 | 1 |
| [`/g2/user/following/search`](../api-reference/gql/index.md#get-g2userfollowingsearch) | 2 | 1 |
| [`/gql/user/followers/chunk`](../api-reference/gql/index.md#get-gqluserfollowerschunk) | 2 | 1 |
| [`/gql/user/following/chunk`](../api-reference/gql/index.md#get-gqluserfollowingchunk) | 2 | 1 |
| [`/v1/user/highlights`](../api-reference/v1/highlights.md#get-v1userhighlights) | 2 | 1 |
| [`/v1/user/highlights/by/username`](../api-reference/v1/highlights.md#get-v1userhighlightsbyusername) | 3 | 2 |
| [`/v1/user/search/followers`](../api-reference/v1/user.md#get-v1usersearchfollowers) | 2 | 1 |
| [`/v1/user/search/following`](../api-reference/v1/user.md#get-v1usersearchfollowing) | 2 | 1 |
| [`/v1/user/stories`](../api-reference/v1/stories.md#get-v1userstories) | 2 | 1 |
| [`/v2/user/explore/businesses/by/id`](../api-reference/v2/user.md#get-v2userexplorebusinessesbyid) | 2 | — |
| [`/v2/user/highlights`](../api-reference/v2/user.md#get-v2userhighlights) | 2 | 1 |
| [`/v2/user/highlights/by/username`](../api-reference/v2/user.md#get-v2userhighlightsbyusername) | 3 | 2 |
| [`/v2/user/stories`](../api-reference/v2/user.md#get-v2userstories) | 2 | 1 |
| [`/v2/user/stories/by/username`](../api-reference/v2/user.md#get-v2userstoriesbyusername) | 3 | 2 |

[`/g2/hashtag/medias`](../api-reference/gql/index.md#get-g2hashtagmedias) usually takes 1 request and sometimes 2: its description in the reference explains when.

## `force=true`: skip the privacy check { #force-mode-skip-privacy-checks }

Endpoints with a `force` parameter first check that the account is not private. The check is one of the requests you pay for. Pass `force=true` when you already know the account is public: the check is skipped and the call takes one request less.

=== "With force (1 request)"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/v1/user/stories?user_id=787132&force=true"
    ```

=== "Without force (2 requests)"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/v1/user/stories?user_id=787132"
    ```

## What is charged and what is free

| Response | Charged |
|----------|---------|
| `200` | The cost of the endpoint: 1, 2 or 3 requests |
| `400`, `403`, `404` | 1 request, whatever the endpoint normally takes. The API did the work, the answer is "not found" or "private" |
| `401`, `402`, `410`, `422`, `429` | Free |
| `500`, `503`, `504` | Free |
| No answer: your timeout fired or the connection dropped | Unknown. The call may have finished on our side and been charged |
| [`/sys/balance`](../api-reference/system.md#get-sysbalance) | Free |

The `requests` number in [`/sys/balance`](../api-reference/system.md#get-sysbalance) goes down the moment a call arrives. If the call turns out to be free, the request comes back within seconds.

Prices per request and plans are on the [pricing page](https://hikerapi.com/pricing){ target=_blank rel=noopener }.
