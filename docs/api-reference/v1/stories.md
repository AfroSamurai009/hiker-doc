---
title: "Stories endpoints (REST v1)"
description: "Get the active stories of a user, a single story by ID or URL, and direct download links for story files."
---

# Stories endpoints (REST v1)

Get the active stories of a user, a single story by ID or URL, and direct download links for story files.

Every endpoint is a `GET` request with your key in the `x-access-key` header ([Authentication](../../getting-started/authentication.md)) and answers with JSON, except the download endpoints: they answer with the file. Errors are listed in [Response codes](../response-codes.md).

| Endpoint | What it does |
|----------|--------------|
| [`/v1/user/stories`](#get-v1userstories) | Active stories of a user by user ID |
| [`/v1/user/stories/by/username`](#get-v1userstoriesbyusername) | Active stories of a user by username |
| [`/v1/story/by/url`](#get-v1storybyurl) | Story by URL |
| [`/v1/story/by/id`](#get-v1storybyid) | Story by ID |
| [`/v1/story/download`](#get-v1storydownload) | Photo or video file of a story, by story ID |
| [`/v1/story/download/by/url`](#get-v1storydownloadbyurl) | Story file by the URL of the media file |
| [`/v1/story/download/by/story/url`](#get-v1storydownloadbystoryurl) | Story file by the URL of the story |

## <span class="http-method">GET</span> `/v1/user/stories` { #get-v1userstories .endpoint data-toc-label="/v1/user/stories" }

Active stories of a user by user ID.

**Cost:** 2 requests per call, 1 with `force=true`. See [Request costs](../../guides/request-costs.md).

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `user_id` | string | Yes | User ID (`pk`), for example `787132` |
| `amount` | integer | No | Maximum number of items to return. Default: `0` |
| `force` | boolean | No | Skip account privacy check |

**Returns** an array of [`Story`](../objects.md#story) objects.

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/v1/user/stories?user_id=787132"
    ```

=== "Python SDK"

    ```python
    from hikerapi import Client

    cl = Client(token="YOUR_TOKEN")
    result = cl.user_stories_v1(user_id="787132")
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/v1/user/stories",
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
      "https://api.hikerapi.com/v1/user/stories?user_id=787132",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/User%20Profile/user_stories_v1_user_stories_get){ .explorer-link target=_blank rel=noopener }

<details data-search-exclude>
<summary>Example response (abridged: long lists and strings are cut)</summary>

```json
[
  {
    "pk": "3870828041672894129",
    "id": "3870828041672894129_787132",
    "code": "DW38ZhqiKax",
    "taken_at": "2026-04-08T14:31:15Z",
    "media_type": 2,
    "product_type": "story",
    "thumbnail_url": "https://scontent-ord5-2.cdninstagram.com/...",
    "user": {
      "pk": "787132",
      "id": "787132",
      "username": "natgeo",
      "full_name": "National Geographic",
      "profile_pic_url": "https://scontent-ord5-2.cdninstagram.com/...",
      "profile_pic_url_hd": null,
      "is_private": false,
      "is_verified": true
    },
    "video_url": "https://scontent-ord5-3.cdninstagram.com/...",
    "video_duration": 14.965999603271484,
    "sponsor_tags": [
      {
        "pk": "304662892",
        "id": "304662892",
        "username": "prada",
        "full_name": "Prada",
        "profile_pic_url": "https://scontent-ord5-2.cdninstagram.com/...",
        "profile_pic_url_hd": null,
        "is_private": false,
        "is_verified": true
      }
    ],
    "mentions": [
      {
        "user": {
          "pk": "304662892",
          "id": "304662892",
          "username": "prada",
          "full_name": "Prada",
          "profile_pic_url": "https://scontent-ord5-2.cdninstagram.com/...",
          "profile_pic_url_hd": null,
          "is_private": false,
          "is_verified": true
        },
        "x": 0.0,
        "y": 0.0,
        "width": 0.0,
        "height": 0.0
      }
    ],
    "links": [],
    "hashtags": [],
    "locations": [],
    "stickers": [],
    "medias": []
  },
  {
    "pk": "3870828324352170239",
    "id": "3870828324352170239_787132",
    "code": "DW38do7iBj_",
    "taken_at": "2026-04-08T14:31:44Z",
    "media_type": 2,
    "product_type": "story",
    "thumbnail_url": "https://scontent-ord5-2.cdninstagram.com/...",
    "user": {
      "pk": "787132",
      "id": "787132",
      "username": "natgeo",
      "full_name": "National Geographic",
      "profile_pic_url": "https://scontent-ord5-2.cdninstagram.com/...",
      "profile_pic_url_hd": null,
      "is_private": false,
      "is_verified": true
    },
    "video_url": "https://scontent-ord5-3.cdninstagram.com/...",
    "video_duration": 14.965999603271484,
    "sponsor_tags": [
      {
        "pk": "304662892",
        "id": "304662892",
        "username": "prada",
        "full_name": "Prada",
        "profile_pic_url": "https://scontent-ord5-2.cdninstagram.com/...",
        "profile_pic_url_hd": null,
        "is_private": false,
        "is_verified": true
      }
    ],
    "mentions": [
      {
        "user": {
          "pk": "304662892",
          "id": "304662892",
          "username": "prada",
          "full_name": "Prada",
          "profile_pic_url": "https://scontent-ord5-2.cdninstagram.com/...",
          "profile_pic_url_hd": null,
          "is_private": false,
          "is_verified": true
        },
        "x": 0.0,
        "y": 0.0,
        "width": 0.0,
        "height": 0.0
      }
    ],
    "links": [],
    "hashtags": [],
    "locations": [],
    "stickers": [],
    "medias": []
  }
]
```

</details>

## <span class="http-method">GET</span> `/v1/user/stories/by/username` { #get-v1userstoriesbyusername .endpoint data-toc-label="/v1/user/stories/by/username" }

Active stories of a user by username.

If speed is crucial, it's more efficient to use the by/id endpoint for quicker responses.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `username` | string | Yes | Username without the `@` |
| `amount` | integer | No | Maximum number of items to return. Default: `0` |
| `force` | boolean | No | Skip account privacy check |

**Returns** an array of [`Story`](../objects.md#story) objects.

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/v1/user/stories/by/username?username=natgeo"
    ```

=== "Python SDK"

    ```python
    from hikerapi import Client

    cl = Client(token="YOUR_TOKEN")
    result = cl.user_stories_by_username_v1(username="natgeo")
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/v1/user/stories/by/username",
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
      "https://api.hikerapi.com/v1/user/stories/by/username?username=natgeo",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/User%20Profile/user_stories_by_username_v1_user_stories_by_username_get){ .explorer-link target=_blank rel=noopener }

<details data-search-exclude>
<summary>Example response (abridged: long lists and strings are cut)</summary>

```json
[
  {
    "pk": "3870828041672894129",
    "id": "3870828041672894129_787132",
    "code": "DW38ZhqiKax",
    "taken_at": "2026-04-08T14:31:15Z",
    "media_type": 2,
    "product_type": "story",
    "thumbnail_url": "https://scontent-sea5-1.cdninstagram.com/...",
    "user": {
      "pk": "787132",
      "id": "787132",
      "username": "natgeo",
      "full_name": "National Geographic",
      "profile_pic_url": "https://scontent-sea5-1.cdninstagram.com/...",
      "profile_pic_url_hd": null,
      "is_private": false,
      "is_verified": true
    },
    "video_url": "https://scontent-sea5-1.cdninstagram.com/...",
    "video_duration": 15.0,
    "sponsor_tags": [
      {
        "pk": "304662892",
        "id": "304662892",
        "username": "prada",
        "full_name": "Prada",
        "profile_pic_url": "https://scontent-sea5-1.cdninstagram.com/...",
        "profile_pic_url_hd": null,
        "is_private": false,
        "is_verified": true
      }
    ],
    "mentions": [
      {
        "user": {
          "pk": "304662892",
          "id": "304662892",
          "username": "prada",
          "full_name": "Prada",
          "profile_pic_url": "https://scontent-sea5-1.cdninstagram.com/...",
          "profile_pic_url_hd": null,
          "is_private": false,
          "is_verified": true
        },
        "x": 0.0,
        "y": 0.0,
        "width": 0.0,
        "height": 0.0
      }
    ],
    "links": [],
    "hashtags": [],
    "locations": [],
    "stickers": [],
    "medias": []
  },
  {
    "pk": "3870828324352170239",
    "id": "3870828324352170239_787132",
    "code": "DW38do7iBj_",
    "taken_at": "2026-04-08T14:31:44Z",
    "media_type": 2,
    "product_type": "story",
    "thumbnail_url": "https://scontent-sea5-1.cdninstagram.com/...",
    "user": {
      "pk": "787132",
      "id": "787132",
      "username": "natgeo",
      "full_name": "National Geographic",
      "profile_pic_url": "https://scontent-sea5-1.cdninstagram.com/...",
      "profile_pic_url_hd": null,
      "is_private": false,
      "is_verified": true
    },
    "video_url": "https://scontent-sea1-1.cdninstagram.com/...",
    "video_duration": 15.0,
    "sponsor_tags": [
      {
        "pk": "304662892",
        "id": "304662892",
        "username": "prada",
        "full_name": "Prada",
        "profile_pic_url": "https://scontent-sea5-1.cdninstagram.com/...",
        "profile_pic_url_hd": null,
        "is_private": false,
        "is_verified": true
      }
    ],
    "mentions": [
      {
        "user": {
          "pk": "304662892",
          "id": "304662892",
          "username": "prada",
          "full_name": "Prada",
          "profile_pic_url": "https://scontent-sea5-1.cdninstagram.com/...",
          "profile_pic_url_hd": null,
          "is_private": false,
          "is_verified": true
        },
        "x": 0.0,
        "y": 0.0,
        "width": 0.0,
        "height": 0.0
      }
    ],
    "links": [],
    "hashtags": [],
    "locations": [],
    "stickers": [],
    "medias": []
  }
]
```

</details>

## <span class="http-method">GET</span> `/v1/story/by/url` { #get-v1storybyurl .endpoint data-toc-label="/v1/story/by/url" }

Story by URL.

Attention! To work with /s/ links, call [`/v1/share/by/url`](search.md#get-v1sharebyurl) first

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `url` | string | Yes | URL of the story |

**Returns** a [`Story`](../objects.md#story) object.

=== "curl"

    ```bash
    curl -G -H "x-access-key: YOUR_TOKEN" \
      --data-urlencode "url=https://www.instagram.com/stories/natgeo/3776832898280228145/" \
      "https://api.hikerapi.com/v1/story/by/url"
    ```

=== "Python SDK"

    ```python
    from hikerapi import Client

    cl = Client(token="YOUR_TOKEN")
    result = cl.story_by_url_v1(url="https://www.instagram.com/stories/natgeo/3776832898280228145/")
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/v1/story/by/url",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"url": "https://www.instagram.com/stories/natgeo/3776832898280228145/"},
        timeout=30,
    )
    response.raise_for_status()
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const query = new URLSearchParams({ url: "https://www.instagram.com/stories/natgeo/3776832898280228145/" });
    const response = await fetch(
      `https://api.hikerapi.com/v1/story/by/url?${query}`,
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/Stories/story_by_url_v1_story_by_url_get){ .explorer-link target=_blank rel=noopener }

## <span class="http-method">GET</span> `/v1/story/by/id` { #get-v1storybyid .endpoint data-toc-label="/v1/story/by/id" }

Story by ID.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `id` | string | Yes | Story ID (`pk`) |

**Returns** a [`Story`](../objects.md#story) object.

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/v1/story/by/id?id=3776832898280228145"
    ```

=== "Python SDK"

    ```python
    from hikerapi import Client

    cl = Client(token="YOUR_TOKEN")
    result = cl.story_by_id_v1(id="3776832898280228145")
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/v1/story/by/id",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"id": "3776832898280228145"},
        timeout=30,
    )
    response.raise_for_status()
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/v1/story/by/id?id=3776832898280228145",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/Stories/story_by_id_v1_story_by_id_get){ .explorer-link target=_blank rel=noopener }

## <span class="http-method">GET</span> `/v1/story/download` { #get-v1storydownload .endpoint data-toc-label="/v1/story/download" }

Photo or video file of a story, by story ID.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `id` | string | Yes | Story ID (`pk`) |

**Returns** the file itself, not JSON: `image/jpeg` for a photo story, a video file for a video story. The `Content-Type` header says which.

=== "curl"

    ```bash
    curl -o story_file -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/v1/story/download?id=3776832898280228145"
    ```

=== "Python SDK"

    ```python
    from hikerapi import Client

    cl = Client(token="YOUR_TOKEN")
    result = cl.story_download_v1(id="3776832898280228145")
    # bytes of the file, or a dict with the error
    if isinstance(result, bytes):
        with open("story_file", "wb") as f:
            f.write(result)
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/v1/story/download",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"id": "3776832898280228145"},
        timeout=30,
    )
    response.raise_for_status()
    with open("story_file", "wb") as f:
        f.write(response.content)
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/v1/story/download?id=3776832898280228145",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const bytes = await response.arrayBuffer(); // the file
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/Stories/story_download_v1_story_download_get){ .explorer-link target=_blank rel=noopener }

## <span class="http-method">GET</span> `/v1/story/download/by/url` { #get-v1storydownloadbyurl .endpoint data-toc-label="/v1/story/download/by/url" }

Story file by the URL of the media file.

Download story file by URL to file
(you can take it from "[`/v1/story/by/id`](#get-v1storybyid)" or "[`/v1/story/by/url`](#get-v1storybyurl)")

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `url` | string | Yes | Direct link to the file: `video_url` or `thumbnail_url` of a story object. A link to the story page is refused |

**Returns** the file itself, not JSON: `image/jpeg` for a photo story, a video file for a video story. The `Content-Type` header says which.

=== "curl"

    ```bash
    curl -G -o story_file -H "x-access-key: YOUR_TOKEN" \
      --data-urlencode "url=https://scontent.cdninstagram.com/v/t51.2885-15/story.jpg" \
      "https://api.hikerapi.com/v1/story/download/by/url"
    ```

=== "Python SDK"

    ```python
    from hikerapi import Client

    cl = Client(token="YOUR_TOKEN")
    result = cl.story_download_by_url_v1(url="https://scontent.cdninstagram.com/v/t51.2885-15/story.jpg")
    # bytes of the file, or a dict with the error
    if isinstance(result, bytes):
        with open("story_file", "wb") as f:
            f.write(result)
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/v1/story/download/by/url",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"url": "https://scontent.cdninstagram.com/v/t51.2885-15/story.jpg"},
        timeout=30,
    )
    response.raise_for_status()
    with open("story_file", "wb") as f:
        f.write(response.content)
    ```

=== "JavaScript"

    ```javascript
    const query = new URLSearchParams({ url: "https://scontent.cdninstagram.com/v/t51.2885-15/story.jpg" });
    const response = await fetch(
      `https://api.hikerapi.com/v1/story/download/by/url?${query}`,
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const bytes = await response.arrayBuffer(); // the file
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/Stories/story_download_by_url_v1_story_download_by_url_get){ .explorer-link target=_blank rel=noopener }

## <span class="http-method">GET</span> `/v1/story/download/by/story/url` { #get-v1storydownloadbystoryurl .endpoint data-toc-label="/v1/story/download/by/story/url" }

Story file by the URL of the story.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `url` | string | Yes | URL of the story |

**Returns** the file itself, not JSON: `image/jpeg` for a photo story, a video file for a video story. The `Content-Type` header says which.

=== "curl"

    ```bash
    curl -G -o story_file -H "x-access-key: YOUR_TOKEN" \
      --data-urlencode "url=https://www.instagram.com/stories/natgeo/3776832898280228145/" \
      "https://api.hikerapi.com/v1/story/download/by/story/url"
    ```

=== "Python SDK"

    ```python
    from hikerapi import Client

    cl = Client(token="YOUR_TOKEN")
    result = cl.story_download_by_story_url_v1(url="https://www.instagram.com/stories/natgeo/3776832898280228145/")
    # bytes of the file, or a dict with the error
    if isinstance(result, bytes):
        with open("story_file", "wb") as f:
            f.write(result)
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/v1/story/download/by/story/url",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"url": "https://www.instagram.com/stories/natgeo/3776832898280228145/"},
        timeout=30,
    )
    response.raise_for_status()
    with open("story_file", "wb") as f:
        f.write(response.content)
    ```

=== "JavaScript"

    ```javascript
    const query = new URLSearchParams({ url: "https://www.instagram.com/stories/natgeo/3776832898280228145/" });
    const response = await fetch(
      `https://api.hikerapi.com/v1/story/download/by/story/url?${query}`,
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const bytes = await response.arrayBuffer(); // the file
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/Stories/story_download_by_story_url_v1_story_download_by_story_url_get){ .explorer-link target=_blank rel=noopener }

---

New to HikerAPI? [Get an API key](https://hikerapi.com/p/7it8oc2i?utm_source=docs&utm_medium=cta&utm_content=api-v1-stories){ target=_blank } with 100 free requests.
