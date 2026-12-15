---
title: "Hashtags endpoints (REST v1)"
description: "Get a hashtag by name: its ID and media count."
---

# Hashtags endpoints (REST v1)

Get a hashtag by name: its ID and media count.

Every endpoint is a `GET` request with your key in the `x-access-key` header ([Authentication](../../getting-started/authentication.md)) and answers with JSON. Errors are listed in [Response codes](../response-codes.md).

| Endpoint | What it does |
|----------|--------------|
| [`/v1/hashtag/by/name`](#get-v1hashtagbyname) | Hashtag by name: ID and number of posts |

## <span class="http-method">GET</span> `/v1/hashtag/by/name` { #get-v1hashtagbyname .endpoint data-toc-label="/v1/hashtag/by/name" }

Hashtag by name: ID and number of posts.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `name` | string | Yes | Please make sure to use a clean hashtag without any special symbols. **Good one**: love, sea, dog, 공구 **Bad one**: #dog, sea_., tanjung.., #공구. |

**Returns** a [`Hashtag`](../objects.md#hashtag) object.

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/v1/hashtag/by/name?name=love"
    ```

=== "Python SDK"

    ```python
    from hikerapi import Client

    cl = Client(token="YOUR_TOKEN")
    result = cl.hashtag_by_name_v1(name="love")
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/v1/hashtag/by/name",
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
      "https://api.hikerapi.com/v1/hashtag/by/name?name=love",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/Hashtags/hashtag_by_name_v1_hashtag_by_name_get){ .explorer-link target=_blank rel=noopener }

<details data-search-exclude>
<summary>Example response</summary>

```json
{
  "id": "17843826142012701",
  "name": "love",
  "media_count": 2147483647,
  "allow_following": false,
  "profile_pic_url": null
}
```

</details>

## Deprecated endpoints

Use the alternative named for each endpoint. Retired endpoints answer **410 Gone** and are never charged, see [Response codes](../response-codes.md). The rest still work and will be removed in a future version.

### <del><span class="http-method">GET</span> `/v1/hashtag/medias/top/chunk`</del> { #get-v1hashtagmediastopchunk .endpoint data-toc-label="/v1/hashtag/medias/top/chunk" }

!!! warning
    Gone: use [`/g2/hashtag/medias`](../gql/index.md#get-g2hashtagmedias)

### <del><span class="http-method">GET</span> `/v1/hashtag/medias/clips`</del> { #get-v1hashtagmediasclips .endpoint data-toc-label="/v1/hashtag/medias/clips" }

!!! warning
    Gone: use [`/g2/hashtag/medias`](../gql/index.md#get-g2hashtagmedias) (reels and posts)

### <del><span class="http-method">GET</span> `/v1/hashtag/medias/clips/chunk`</del> { #get-v1hashtagmediasclipschunk .endpoint data-toc-label="/v1/hashtag/medias/clips/chunk" }

!!! warning
    Gone: use [`/g2/hashtag/medias`](../gql/index.md#get-g2hashtagmedias) (reels and posts)

### <del><span class="http-method">GET</span> `/v1/hashtag/medias/recent`</del> { #get-v1hashtagmediasrecent .endpoint data-toc-label="/v1/hashtag/medias/recent" }

!!! warning
    Gone: Instagram closed the recent tab, no replacement

### <del><span class="http-method">GET</span> `/v1/hashtag/medias/recent/chunk`</del> { #get-v1hashtagmediasrecentchunk .endpoint data-toc-label="/v1/hashtag/medias/recent/chunk" }

!!! warning
    Gone: Instagram closed the recent tab, no replacement

### <del><span class="http-method">GET</span> `/v1/hashtag/medias/top`</del> { #get-v1hashtagmediastop .endpoint data-toc-label="/v1/hashtag/medias/top" }

!!! warning
    Gone: use [`/g2/hashtag/medias`](../gql/index.md#get-g2hashtagmedias)

### <del><span class="http-method">GET</span> `/v1/hashtag/medias/top/recent/chunk`</del> { #get-v1hashtagmediastoprecentchunk .endpoint data-toc-label="/v1/hashtag/medias/top/recent/chunk" }

!!! warning
    Gone: Instagram closed the recent tab, no replacement

---

New to HikerAPI? [Get an API key](https://hikerapi.com/p/7it8oc2i?utm_source=docs&utm_medium=cta&utm_content=api-v1-hashtags){ target=_blank } with 100 free requests.
