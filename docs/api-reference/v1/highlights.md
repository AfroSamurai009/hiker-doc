---
title: "Highlights endpoints (REST v1)"
description: "List the story highlights of a user and get one highlight by URL."
---

# Highlights endpoints (REST v1)

List the story highlights of a user and get one highlight by URL.

Every endpoint is a `GET` request with your key in the `x-access-key` header ([Authentication](../../getting-started/authentication.md)) and answers with JSON. Errors are listed in [Response codes](../response-codes.md).

| Endpoint | What it does |
|----------|--------------|
| [`/v1/user/highlights`](#get-v1userhighlights) | Story highlights of a user by user ID |
| [`/v1/user/highlights/by/username`](#get-v1userhighlightsbyusername) | Story highlights of a user by username |
| [`/v1/highlight/by/url`](#get-v1highlightbyurl) | Highlight with its stories, by URL |

## <span class="http-method">GET</span> `/v1/user/highlights` { #get-v1userhighlights .endpoint data-toc-label="/v1/user/highlights" }

Story highlights of a user by user ID.

**Cost:** 2 requests per call, 1 with `force=true`. See [Request costs](../../guides/request-costs.md).

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `user_id` | string | Yes | User ID (`pk`), for example `787132` |
| `amount` | integer | No | Deprecated. Returns at most the first page; use /v2/user/highlights (page_id / next_page_id) to paginate. Default: `0` |
| `force` | boolean | No | Skip account privacy check |

**Returns** an array of [`Highlight`](../objects.md#highlight) objects.

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/v1/user/highlights?user_id=787132"
    ```

=== "Python SDK"

    ```python
    from hikerapi import Client

    cl = Client(token="YOUR_TOKEN")
    result = cl.user_highlights_v1(user_id="787132")
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/v1/user/highlights",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"user_id": "787132"},
        timeout=30,
    )
    response.raise_for_status()
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/v1/user/highlights?user_id=787132",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/User%20Profile/user_highlights_v1_user_highlights_get){ .explorer-link target=_blank rel=noopener }

<details data-search-exclude>
<summary>Example response</summary>

```json
[
  {
    "pk": "17983616051768088",
    "id": "highlight:17983616051768088",
    "latest_reel_media": 1766242839,
    "cover_media": {
      "crop_rect": null,
      "media_id": null,
      "upload_id": null,
      "cropped_image_version": {
        "height": 150,
        "scans_profile": "",
        "url": "https://scontent-lax3-1.cdninstagram.com/...",
        "width": 150
      },
      "full_image_version": null
    },
    "user": {
      "pk": "787132",
      "id": "787132",
      "username": "natgeo",
      "full_name": "National Geographic",
      "profile_pic_url": "https://scontent-lax7-1.cdninstagram.com/...",
      "profile_pic_url_hd": null,
      "is_private": false,
      "is_verified": true
    },
    "title": "Gift Guide",
    "created_at": "2025-12-04T11:06:31Z",
    "is_pinned_highlight": false,
    "media_count": 12,
    "media_ids": [],
    "items": []
  },
  {
    "pk": "18018069326790931",
    "id": "highlight:18018069326790931",
    "latest_reel_media": 1762870363,
    "cover_media": {
      "crop_rect": null,
      "media_id": null,
      "upload_id": null,
      "cropped_image_version": {
        "height": 150,
        "scans_profile": "",
        "url": "https://scontent-lax3-1.cdninstagram.com/...",
        "width": 150
      },
      "full_image_version": null
    },
    "user": {
      "pk": "787132",
      "id": "787132",
      "username": "natgeo",
      "full_name": "National Geographic",
      "profile_pic_url": "https://scontent-lax7-1.cdninstagram.com/...",
      "profile_pic_url_hd": null,
      "is_private": false,
      "is_verified": true
    },
    "title": "BOTW 2026",
    "created_at": "2025-10-21T13:07:47Z",
    "is_pinned_highlight": false,
    "media_count": 11,
    "media_ids": [],
    "items": []
  },
  {
    "pk": "17893209825281221",
    "id": "highlight:17893209825281221",
    "latest_reel_media": 1752840788,
    "cover_media": {
      "crop_rect": null,
      "media_id": null,
      "upload_id": null,
      "cropped_image_version": {
        "height": 150,
        "scans_profile": "",
        "url": "https://scontent-lax3-2.cdninstagram.com/...",
        "width": 150
      },
      "full_image_version": null
    },
    "user": {
      "pk": "787132",
      "id": "787132",
      "username": "natgeo",
      "full_name": "National Geographic",
      "profile_pic_url": "https://scontent-lax7-1.cdninstagram.com/...",
      "profile_pic_url_hd": null,
      "is_private": false,
      "is_verified": true
    },
    "title": "Limitless",
    "created_at": "2025-08-08T17:33:52Z",
    "is_pinned_highlight": false,
    "media_count": 11,
    "media_ids": [],
    "items": []
  }
]
```

</details>

## <span class="http-method">GET</span> `/v1/user/highlights/by/username` { #get-v1userhighlightsbyusername .endpoint data-toc-label="/v1/user/highlights/by/username" }

Story highlights of a user by username.

If speed is crucial, it's more efficient to use the by/id endpoint for quicker responses.

**Cost:** 3 requests per call, 2 with `force=true`. See [Request costs](../../guides/request-costs.md).

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `username` | string | Yes | Username without the `@` |
| `amount` | integer | No | Deprecated. Returns at most the first page; use /v2/user/highlights (page_id / next_page_id) to paginate. Default: `0` |
| `force` | boolean | No | Skip account privacy check |

**Returns** an array of [`Highlight`](../objects.md#highlight) objects.

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/v1/user/highlights/by/username?username=natgeo"
    ```

=== "Python SDK"

    ```python
    from hikerapi import Client

    cl = Client(token="YOUR_TOKEN")
    result = cl.user_highlights_by_username_v1(username="natgeo")
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/v1/user/highlights/by/username",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"username": "natgeo"},
        timeout=30,
    )
    response.raise_for_status()
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/v1/user/highlights/by/username?username=natgeo",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/User%20Profile/user_highlights_by_username_v1_user_highlights_by_username_get){ .explorer-link target=_blank rel=noopener }

<details data-search-exclude>
<summary>Example response</summary>

```json
[
  {
    "pk": "17983616051768088",
    "id": "highlight:17983616051768088",
    "latest_reel_media": 1766242839,
    "cover_media": {
      "crop_rect": null,
      "media_id": null,
      "upload_id": null,
      "cropped_image_version": {
        "height": 150,
        "scans_profile": "",
        "url": "https://scontent-dfw5-1.cdninstagram.com/...",
        "width": 150
      },
      "full_image_version": null
    },
    "user": {
      "pk": "787132",
      "id": "787132",
      "username": "natgeo",
      "full_name": "National Geographic",
      "profile_pic_url": "https://scontent-dfw6-1.cdninstagram.com/...",
      "profile_pic_url_hd": null,
      "is_private": false,
      "is_verified": true
    },
    "title": "Gift Guide",
    "created_at": "2025-12-04T11:06:31Z",
    "is_pinned_highlight": false,
    "media_count": 12,
    "media_ids": [],
    "items": []
  },
  {
    "pk": "18018069326790931",
    "id": "highlight:18018069326790931",
    "latest_reel_media": 1762870363,
    "cover_media": {
      "crop_rect": null,
      "media_id": null,
      "upload_id": null,
      "cropped_image_version": {
        "height": 150,
        "scans_profile": "",
        "url": "https://scontent-dfw6-1.cdninstagram.com/...",
        "width": 150
      },
      "full_image_version": null
    },
    "user": {
      "pk": "787132",
      "id": "787132",
      "username": "natgeo",
      "full_name": "National Geographic",
      "profile_pic_url": "https://scontent-dfw6-1.cdninstagram.com/...",
      "profile_pic_url_hd": null,
      "is_private": false,
      "is_verified": true
    },
    "title": "BOTW 2026",
    "created_at": "2025-10-21T13:07:47Z",
    "is_pinned_highlight": false,
    "media_count": 11,
    "media_ids": [],
    "items": []
  },
  {
    "pk": "17893209825281221",
    "id": "highlight:17893209825281221",
    "latest_reel_media": 1752840788,
    "cover_media": {
      "crop_rect": null,
      "media_id": null,
      "upload_id": null,
      "cropped_image_version": {
        "height": 150,
        "scans_profile": "",
        "url": "https://scontent-dfw5-2.cdninstagram.com/...",
        "width": 150
      },
      "full_image_version": null
    },
    "user": {
      "pk": "787132",
      "id": "787132",
      "username": "natgeo",
      "full_name": "National Geographic",
      "profile_pic_url": "https://scontent-dfw6-1.cdninstagram.com/...",
      "profile_pic_url_hd": null,
      "is_private": false,
      "is_verified": true
    },
    "title": "Limitless",
    "created_at": "2025-08-08T17:33:52Z",
    "is_pinned_highlight": false,
    "media_count": 11,
    "media_ids": [],
    "items": []
  }
]
```

</details>

## <span class="http-method">GET</span> `/v1/highlight/by/url` { #get-v1highlightbyurl .endpoint data-toc-label="/v1/highlight/by/url" }

Highlight with its stories, by URL.

Attention! To work with /s/ links, call [`/v1/share/by/url`](search.md#get-v1sharebyurl) first

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `url` | string | Yes | URL of the highlight |

**Returns** a [`Highlight`](../objects.md#highlight) object.

=== "curl"

    ```bash
    curl -G -H "x-access-key: YOUR_TOKEN" \
      --data-urlencode "url=https://www.instagram.com/stories/highlights/18085475671830440/" \
      "https://api.hikerapi.com/v1/highlight/by/url"
    ```

=== "Python SDK"

    ```python
    from hikerapi import Client

    cl = Client(token="YOUR_TOKEN")
    result = cl.highlight_by_url_v1(url="https://www.instagram.com/stories/highlights/18085475671830440/")
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/v1/highlight/by/url",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"url": "https://www.instagram.com/stories/highlights/18085475671830440/"},
        timeout=30,
    )
    response.raise_for_status()
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const query = new URLSearchParams({ url: "https://www.instagram.com/stories/highlights/18085475671830440/" });
    const response = await fetch(
      `https://api.hikerapi.com/v1/highlight/by/url?${query}`,
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/Highlights/highlight_by_url_v1_highlight_by_url_get){ .explorer-link target=_blank rel=noopener }

<details data-search-exclude>
<summary>Example response (abridged: long lists and strings are cut)</summary>

```json
{
  "pk": "18085475671830440",
  "id": "highlight:18085475671830440",
  "latest_reel_media": 1773304526,
  "cover_media": {
    "cropped_image_version": {
      "width": 150,
      "height": 150,
      "url": "https://scontent-sjc6-1.cdninstagram.com/...",
      "scans_profile": ""
    },
    "crop_rect": [
      0.0,
      0.30167106,
      1.0
    ],
    "media_id": "3849652044117864571_75885841119",
    "full_image_version": null,
    "upload_id": null
  },
  "user": {
    "pk": "75885841119",
    "id": "75885841119",
    "username": "salwaaa_ki",
    "full_name": "𓆩سلوى 𓆪",
    "profile_pic_url": "https://scontent-sjc6-1.cdninstagram.com/...",
    "profile_pic_url_hd": null,
    "is_private": false,
    "is_verified": false
  },
  "title": "me 🦋",
  "created_at": "2025-11-26T06:32:13+00:00",
  "is_pinned_highlight": false,
  "media_count": 98,
  "media_ids": [
    3772053608293416704,
    3773586006193708855,
    3777839902093167269
  ],
  "items": [
    {
      "pk": "3772053608293416704",
      "id": "3772053608293416704_75885841119",
      "code": "DRZBsWEDz8A",
      "taken_at": "2025-11-23T07:44:11+00:00",
      "media_type": 2,
      "product_type": "story",
      "thumbnail_url": "https://scontent-sjc3-1.cdninstagram.com/...",
      "user": {
        "pk": "75885841119",
        "id": "75885841119",
        "username": null,
        "full_name": "",
        "profile_pic_url": null,
        "profile_pic_url_hd": null,
        "is_private": false,
        "is_verified": null
      },
      "video_url": "https://scontent-sjc3-1.cdninstagram.com/...",
      "video_duration": 20.014999389648438,
      "sponsor_tags": [],
      "mentions": [],
      "links": [],
      "hashtags": [],
      "locations": [],
      "stickers": [],
      "medias": []
    },
    {
      "pk": "3773586006193708855",
      "id": "3773586006193708855_75885841119",
      "code": "DReeHq0j583",
      "taken_at": "2025-11-25T10:28:38+00:00",
      "media_type": 2,
      "product_type": "story",
      "thumbnail_url": "https://scontent-sjc6-1.cdninstagram.com/...",
      "user": {
        "pk": "75885841119",
        "id": "75885841119",
        "username": null,
        "full_name": "",
        "profile_pic_url": null,
        "profile_pic_url_hd": null,
        "is_private": false,
        "is_verified": null
      },
      "video_url": "https://scontent-sjc6-1.cdninstagram.com/...",
      "video_duration": 20.038000106811523,
      "sponsor_tags": [],
      "mentions": [],
      "links": [],
      "hashtags": [],
      "locations": [],
      "stickers": [],
      "medias": []
    }
  ]
}
```

</details>

## Deprecated endpoints

Use the alternative named for each endpoint. Retired endpoints answer **410 Gone** and are never charged, see [Response codes](../response-codes.md). The rest still work and will be removed in a future version.

### <del><span class="http-method">GET</span> `/v1/highlight/by/id`</del> { #get-v1highlightbyid .endpoint data-toc-label="/v1/highlight/by/id" }

!!! warning
    Highlight By Id

---

New to HikerAPI? [Get an API key](https://hikerapi.com/p/7it8oc2i?utm_source=docs&utm_medium=cta&utm_content=api-v1-highlights){ target=_blank } with 100 free requests.
