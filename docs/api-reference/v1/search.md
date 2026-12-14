---
title: "Search endpoints (REST v1)"
description: "Search users, hashtags and music, and resolve Instagram share links to the story, highlight or reel behind them."
---

# Search endpoints (REST v1)

Search users, hashtags and music, and resolve Instagram share links to the story, highlight or reel behind them.

Every endpoint is a `GET` request with your key in the `x-access-key` header ([Authentication](../../getting-started/authentication.md)) and answers with JSON. Errors are listed in [Response codes](../response-codes.md).

| Endpoint | What it does |
|----------|--------------|
| [`/v1/search/hashtags`](#get-v1searchhashtags) | Search hashtags by keyword |
| [`/v1/search/users`](#get-v1searchusers) | Search accounts by keyword |
| [`/v1/search/music`](#get-v1searchmusic) | Search audio tracks by keyword |
| [`/v1/fbsearch/topsearch/hashtags`](#get-v1fbsearchtopsearchhashtags) | Search hashtags through Instagram's top search |
| [`/v1/share/reel/by/url`](#get-v1sharereelbyurl) | Resolve a share link of a reel |
| [`/v1/share/by/code`](#get-v1sharebycode) | Resolve the code of a story or highlight share link |
| [`/v1/share/by/url`](#get-v1sharebyurl) | Resolve a story or highlight share link to its ID |

## <span class="http-method">GET</span> `/v1/search/hashtags` { #get-v1searchhashtags .endpoint data-toc-label="/v1/search/hashtags" }

Search hashtags by keyword.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `query` | string | Yes | Text to search for |

**Returns** an array of [`Hashtag`](../objects.md#hashtag) objects.

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/v1/search/hashtags?query=love"
    ```

=== "Python SDK"

    ```python
    from hikerapi import Client

    cl = Client(token="YOUR_TOKEN")
    result = cl.search_hashtags_v1(query="love")
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/v1/search/hashtags",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"query": "love"},
        timeout=30,
    )
    response.raise_for_status()
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/v1/search/hashtags?query=love",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/Search/search_hashtags_v1_search_hashtags_get){ .explorer-link target=_blank rel=noopener }

<details data-search-exclude>
<summary>Example response</summary>

```json
[
  {
    "id": "17843826142012701",
    "name": "love",
    "media_count": 2147483647,
    "allow_following": false,
    "profile_pic_url": null
  },
  {
    "id": "17843851987047311",
    "name": "lovehim",
    "media_count": 41384631,
    "allow_following": false,
    "profile_pic_url": null
  },
  {
    "id": "17843776981016110",
    "name": "lovestory",
    "media_count": 38695836,
    "allow_following": false,
    "profile_pic_url": null
  }
]
```

</details>

## <span class="http-method">GET</span> `/v1/search/users` { #get-v1searchusers .endpoint data-toc-label="/v1/search/users" }

Search accounts by keyword.

It is recommended to use [`/v2/search/accounts`](../v2/search.md#get-v2searchaccounts) as this endpoint will soon be deprecated.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `query` | string | Yes | Text to search for |

**Returns** an array of [`UserShort`](../objects.md#usershort) objects.

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/v1/search/users?query=natgeo"
    ```

=== "Python SDK"

    ```python
    from hikerapi import Client

    cl = Client(token="YOUR_TOKEN")
    result = cl.search_users_v1(query="natgeo")
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/v1/search/users",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"query": "natgeo"},
        timeout=30,
    )
    response.raise_for_status()
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/v1/search/users?query=natgeo",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/Search/search_users_v1_search_users_get){ .explorer-link target=_blank rel=noopener }

<details data-search-exclude>
<summary>Example response</summary>

```json
[
  {
    "pk": 787132,
    "id": "787132",
    "username": "natgeo",
    "full_name": "National Geographic",
    "profile_pic_url": "https://scontent-jnb2-1.cdninstagram.com/...",
    "profile_pic_url_hd": null,
    "is_private": null,
    "is_verified": null
  },
  {
    "pk": 1934468093,
    "id": "1934468093",
    "username": "natgeo_africa",
    "full_name": "Nat Geo Channel Africa",
    "profile_pic_url": "https://scontent-jnb2-1.cdninstagram.com/...",
    "profile_pic_url_hd": null,
    "is_private": null,
    "is_verified": null
  },
  {
    "pk": 23947096,
    "id": "23947096",
    "username": "natgeotravel",
    "full_name": "National Geographic Travel",
    "profile_pic_url": "https://scontent-jnb2-1.cdninstagram.com/...",
    "profile_pic_url_hd": null,
    "is_private": null,
    "is_verified": null
  }
]
```

</details>

## <span class="http-method">GET</span> `/v1/search/music` { #get-v1searchmusic .endpoint data-toc-label="/v1/search/music" }

Search audio tracks by keyword.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `query` | string | Yes | Text to search for |

**Returns** an array of [`Track`](../objects.md#track) objects.

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/v1/search/music?query=natgeo"
    ```

=== "Python SDK"

    ```python
    from hikerapi import Client

    cl = Client(token="YOUR_TOKEN")
    result = cl.search_music_v1(query="natgeo")
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/v1/search/music",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"query": "natgeo"},
        timeout=30,
    )
    response.raise_for_status()
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/v1/search/music?query=natgeo",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/Search/search_music_v1_search_music_get){ .explorer-link target=_blank rel=noopener }

<details data-search-exclude>
<summary>Example response</summary>

```json
[
  {
    "id": "1283502475113803",
    "title": "National Geographic",
    "subtitle": "",
    "display_artist": "Winterlight",
    "audio_cluster_id": "2045685665695806",
    "artist_id": null,
    "cover_artwork_uri": "https://scontent-atl3-1.cdninstagram.com/...",
    "cover_artwork_thumbnail_uri": "https://scontent-atl3-1.cdninstagram.com/...",
    "fast_start_progressive_download_url": "https://scontent-atl3-3.cdninstagram.com/...",
    "reactive_audio_download_url": null,
    "highlight_start_times_in_ms": [
      113000,
      128500,
      1500
    ],
    "is_explicit": false,
    "has_lyrics": false,
    "audio_asset_id": "1283502475113803",
    "duration_in_ms": 345560,
    "dark_message": null,
    "allows_saving": false,
    "territory_validity_periods": null
  },
  {
    "id": "3071277199804105",
    "title": "Until I Found You",
    "subtitle": "",
    "display_artist": "Stephen Sanchez, Em Beihold",
    "audio_cluster_id": "354492766725899",
    "artist_id": null,
    "cover_artwork_uri": "https://scontent-atl3-1.cdninstagram.com/...",
    "cover_artwork_thumbnail_uri": "https://scontent-atl3-1.cdninstagram.com/...",
    "fast_start_progressive_download_url": "https://scontent-atl3-1.cdninstagram.com/...",
    "reactive_audio_download_url": null,
    "highlight_start_times_in_ms": [
      27000,
      93000,
      66500
    ],
    "is_explicit": false,
    "has_lyrics": false,
    "audio_asset_id": "3071277199804105",
    "duration_in_ms": 176440,
    "dark_message": null,
    "allows_saving": false,
    "territory_validity_periods": null
  },
  {
    "id": "796720467705509",
    "title": "Nanila",
    "subtitle": "",
    "display_artist": "Sukhishvili Georgian National Ballet",
    "audio_cluster_id": "521947385822142",
    "artist_id": null,
    "cover_artwork_uri": "https://scontent-atl3-2.cdninstagram.com/...",
    "cover_artwork_thumbnail_uri": "https://scontent-atl3-2.cdninstagram.com/...",
    "fast_start_progressive_download_url": "https://scontent-atl3-2.cdninstagram.com/...",
    "reactive_audio_download_url": null,
    "highlight_start_times_in_ms": [
      45000,
      91000,
      60000
    ],
    "is_explicit": false,
    "has_lyrics": false,
    "audio_asset_id": "796720467705509",
    "duration_in_ms": 247680,
    "dark_message": null,
    "allows_saving": false,
    "territory_validity_periods": null
  }
]
```

</details>

## <span class="http-method">GET</span> `/v1/fbsearch/topsearch/hashtags` { #get-v1fbsearchtopsearchhashtags .endpoint data-toc-label="/v1/fbsearch/topsearch/hashtags" }

Search hashtags through Instagram's top search.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `query` | string | Yes | Text to search for |

**Returns** an array of [`Hashtag`](../objects.md#hashtag) objects.

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/v1/fbsearch/topsearch/hashtags?query=love"
    ```

=== "Python SDK"

    ```python
    from hikerapi import Client

    cl = Client(token="YOUR_TOKEN")
    result = cl.fbsearch_topsearch_hashtags_v1(query="love")
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/v1/fbsearch/topsearch/hashtags",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"query": "love"},
        timeout=30,
    )
    response.raise_for_status()
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/v1/fbsearch/topsearch/hashtags?query=love",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/Search/web_search_topsearch_hashtags_v1_fbsearch_topsearch_hashtags_get){ .explorer-link target=_blank rel=noopener }

<details data-search-exclude>
<summary>Example response</summary>

```json
[]
```

</details>

## <span class="http-method">GET</span> `/v1/share/reel/by/url` { #get-v1sharereelbyurl .endpoint data-toc-label="/v1/share/reel/by/url" }

Resolve a share link of a reel.

Works for reel (clips) only

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `url` | string | Yes | Instagram share link |

**Returns** a string.

=== "curl"

    ```bash
    curl -G -H "x-access-key: YOUR_TOKEN" \
      --data-urlencode "url=https://www.instagram.com/p/DRqAYKuAIUx/" \
      "https://api.hikerapi.com/v1/share/reel/by/url"
    ```

=== "Python SDK"

    ```python
    from hikerapi import Client

    cl = Client(token="YOUR_TOKEN")
    result = cl.share_reel_by_url_v1(url="https://www.instagram.com/p/DRqAYKuAIUx/")
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/v1/share/reel/by/url",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"url": "https://www.instagram.com/p/DRqAYKuAIUx/"},
        timeout=30,
    )
    response.raise_for_status()
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const query = new URLSearchParams({ url: "https://www.instagram.com/p/DRqAYKuAIUx/" });
    const response = await fetch(
      `https://api.hikerapi.com/v1/share/reel/by/url?${query}`,
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/Share/share_reel_by_url_v1_share_reel_by_url_get){ .explorer-link target=_blank rel=noopener }

## <span class="http-method">GET</span> `/v1/share/by/code` { #get-v1sharebycode .endpoint data-toc-label="/v1/share/by/code" }

Resolve the code of a story or highlight share link.

Works for stories and highlights only or use (/v1/media/by/url, [`/v1/story/by/url`](stories.md#get-v1storybyurl))

Get share object by code (aGlnaGxpZ2h0OjE4MTQ2MjE2Njk4MDIyMTc0 ->
{"pk": 18146216698022176, "type": "highlight"})

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `code` | string | Yes | Code of the share link: the part after `/s/` |

**Returns** a [`Share`](../objects.md#share) object.

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/v1/share/by/code?code=aGlnaGxpZ2h0OjE3ODkzMjA5ODI1MjgxMjIx"
    ```

=== "Python SDK"

    ```python
    from hikerapi import Client

    cl = Client(token="YOUR_TOKEN")
    result = cl.share_by_code_v1(code="aGlnaGxpZ2h0OjE3ODkzMjA5ODI1MjgxMjIx")
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/v1/share/by/code",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"code": "aGlnaGxpZ2h0OjE3ODkzMjA5ODI1MjgxMjIx"},
        timeout=30,
    )
    response.raise_for_status()
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/v1/share/by/code?code=aGlnaGxpZ2h0OjE3ODkzMjA5ODI1MjgxMjIx",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/Share/share_by_code_v1_share_by_code_get){ .explorer-link target=_blank rel=noopener }

<details data-search-exclude>
<summary>Example response</summary>

```json
{
  "pk": "17893209825281221",
  "type": "highlight"
}
```

</details>

## <span class="http-method">GET</span> `/v1/share/by/url` { #get-v1sharebyurl .endpoint data-toc-label="/v1/share/by/url" }

Resolve a story or highlight share link to its ID.

Works for stories and highlights only ig...m.com/s/aGln(link must contain /s/) or use (/v1/media/by/url, [`/v1/story/by/url`](stories.md#get-v1storybyurl))

Get share object by url (
https://www.ins...ram.com/s/aGlnaGxpZ2h0OjE4MTQ2MjE2Njk4MDIyMTc0 ->
{"pk": 18146216698022176, "type": "highlight"})

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `url` | string | Yes | Instagram share link |

**Returns** a JSON object as Instagram returns it. It has no fixed schema, see the example.

=== "curl"

    ```bash
    curl -G -H "x-access-key: YOUR_TOKEN" \
      --data-urlencode "url=https://www.instagram.com/p/DRqAYKuAIUx/" \
      "https://api.hikerapi.com/v1/share/by/url"
    ```

=== "Python SDK"

    ```python
    from hikerapi import Client

    cl = Client(token="YOUR_TOKEN")
    result = cl.share_by_url_v1(url="https://www.instagram.com/p/DRqAYKuAIUx/")
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/v1/share/by/url",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"url": "https://www.instagram.com/p/DRqAYKuAIUx/"},
        timeout=30,
    )
    response.raise_for_status()
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const query = new URLSearchParams({ url: "https://www.instagram.com/p/DRqAYKuAIUx/" });
    const response = await fetch(
      `https://api.hikerapi.com/v1/share/by/url?${query}`,
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/Share/share_by_url_v1_share_by_url_get){ .explorer-link target=_blank rel=noopener }

## Deprecated endpoints

Use the alternative named for each endpoint. Retired endpoints answer **410 Gone** and are never charged, see [Response codes](../response-codes.md). The rest still work and will be removed in a future version.

### <del><span class="http-method">GET</span> `/v1/fbsearch/topsearch`</del> { #get-v1fbsearchtopsearch .endpoint data-toc-label="/v1/fbsearch/topsearch" }

!!! warning
    Use [`/gql/topsearch`](../gql/index.md#get-gqltopsearch) instead (broken upstream — IG returns 5xx)

### <del><span class="http-method">GET</span> `/v1/fbsearch/places`</del> { #get-v1fbsearchplaces .endpoint data-toc-label="/v1/fbsearch/places" }

!!! warning
    Gone: use [`/v2/location/search`](../v2/locations.md#get-v2locationsearch) (different contract)

---

New to HikerAPI? [Get an API key](https://hikerapi.com/p/7it8oc2i?utm_source=docs&utm_medium=cta&utm_content=api-v1-search){ target=_blank } with 100 free requests.
