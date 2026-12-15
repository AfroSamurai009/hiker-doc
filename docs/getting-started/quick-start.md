---
title: Quick start
description: Create a HikerAPI key and fetch your first Instagram profile with curl, Python or JavaScript, then get the next page of a list.
search:
  boost: 2
---

# Quick start

Create an API key and fetch an Instagram profile. You need a terminal and about five minutes.

## 1. Get your API key

1. [Sign up at hikerapi.com](https://hikerapi.com/p/7it8oc2i?utm_source=docs&utm_medium=cta&utm_content=quickstart-signup){ target=_blank }. No credit card is needed.
2. Complete the Telegram verification step shown during signup.
3. Copy your key from the [Tokens page](https://hikerapi.com/tokens){ target=_blank }.

A new account has **100 free requests** at 1 request per second.

Put the key into an environment variable, so it stays out of your code:

```bash
export HIKERAPI_TOKEN="paste-your-key-here"
```

## 2. Make a request

=== "curl"

    ```bash
    curl -H "x-access-key: $HIKERAPI_TOKEN" \
      "https://api.hikerapi.com/v1/user/by/username?username=cristiano"
    ```

=== "Python SDK"

    ```bash
    pip install hikerapi
    ```

    ```python
    from hikerapi import Client

    cl = Client()  # reads HIKERAPI_TOKEN
    user = cl.user_by_username_v1("cristiano")
    print(user["pk"], user["follower_count"])
    ```

=== "Python requests"

    ```bash
    pip install requests
    ```

    ```python
    import os

    import requests

    response = requests.get(
        "https://api.hikerapi.com/v1/user/by/username",
        headers={"x-access-key": os.environ["HIKERAPI_TOKEN"]},
        params={"username": "cristiano"},
        timeout=30,
    )
    response.raise_for_status()
    user = response.json()
    print(user["pk"], user["follower_count"])
    ```

=== "JavaScript"

    Node.js 18 or newer, saved as `first.mjs` and run with `node first.mjs`. Call the API from your server, never from a web page: the key would be visible to every visitor.

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/v1/user/by/username?username=cristiano",
      { headers: { "x-access-key": process.env.HIKERAPI_TOKEN } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const user = await response.json();
    console.log(user.pk, user.follower_count);
    ```

## 3. Read the answer { #3-example-response }

The API answers `200` with a JSON object. These are some of its fields:

```json
{
  "pk": 173560420,
  "username": "cristiano",
  "full_name": "Cristiano Ronaldo",
  "is_private": false,
  "is_verified": true,
  "media_count": 4169,
  "follower_count": 679338327,
  "following_count": 642
}
```

`pk` is the user ID. Most other endpoints take it as `user_id`. The full list of fields is in [Objects](../api-reference/objects.md#user).

### If it did not work

| Status | Answer | What to do |
|--------|--------|------------|
| `401` | `{"state": false, "error": "Unauthorized request: ..."}` | The key is missing or wrong. Check the `x-access-key` header and that `HIKERAPI_TOKEN` is set in this terminal |
| `402` | `{"state": false, "error": "Top up your account ...", "exc_type": "InsufficientFunds"}` | The free requests are used up. [Add funds](https://hikerapi.com/billing){ target=_blank } |
| `404` | `{"detail": "...", "exc_type": "UserNotFound"}` | No such account. Check the username |
| `429` | `{"state": false, "error": "Too many requests", "exc_type": "RateLimited"}` | Too fast for your limit. Wait a second and repeat |

All codes are in [Response codes](../api-reference/response-codes.md).

## 4. Get a list, page by page { #4-paginate-through-followers }

List endpoints return one page per call, together with a cursor for the next one. This takes the first two pages of a user's posts. Each page is one request.

=== "Python SDK"

    ```python
    from hikerapi import Client

    cl = Client()

    first = cl.user_medias_g2(user_id="173560420")
    second = cl.user_medias_g2(user_id="173560420", next_page_id=first["next_page_id"])

    for page in (first, second):
        for post in page["response"]["items"]:
            print(post["code"], post["like_count"])
    ```

=== "curl"

    ```bash
    # First page
    curl -H "x-access-key: $HIKERAPI_TOKEN" \
      "https://api.hikerapi.com/g2/user/medias?user_id=173560420"

    # Next page: copy next_page_id from the first answer
    curl -G -H "x-access-key: $HIKERAPI_TOKEN" \
      --data-urlencode "next_page_id=PASTE_IT_HERE" \
      "https://api.hikerapi.com/g2/user/medias?user_id=173560420"
    ```

The cursor has a different name on some endpoints. [Pagination](../guides/pagination.md) lists them all.

## What's next

- [Find the endpoint for your task](../api-reference/index.md#find-an-endpoint-by-task) among the {{ endpoint_count }} in the API reference
- [Instagram IDs](../guides/instagram-ids.md): usernames, `pk`, shortcodes and how to convert them
- [Rate limits](../guides/rate-limits.md) and [request costs](../guides/request-costs.md) before you run a big job
- [Python](../sdk/python.md) and [JavaScript](../sdk/javascript.md) clients
- [Export profiles to CSV](../sdk/python.md#export-profiles-to-csv) with the Python client
{ #5-export-to-csv }
