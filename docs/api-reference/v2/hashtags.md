---
title: "Hashtags endpoints (REST v2)"
description: "Get a hashtag by name as Instagram returns it."
---

# Hashtags endpoints (REST v2)

Get a hashtag by name as Instagram returns it.

Every endpoint is a `GET` request with your key in the `x-access-key` header ([Authentication](../../getting-started/authentication.md)) and answers with JSON. Errors are listed in [Response codes](../response-codes.md).

| Endpoint | What it does |
|----------|--------------|
| [`/v2/hashtag/by/name`](#get-v2hashtagbyname) | Hashtag by name, as Instagram's full JSON |

## <span class="http-method">GET</span> `/v2/hashtag/by/name` { #get-v2hashtagbyname .endpoint data-toc-label="/v2/hashtag/by/name" }

Hashtag by name, as Instagram's full JSON.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `name` | string | Yes | Hashtag without the `#` |
| `safe_int` | boolean | No | Convert all big integers to strings |

**Returns** a JSON object as Instagram returns it. It has no fixed schema, see the example.

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/v2/hashtag/by/name?name=love"
    ```

=== "Python SDK"

    ```python
    from hikerapi import Client

    cl = Client(token="YOUR_TOKEN")
    result = cl.hashtag_by_name_v2(name="love")
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/v2/hashtag/by/name",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"name": "love"},
        timeout=30,
    )
    response.raise_for_status()
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/v2/hashtag/by/name?name=love",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/Hashtags/hashtag_by_name_v2_hashtag_by_name_get){ .explorer-link target=_blank rel=noopener }

<details data-search-exclude>
<summary>Example response</summary>

```json
{
  "id": "17843826142012701",
  "name": "love",
  "media_count": 2147483647,
  "allow_muting_story": true,
  "subtitle": null,
  "follow_button_text": null,
  "show_follow_drop_down": false,
  "formatted_media_count": "2.1B",
  "is_trending": false,
  "hide_use_hashtag_button": false,
  "status": "ok",
  "allow_following": false,
  "profile_pic_url": null
}
```

</details>

## Deprecated endpoints

Use the alternative named for each endpoint. Retired endpoints answer **410 Gone** and are never charged, see [Response codes](../response-codes.md). The rest still work and will be removed in a future version.

### <del><span class="http-method">GET</span> `/v2/hashtag/medias/top`</del> { #get-v2hashtagmediastop .endpoint data-toc-label="/v2/hashtag/medias/top" }

!!! warning
    Gone: use [`/g2/hashtag/medias`](../gql/index.md#get-g2hashtagmedias)

### <del><span class="http-method">GET</span> `/v2/hashtag/medias/recent`</del> { #get-v2hashtagmediasrecent .endpoint data-toc-label="/v2/hashtag/medias/recent" }

!!! warning
    Gone: Instagram closed the recent tab, no replacement

### <del><span class="http-method">GET</span> `/v2/hashtag/medias/clips`</del> { #get-v2hashtagmediasclips .endpoint data-toc-label="/v2/hashtag/medias/clips" }

!!! warning
    Gone: use [`/g2/hashtag/medias`](../gql/index.md#get-g2hashtagmedias) (reels and posts)

---

New to HikerAPI? [Get an API key](https://hikerapi.com/p/7it8oc2i?utm_source=docs&utm_medium=cta&utm_content=api-v2-hashtags){ target=_blank } with 100 free requests.
