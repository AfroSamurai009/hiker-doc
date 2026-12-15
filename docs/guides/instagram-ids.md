---
title: Instagram IDs
description: The identifiers HikerAPI endpoints take and return - username, user pk, media pk, media id, shortcode - how to convert them, and how to keep big IDs intact in JavaScript.
search:
  boost: 2
---

# Instagram IDs

Instagram names the same thing in several ways. This page shows which identifier each parameter expects and how to get one from another.

## Users

| Identifier | Example | Where you see it |
|------------|---------|------------------|
| Username | `natgeo` | Profile URL: `instagram.com/natgeo/`. Can be changed by the owner |
| User ID, `pk` | `787132` | `pk` field of a user. Never changes |

Parameters named `user_id` take the `pk`. Endpoints with `by/username` in the path take the username, without the `@`.

A username can change, a `pk` cannot. Look up the `pk` once and store it:

```bash
curl -H "x-access-key: YOUR_TOKEN" \
  "https://api.hikerapi.com/v1/user/by/username?username=natgeo"
```

```json
{"pk": 787132, "username": "natgeo", "full_name": "National Geographic"}
```

The answer above is cut to three fields.

## Posts and reels

| Identifier | Example | Where you see it |
|------------|---------|------------------|
| Shortcode, `code` | `DRqAYKuAIUx` | Post URL: `instagram.com/p/DRqAYKuAIUx/` or `instagram.com/reel/DRqAYKuAIUx/` |
| Media ID, `pk` | `3776832898280228145` | `pk` field of a media object |
| Full media ID, `id` | `3776832898280228145_787132` | `id` field: the media `pk`, an underscore and the author's user `pk` |

Parameters named `id`, `media_id` and `pk` on media endpoints take the media `pk`. [`/v1/media/by/id`](../api-reference/v1/media.md#get-v1mediabyid) accepts the full `id` as well.

Convert between them without fetching the whole post:

| From | To | Endpoint |
|------|----|----------|
| Shortcode | Media `pk` | [`/v1/media/pk/from/code`](../api-reference/v1/media.md#get-v1mediapkfromcode) |
| Post URL | Media `pk` | [`/v1/media/pk/from/url`](../api-reference/v1/media.md#get-v1mediapkfromurl) |
| Media `pk` | Shortcode | [`/v1/media/code/from/pk`](../api-reference/v1/media.md#get-v1mediacodefrompk) |

Or get the post itself by whatever you have: [`/v1/media/by/url`](../api-reference/v1/media.md#get-v1mediabyurl), [`/v1/media/by/code`](../api-reference/v1/media.md#get-v1mediabycode), [`/v1/media/by/id`](../api-reference/v1/media.md#get-v1mediabyid).

## Big numbers in JavaScript

A media `pk` has 19 digits. JavaScript numbers are exact only up to 16, so `JSON.parse` silently changes the last digits:

```javascript
JSON.parse('{"pk": 3776832898280228145}').pk;
// 3776832898280228400
```

The `/v1/` endpoints return big IDs as strings, so they are safe. The `/v2/` and `/v3/` endpoints return them as numbers by default. Add `safe_int=true` to get strings instead:

```bash
curl -H "x-access-key: YOUR_TOKEN" \
  "https://api.hikerapi.com/v2/media/info/by/code?code=DRqAYKuAIUx&safe_int=true"
```

Without the parameter the answer has `"pk": 3776832898280228145`, with it `"pk": "3776832898280228145"`.

Converting the number to a string in your own code is too late: it is already rounded when `JSON.parse` returns.

Python reads these numbers correctly. In Go decode into `int64` fields or use `json.Number`: a `map[string]interface{}` turns every number into a `float64` and rounds it the same way.

## Other objects

| Object | Identifier | Example |
|--------|------------|---------|
| Story | `pk`, or the URL `instagram.com/stories/<username>/<pk>/` | `3776832898280228145` |
| Highlight | `pk`, digits only. The `id` field adds a `highlight:` prefix | `18085475671830440` |
| Comment | `pk` | `17901801633335930` |
| Location | `pk` | `213131048` |
| Hashtag | Name without the `#` | `love` |
| Audio track | Track ID | `797665381922277` |

Share links of stories and highlights, the `instagram.com/s/...` URLs, do not show the ID. [`/v1/share/by/url`](../api-reference/v1/search.md#get-v1sharebyurl) resolves one to the `pk` and the type of what it points at. For a shared reel use [`/v1/share/reel/by/url`](../api-reference/v1/search.md#get-v1sharereelbyurl).

## Pass URLs safely

A URL passed as a parameter must be URL-encoded, otherwise its own `?` and `&` break the request. Let your HTTP client do it:

=== "curl"

    ```bash
    curl -G -H "x-access-key: YOUR_TOKEN" \
      --data-urlencode "url=https://www.instagram.com/p/DRqAYKuAIUx/" \
      "https://api.hikerapi.com/v1/media/by/url"
    ```

=== "Python requests"

    ```python
    requests.get(
        "https://api.hikerapi.com/v1/media/by/url",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"url": "https://www.instagram.com/p/DRqAYKuAIUx/"},
        timeout=30,
    )
    ```

=== "JavaScript"

    ```javascript
    const query = new URLSearchParams({ url: "https://www.instagram.com/p/DRqAYKuAIUx/" });
    await fetch(`https://api.hikerapi.com/v1/media/by/url?${query}`, {
      headers: { "x-access-key": "YOUR_TOKEN" },
    });
    ```
