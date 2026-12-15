---
title: "User endpoints (REST v1)"
description: "Look up an Instagram profile by username, ID or URL, page through followers and following, get pinned and tagged posts."
---

# User endpoints (REST v1)

Look up an Instagram profile by username, ID or URL, page through followers and following, get pinned and tagged posts.

Every endpoint is a `GET` request with your key in the `x-access-key` header ([Authentication](../../getting-started/authentication.md)) and answers with JSON. Errors are listed in [Response codes](../response-codes.md).

| Endpoint | What it does |
|----------|--------------|
| [`/v1/user/by/username`](#get-v1userbyusername) | Profile by username |
| [`/v1/user/by/id`](#get-v1userbyid) | Profile by user ID |
| [`/v1/user/about`](#get-v1userabout) | "About this account" panel: country, date joined, former usernames |
| [`/v1/user/clips/chunk`](#get-v1userclipschunk) | Reels of a user, one page per call |
| [`/v1/user/by/url`](#get-v1userbyurl) | Profile by profile URL |
| [`/v1/user/search/following`](#get-v1usersearchfollowing) | Search among the accounts a user follows |
| [`/v1/user/search/followers`](#get-v1usersearchfollowers) | Search among the followers of a user |
| [`/v1/user/following/chunk`](#get-v1userfollowingchunk) | Accounts a user follows, one page per call |
| [`/v1/user/followers/chunk`](#get-v1userfollowerschunk) | Followers of a user, one page per call |
| [`/v1/user/medias/pinned`](#get-v1usermediaspinned) | Pinned posts of a user |
| [`/v1/user/tag/medias/chunk`](#get-v1usertagmediaschunk) | Posts a user is tagged in, one page per call |

## <span class="http-method">GET</span> `/v1/user/by/username` { #get-v1userbyusername .endpoint data-toc-label="/v1/user/by/username" }

Profile by username.

Get user object by username (one request required). If speed is crucial, it's more efficient to use the by/id endpoint for quicker responses.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `username` | string | Yes | Username without the `@` |

**Returns** a [`User`](../objects.md#user) object.

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/v1/user/by/username?username=natgeo"
    ```

=== "Python SDK"

    ```python
    from hikerapi import Client

    cl = Client(token="YOUR_TOKEN")
    result = cl.user_by_username_v1(username="natgeo")
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/v1/user/by/username",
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
      "https://api.hikerapi.com/v1/user/by/username?username=natgeo",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/User%20Profile/user_by_username_v1_user_by_username_get){ .explorer-link target=_blank rel=noopener }

<details data-search-exclude>
<summary>Example response</summary>

```json
{
  "pk": 787132,
  "username": "natgeo",
  "full_name": "National Geographic",
  "is_private": false,
  "profile_pic_url": "https://scontent-lis1-1.cdninstagram.com/...",
  "profile_pic_url_hd": null,
  "is_verified": true,
  "media_count": 31529,
  "follower_count": 274988955,
  "following_count": 193,
  "biography": "Step into wonder and find your inner explorer with National Geographic 🌎",
  "external_url": "http://visitstore.bio/natgeo",
  "account_type": 2,
  "is_business": true,
  "public_email": "",
  "contact_phone_number": "",
  "public_phone_country_code": "",
  "public_phone_number": "",
  "business_contact_method": "UNKNOWN",
  "business_category_name": null,
  "category_name": null,
  "category": "",
  "address_street": "",
  "city_id": "0",
  "city_name": "",
  "latitude": null,
  "longitude": null,
  "zip": "",
  "instagram_location_id": "",
  "interop_messaging_user_fbid": 113671860027320
}
```

</details>

## <span class="http-method">GET</span> `/v1/user/by/id` { #get-v1userbyid .endpoint data-toc-label="/v1/user/by/id" }

Profile by user ID.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `id` | string | Yes | User ID (`pk`), for example `787132` |

**Returns** a [`User`](../objects.md#user) object.

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/v1/user/by/id?id=787132"
    ```

=== "Python SDK"

    ```python
    from hikerapi import Client

    cl = Client(token="YOUR_TOKEN")
    result = cl.user_by_id_v1(id="787132")
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/v1/user/by/id",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"id": "787132"},
        timeout=30,
    )
    response.raise_for_status()
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/v1/user/by/id?id=787132",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/User%20Profile/user_by_id_v1_user_by_id_get){ .explorer-link target=_blank rel=noopener }

<details data-search-exclude>
<summary>Example response</summary>

```json
{
  "pk": 787132,
  "username": "natgeo",
  "full_name": "National Geographic",
  "is_private": false,
  "profile_pic_url": "https://scontent-fra3-1.cdninstagram.com/...",
  "profile_pic_url_hd": null,
  "is_verified": true,
  "media_count": 31529,
  "follower_count": 274988955,
  "following_count": 193,
  "biography": "Step into wonder and find your inner explorer with National Geographic 🌎",
  "external_url": "http://visitstore.bio/natgeo",
  "account_type": 2,
  "is_business": true,
  "public_email": "",
  "contact_phone_number": "",
  "public_phone_country_code": "",
  "public_phone_number": "",
  "business_contact_method": "UNKNOWN",
  "business_category_name": null,
  "category_name": null,
  "category": "",
  "address_street": "",
  "city_id": "0",
  "city_name": "",
  "latitude": null,
  "longitude": null,
  "zip": "",
  "instagram_location_id": "",
  "interop_messaging_user_fbid": 113671860027320
}
```

</details>

## <span class="http-method">GET</span> `/v1/user/about` { #get-v1userabout .endpoint data-toc-label="/v1/user/about" }

"About this account" panel: country, date joined, former usernames.

We recommend switching to [`/gql/user/about`](../gql/index.md#get-gqluserabout)

Get the "About this account" panel for a user: verified status,
country of registration, date the account was created, and the list
of former usernames.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `id` | string | Yes | User ID (`pk`), for example `787132` |

**Returns** a [`About`](../objects.md#about) object.

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/v1/user/about?id=787132"
    ```

=== "Python SDK"

    ```python
    from hikerapi import Client

    cl = Client(token="YOUR_TOKEN")
    result = cl.user_about_v1(id="787132")
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/v1/user/about",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"id": "787132"},
        timeout=30,
    )
    response.raise_for_status()
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/v1/user/about?id=787132",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/User%20Profile/user_about_v1_user_about_get){ .explorer-link target=_blank rel=noopener }

<details data-search-exclude>
<summary>Example response</summary>

```json
{
  "username": "natgeo",
  "is_verified": true,
  "country": "United States",
  "date": "November 2010",
  "former_usernames": ""
}
```

</details>

## <span class="http-method">GET</span> `/v1/user/clips/chunk` { #get-v1userclipschunk .endpoint data-toc-label="/v1/user/clips/chunk" }

Reels of a user, one page per call.

The response includes trial publications
https://help.instagram.com/1013292530224018

Trial publications have no "reshare_count" field if you need to filter them

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `user_id` | string | Yes | User ID (`pk`), for example `787132` |
| `end_cursor` | string | No | The cursor is short-lived: request the next page right away, otherwise duplicates are possible. |

**Pagination:** the cursor of the next page is the second item of the response array. Pass it as `end_cursor`. An empty value means it was the last page.

**Returns** an array of two items: the list of [`Media`](../objects.md#media) objects, then the cursor for the next page (string or null).

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/v1/user/clips/chunk?user_id=787132"
    # Next page: add end_cursor=... from the previous response
    ```

=== "Python SDK"

    ```python
    from hikerapi import Client

    cl = Client(token="YOUR_TOKEN")
    result = cl.user_clips_chunk_v1(user_id="787132")
    # Next page: cl.user_clips_chunk_v1(user_id="787132", end_cursor="...")
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/v1/user/clips/chunk",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"user_id": "787132"},
        timeout=30,
    )
    # Next page: add "end_cursor": "..." to params
    response.raise_for_status()
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/v1/user/clips/chunk?user_id=787132",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    // Next page: add end_cursor=... to the query
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/User%20Profile/user_clips_chunk_v1_user_clips_chunk_get){ .explorer-link target=_blank rel=noopener }

<details data-search-exclude>
<summary>Example response (abridged: long lists and strings are cut)</summary>

```json
[
  [
    {
      "pk": "3870025531093850440",
      "id": "3870025531093850440_1029649300",
      "code": "DW1F7dciplI",
      "taken_at": "2026-04-07T13:00:04Z",
      "taken_at_ts": 1775566804,
      "media_type": 2,
      "product_type": "clips",
      "thumbnail_url": "https://scontent-sea5-1.cdninstagram.com/...",
      "location": null,
      "user": {
        "pk": "1029649300",
        "id": "1029649300",
        "username": "natgeoanimals",
        "full_name": "National Geographic Animals",
        "profile_pic_url": "https://scontent-sea1-1.cdninstagram.com/...",
        "profile_pic_url_hd": null,
        "is_private": false,
        "is_verified": true
      },
      "comment_count": 499,
      "comments_disabled": false,
      "like_count": 51252,
      "play_count": 2625727,
      "has_liked": false,
      "caption_text": "Intruder alert! 🚨 Murder Hornets eat bees and their larvae, but these Asian honey bees aren't going to let their hive be…",
      "accessibility_caption": null,
      "usertags": [],
      "sponsor_tags": [],
      "video_url": "https://scontent-sea5-1.cdninstagram.com/...",
      "view_count": 0,
      "video_duration": 60.736000061035156,
      "title": "",
      "resources": [],
      "image_versions": [
        {
          "estimated_scans_sizes": [
            18248,
            36496,
            54745
          ],
          "height": 1333,
          "scans_profile": "e35",
          "url": "https://scontent-sea5-1.cdninstagram.com/...",
          "width": 750,
          "is_spatial_image": false
        }
      ],
      "video_versions": [
        {
          "bandwidth": 1579353,
          "height": 1280,
          "id": "4284559321859069v",
          "type": 101,
          "url": "https://scontent-sea5-1.cdninstagram.com/...",
          "url_expiration_timestamp_us": null,
          "width": 720,
          "fallback": null
        }
      ],
      "like_and_view_counts_disabled": false,
      "coauthor_producers": [
        {
          "strong_id__": "787132",
          "pk": 787132,
          "pk_id": "787132",
          "id": "787132",
          "username": "natgeo",
          "full_name": "National Geographic",
          "is_private": false,
          "is_verified": true,
          "profile_pic_id": "3865702555259028436_787132",
          "profile_pic_url": "https://scontent-sea1-1.cdninstagram.com/..."
        }
      ],
      "is_paid_partnership": false
    }
  ],
  "QVFBS1NTZjNnYzQ0X2k3cDNuTUZWb2QxTTRHZ3V2a2dPWUx6Ti1yMjdSOWVWSkpvanZFbFcxSjc0YjVNdmh4MFJranozbTNReFg5bGJYaEJwUENUNmxicw=="
]
```

</details>

## <span class="http-method">GET</span> `/v1/user/by/url` { #get-v1userbyurl .endpoint data-toc-label="/v1/user/by/url" }

Profile by profile URL.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `url` | string | Yes | URL of the profile |

**Returns** a [`User`](../objects.md#user) object.

=== "curl"

    ```bash
    curl -G -H "x-access-key: YOUR_TOKEN" \
      --data-urlencode "url=https://www.instagram.com/natgeo/" \
      "https://api.hikerapi.com/v1/user/by/url"
    ```

=== "Python SDK"

    ```python
    from hikerapi import Client

    cl = Client(token="YOUR_TOKEN")
    result = cl.user_by_url_v1(url="https://www.instagram.com/natgeo/")
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/v1/user/by/url",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"url": "https://www.instagram.com/natgeo/"},
        timeout=30,
    )
    response.raise_for_status()
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const query = new URLSearchParams({ url: "https://www.instagram.com/natgeo/" });
    const response = await fetch(
      `https://api.hikerapi.com/v1/user/by/url?${query}`,
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/User%20Profile/user_by_url_v1_user_by_url_get){ .explorer-link target=_blank rel=noopener }

<details data-search-exclude>
<summary>Example response</summary>

```json
{
  "pk": 787132,
  "username": "natgeo",
  "full_name": "National Geographic",
  "is_private": false,
  "profile_pic_url": "https://scontent-lax7-1.cdninstagram.com/...",
  "profile_pic_url_hd": null,
  "is_verified": true,
  "media_count": 31529,
  "follower_count": 274988955,
  "following_count": 193,
  "biography": "Step into wonder and find your inner explorer with National Geographic 🌎",
  "external_url": "http://visitstore.bio/natgeo",
  "account_type": 2,
  "is_business": true,
  "public_email": "",
  "contact_phone_number": "",
  "public_phone_country_code": "",
  "public_phone_number": "",
  "business_contact_method": "UNKNOWN",
  "business_category_name": null,
  "category_name": null,
  "category": "",
  "address_street": "",
  "city_id": "0",
  "city_name": "",
  "latitude": null,
  "longitude": null,
  "zip": "",
  "instagram_location_id": "",
  "interop_messaging_user_fbid": 113671860027320
}
```

</details>

## <span class="http-method">GET</span> `/v1/user/search/following` { #get-v1usersearchfollowing .endpoint data-toc-label="/v1/user/search/following" }

Search among the accounts a user follows.

Recommended: [`/g2/user/following/search`](../gql/index.md#get-g2userfollowingsearch) — the way the Instagram app does it
now, with pagination.

If a whole username is not found, search by a part of it without the
leading and trailing `.` and `_` (for `_.john.doe._` search `john`):
Instagram can return nothing for such a username even when the user
follows that account.

**Cost:** 2 requests per call, 1 with `force=true`. See [Request costs](../../guides/request-costs.md).

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `user_id` | string | Yes | User ID (`pk`), for example `787132` |
| `query` | string | Yes | Part of a username or full name; drop `.` and `_` at the edges |
| `force` | boolean | No | Skip account privacy check |

**Returns** an array of [`UserShort`](../objects.md#usershort) objects.

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/v1/user/search/following?user_id=787132&query=natgeo"
    ```

=== "Python SDK"

    ```python
    from hikerapi import Client

    cl = Client(token="YOUR_TOKEN")
    result = cl.user_search_following_v1(user_id="787132", query="natgeo")
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/v1/user/search/following",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"user_id": "787132", "query": "natgeo"},
        timeout=30,
    )
    response.raise_for_status()
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/v1/user/search/following?user_id=787132&query=natgeo",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/User%20Profile/search_following_v1_user_search_following_get){ .explorer-link target=_blank rel=noopener }

<details data-search-exclude>
<summary>Example response</summary>

```json
[
  {
    "pk": "23947096",
    "id": "23947096",
    "username": "natgeotravel",
    "full_name": "National Geographic Travel",
    "profile_pic_url": "https://scontent-lax7-1.cdninstagram.com/...",
    "is_private": false,
    "is_verified": true
  },
  {
    "pk": "1029649300",
    "id": "1029649300",
    "username": "natgeoanimals",
    "full_name": "National Geographic Animals",
    "profile_pic_url": "https://scontent-lax7-1.cdninstagram.com/...",
    "is_private": false,
    "is_verified": true
  },
  {
    "pk": "414805671",
    "id": "414805671",
    "username": "natgeoscience",
    "full_name": "National Geographic Science",
    "profile_pic_url": "https://scontent-lax7-1.cdninstagram.com/...",
    "is_private": false,
    "is_verified": true
  }
]
```

</details>

## <span class="http-method">GET</span> `/v1/user/search/followers` { #get-v1usersearchfollowers .endpoint data-toc-label="/v1/user/search/followers" }

Search among the followers of a user.

Recommended: [`/g2/user/followers/search`](../gql/index.md#get-g2userfollowerssearch) — the way the Instagram app does it
now, with pagination.

If a whole username is not found, search by a part of it without the
leading and trailing `.` and `_` (for `_.john.doe._` search `john`):
Instagram can return nothing for such a username even when that account
is a follower.

**Cost:** 2 requests per call, 1 with `force=true`. See [Request costs](../../guides/request-costs.md).

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `user_id` | string | Yes | User ID (`pk`), for example `787132` |
| `query` | string | Yes | Part of a username or full name; drop `.` and `_` at the edges |
| `force` | boolean | No | Skip account privacy check |

**Returns** an array of [`UserShort`](../objects.md#usershort) objects.

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/v1/user/search/followers?user_id=787132&query=natgeo"
    ```

=== "Python SDK"

    ```python
    from hikerapi import Client

    cl = Client(token="YOUR_TOKEN")
    result = cl.user_search_followers_v1(user_id="787132", query="natgeo")
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/v1/user/search/followers",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"user_id": "787132", "query": "natgeo"},
        timeout=30,
    )
    response.raise_for_status()
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/v1/user/search/followers?user_id=787132&query=natgeo",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/User%20Profile/search_followers_v1_user_search_followers_get){ .explorer-link target=_blank rel=noopener }

<details data-search-exclude>
<summary>Example response</summary>

```json
[
  {
    "pk": "43714748721",
    "id": "43714748721",
    "username": "shruti_pvttttttt",
    "full_name": "",
    "profile_pic_url": "https://instagram.foss2-1.fna.fbcdn.net/v/t51.2885-19/573323465_1219825463302212_7278921664109726296_n.png?stp=dst-jpg_tt6&efg=eyJ2ZW5jb2RlX3RhZyI6InByb2ZpbGVfcGljLmRqYW5nby4xNTAuYzIifQ&_nc_ht=instagram.foss2-1.fna.fbcdn.net&_nc_cat=1&_nc_oc=Q6cZ2gFLnin5QObKUUZfEFNjiCudxoqo7M_g2CU5Oe_G4-BtLihn4muDmdVfshUy01-tSm8&_nc_ohc=xpiLrADWZlUQ7kNvwGQ9TZw&_nc_gid=ZQGbpmf_utgSr9R9VGk5ow&edm=APs17CUBAAAA&ccb=7-5&ig_cache_key=YW5vbnltb3VzX3Byb2ZpbGVfcGlj.3-ccb7-5&oh=00_Af1S2GvpaxsUT8rW0d6T9Ou_p8MTkTF1Yxm4jhtJhTGNIw&oe=69DC6EAA&_nc_sid=10d13b",
    "is_private": true,
    "is_verified": false
  },
  {
    "pk": "60997697028",
    "id": "60997697028",
    "username": "sisforspiderman",
    "full_name": "자살",
    "profile_pic_url": "https://scontent-iad3-2.cdninstagram.com/...",
    "is_private": true,
    "is_verified": false
  },
  {
    "pk": "46749442090",
    "id": "46749442090",
    "username": "salah_salah_1989",
    "full_name": "صالح Salah",
    "profile_pic_url": "https://scontent-iad3-2.cdninstagram.com/...",
    "is_private": false,
    "is_verified": false
  }
]
```

</details>

## <span class="http-method">GET</span> `/v1/user/following/chunk` { #get-v1userfollowingchunk .endpoint data-toc-label="/v1/user/following/chunk" }

Accounts a user follows, one page per call.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `user_id` | string | Yes | User ID (`pk`), for example `787132` |
| `max_id` | string | No | The cursor is short-lived: request the next page right away, otherwise duplicates are possible. |

**Pagination:** the cursor of the next page is the second item of the response array. Pass it as `max_id`. An empty value means it was the last page.

**Returns** an array of two items: the list of [`UserShort`](../objects.md#usershort) objects, then the cursor for the next page (string or null).

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/v1/user/following/chunk?user_id=787132"
    # Next page: add max_id=... from the previous response
    ```

=== "Python SDK"

    ```python
    from hikerapi import Client

    cl = Client(token="YOUR_TOKEN")
    result = cl.user_following_chunk_v1(user_id="787132")
    # Next page: cl.user_following_chunk_v1(user_id="787132", max_id="...")
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/v1/user/following/chunk",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"user_id": "787132"},
        timeout=30,
    )
    # Next page: add "max_id": "..." to params
    response.raise_for_status()
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/v1/user/following/chunk?user_id=787132",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    // Next page: add max_id=... to the query
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/User%20Profile/user_following_chunk_v1_user_following_chunk_get){ .explorer-link target=_blank rel=noopener }

<details data-search-exclude>
<summary>Example response</summary>

```json
[
  [
    {
      "pk": "14331657700",
      "id": "14331657700",
      "username": "natgeomagjp",
      "full_name": "ナショナルジオグラフィック日本版",
      "profile_pic_url": "https://scontent-lga3-3.cdninstagram.com/...",
      "is_private": false,
      "is_verified": false
    },
    {
      "pk": "8958735",
      "id": "8958735",
      "username": "christiehemmklok",
      "full_name": "Christie Hemm Klok",
      "profile_pic_url": "https://scontent-lga3-3.cdninstagram.com/...",
      "is_private": false,
      "is_verified": true
    },
    {
      "pk": "2558720332",
      "id": "2558720332",
      "username": "natgeouk",
      "full_name": "National Geographic UK",
      "profile_pic_url": "https://scontent-lga3-3.cdninstagram.com/...",
      "is_private": false,
      "is_verified": true
    }
  ],
  "25"
]
```

</details>

## <span class="http-method">GET</span> `/v1/user/followers/chunk` { #get-v1userfollowerschunk .endpoint data-toc-label="/v1/user/followers/chunk" }

Followers of a user, one page per call.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `user_id` | string | Yes | User ID (`pk`), for example `787132` |
| `max_id` | string | No | The cursor is short-lived: request the next page right away, otherwise duplicates are possible. |

**Pagination:** the cursor of the next page is the second item of the response array. Pass it as `max_id`. An empty value means it was the last page.

**Returns** an array of two items: the list of [`UserShort`](../objects.md#usershort) objects, then the cursor for the next page (string or null).

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/v1/user/followers/chunk?user_id=787132"
    # Next page: add max_id=... from the previous response
    ```

=== "Python SDK"

    ```python
    from hikerapi import Client

    cl = Client(token="YOUR_TOKEN")
    result = cl.user_followers_chunk_v1(user_id="787132")
    # Next page: cl.user_followers_chunk_v1(user_id="787132", max_id="...")
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/v1/user/followers/chunk",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"user_id": "787132"},
        timeout=30,
    )
    # Next page: add "max_id": "..." to params
    response.raise_for_status()
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/v1/user/followers/chunk?user_id=787132",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    // Next page: add max_id=... to the query
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/User%20Profile/user_followers_chunk_v1_user_followers_chunk_get){ .explorer-link target=_blank rel=noopener }

<details data-search-exclude>
<summary>Example response</summary>

```json
[
  [
    {
      "pk": "43714748721",
      "id": "43714748721",
      "username": "shruti_pvttttttt",
      "full_name": "",
      "profile_pic_url": "https://instagram.ffbe3-1.fna.fbcdn.net/v/t51.2885-19/573323465_1219825463302212_7278921664109726296_n.png?stp=dst-webp&efg=eyJ2ZW5jb2RlX3RhZyI6InByb2ZpbGVfcGljLmRqYW5nby4xNTAuYzIifQ&_nc_ht=instagram.ffbe3-1.fna.fbcdn.net&_nc_cat=1&_nc_oc=Q6cZ2gGSXSvPUsAQIGGg74eSceuqb6Q4kir2zKYfnTk1gxLxfH7bzhLlBxhhXLvXlJ_2kyxV_p3-JbZ9BVUR9z1M8kd1&_nc_ohc=xpiLrADWZlUQ7kNvwHWqZ-C&_nc_gid=-eqti3INcuPT52NbMzaoVA&edm=AJ9x6zYBAAAA&ccb=7-5&ig_cache_key=YW5vbnltb3VzX3Byb2ZpbGVfcGlj.3-ccb7-5&oh=00_Af1Z7e41pQbQqlg7yEWiW75KQFsD46Fv2EagEvdtrl-WTQ&oe=69DC6EAA&_nc_sid=65462d",
      "is_private": true,
      "is_verified": false
    },
    {
      "pk": "60997697028",
      "id": "60997697028",
      "username": "sisforspiderman",
      "full_name": "자살",
      "profile_pic_url": "https://scontent-lga3-2.cdninstagram.com/...",
      "is_private": true,
      "is_verified": false
    },
    {
      "pk": "68506469492",
      "id": "68506469492",
      "username": "its_raviranjan_ydv_18",
      "full_name": "🤘💝only RCB fan💝🤘",
      "profile_pic_url": "https://scontent-lga3-2.cdninstagram.com/...",
      "is_private": false,
      "is_verified": false
    }
  ],
  null
]
```

</details>

## <span class="http-method">GET</span> `/v1/user/medias/pinned` { #get-v1usermediaspinned .endpoint data-toc-label="/v1/user/medias/pinned" }

Pinned posts of a user.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `user_id` | string | Yes | User ID (`pk`), for example `787132` |
| `amount` | integer | No | Maximum number of items to return. Default: `33` |

**Returns** an array of [`Media`](../objects.md#media) objects.

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/v1/user/medias/pinned?user_id=787132"
    ```

=== "Python SDK"

    ```python
    from hikerapi import Client

    cl = Client(token="YOUR_TOKEN")
    result = cl.user_medias_pinned_v1(user_id="787132")
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/v1/user/medias/pinned",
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
      "https://api.hikerapi.com/v1/user/medias/pinned?user_id=787132",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/User%20Profile/user_pinned_medias_v1_user_medias_pinned_get){ .explorer-link target=_blank rel=noopener }

<details data-search-exclude>
<summary>Example response (abridged: long lists and strings are cut)</summary>

```json
[
  {
    "pk": "3865659729796199935",
    "id": "3865659729796199935_787132",
    "code": "DWllQsJCPX_",
    "taken_at": "2026-04-01T13:00:03Z",
    "taken_at_ts": 1775048403,
    "media_type": 2,
    "product_type": "clips",
    "thumbnail_url": "https://scontent-lga3-3.cdninstagram.com/...",
    "location": null,
    "user": {
      "pk": "787132",
      "id": "787132",
      "username": "natgeo",
      "full_name": "National Geographic",
      "profile_pic_url": "https://scontent-lga3-1.cdninstagram.com/...",
      "profile_pic_url_hd": null,
      "is_private": false,
      "is_verified": true
    },
    "comment_count": 236,
    "comments_disabled": false,
    "like_count": 35895,
    "play_count": 0,
    "has_liked": false,
    "caption_text": "This Earth Month, step into wonder with National Geographic as we celebrate everything that makes our planet so extraord…",
    "accessibility_caption": null,
    "usertags": [],
    "sponsor_tags": [],
    "video_url": "https://scontent-lga3-2.cdninstagram.com/...",
    "view_count": 0,
    "video_duration": 60.10100173950195,
    "title": "",
    "resources": [],
    "image_versions": [
      {
        "estimated_scans_sizes": [
          24827,
          49654,
          74482
        ],
        "height": 1333,
        "scans_profile": "e35",
        "url": "https://scontent-lga3-3.cdninstagram.com/...",
        "width": 750,
        "is_spatial_image": false
      }
    ],
    "video_versions": [
      {
        "bandwidth": 1568436,
        "height": 1280,
        "id": "1258679306414510v",
        "type": 101,
        "url": "https://scontent-lga3-2.cdninstagram.com/...",
        "url_expiration_timestamp_us": null,
        "width": 720,
        "fallback": null
      }
    ],
    "like_and_view_counts_disabled": false,
    "coauthor_producers": [
      {
        "strong_id__": "18091046",
        "pk": 18091046,
        "pk_id": "18091046",
        "id": "18091046",
        "username": "natgeotv",
        "full_name": "National Geographic TV",
        "is_private": false,
        "is_verified": true,
        "profile_pic_id": "3865691934048399589_18091046",
        "profile_pic_url": "https://scontent-lga3-1.cdninstagram.com/..."
      }
    ],
    "is_paid_partnership": false
  }
]
```

</details>

## <span class="http-method">GET</span> `/v1/user/tag/medias/chunk` { #get-v1usertagmediaschunk .endpoint data-toc-label="/v1/user/tag/medias/chunk" }

Posts a user is tagged in, one page per call.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `user_id` | string | Yes | User ID (`pk`), for example `787132` |
| `max_id` | string | No | The cursor is short-lived: request the next page right away, otherwise duplicates are possible. |

**Pagination:** the cursor of the next page is the second item of the response array. Pass it as `max_id`. An empty value means it was the last page.

**Returns** an array of two items: the list of [`Media`](../objects.md#media) objects, then the cursor for the next page (string or null).

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/v1/user/tag/medias/chunk?user_id=787132"
    # Next page: add max_id=... from the previous response
    ```

=== "Python SDK"

    ```python
    from hikerapi import Client

    cl = Client(token="YOUR_TOKEN")
    result = cl.user_tag_medias_chunk_v1(user_id="787132")
    # Next page: cl.user_tag_medias_chunk_v1(user_id="787132", max_id="...")
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/v1/user/tag/medias/chunk",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"user_id": "787132"},
        timeout=30,
    )
    # Next page: add "max_id": "..." to params
    response.raise_for_status()
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/v1/user/tag/medias/chunk?user_id=787132",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    // Next page: add max_id=... to the query
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/User%20Profile/usertag_medias_chunk_v1_user_tag_medias_chunk_get){ .explorer-link target=_blank rel=noopener }

<details data-search-exclude>
<summary>Example response (abridged: long lists and strings are cut)</summary>

```json
[
  [
    {
      "pk": "1929261108986102451",
      "id": "1929261108986102451_429173",
      "code": "BrGHMHIF8Kz",
      "taken_at": "2018-12-07T18:04:27Z",
      "taken_at_ts": 1544205867,
      "media_type": 1,
      "product_type": "feed",
      "thumbnail_url": "https://scontent-dfw6-1.cdninstagram.com/...",
      "location": {
        "pk": 250376789,
        "name": "Vardzia, Aspindzis Raioni, Georgia",
        "phone": "",
        "website": "",
        "category": "",
        "hours": {},
        "address": "",
        "city": "",
        "zip": null,
        "lng": 43.2575,
        "lat": 41.3753,
        "external_id": "109068119127535",
        "external_id_source": "facebook_places"
      },
      "user": {
        "pk": "429173",
        "id": "429173",
        "username": "hynecheck",
        "full_name": "Hynek Hampl",
        "profile_pic_url": "https://scontent-dfw5-2.cdninstagram.com/...",
        "profile_pic_url_hd": null,
        "is_private": false,
        "is_verified": false
      },
      "comment_count": 579,
      "comments_disabled": false,
      "like_count": 14016,
      "play_count": 0,
      "has_liked": false,
      "caption_text": "Vardzia is a cave monastery site located in southern Georgia. It is excavated from the slopes of the Erusheti Mountain o…",
      "accessibility_caption": null,
      "usertags": [
        {
          "user": {
            "pk": "1709655155",
            "id": "1709655155",
            "username": "fromwhereidrone",
            "full_name": "From Where I Drone®",
            "profile_pic_url": "https://scontent-dfw5-2.cdninstagram.com/...",
            "profile_pic_url_hd": null,
            "is_private": false,
            "is_verified": false
          },
          "x": 0.9639999866000001,
          "y": 0.0160000008
        }
      ],
      "sponsor_tags": [],
      "video_url": null,
      "view_count": 0,
      "video_duration": 0.0,
      "title": "",
      "resources": [],
      "image_versions": [
        {
          "estimated_scans_sizes": [
            50179,
            100358,
            150537
          ],
          "height": 1334,
          "scans_profile": "e35",
          "url": "https://scontent-dfw6-1.cdninstagram.com/...",
          "width": 1080,
          "is_spatial_image": false
        }
      ],
      "video_versions": [],
      "like_and_view_counts_disabled": false,
      "coauthor_producers": [],
      "is_paid_partnership": false
    }
  ],
  "1926933891264902156"
]
```

</details>

## Deprecated endpoints

Use the alternative named for each endpoint. Retired endpoints answer **410 Gone** and are never charged, see [Response codes](../response-codes.md). The rest still work and will be removed in a future version.

### <del><span class="http-method">GET</span> `/v1/user/medias/chunk`</del> { #get-v1usermediaschunk .endpoint data-toc-label="/v1/user/medias/chunk" }

!!! warning
    Deprecated: may return 404 for existing accounts; use [`/g2/user/medias`](../gql/index.md#get-g2usermedias)

### <del><span class="http-method">GET</span> `/v1/user/web_profile_info`</del> { #get-v1userweb_profile_info .endpoint data-toc-label="/v1/user/web_profile_info" }

!!! warning
    Deprecated. Instagram returns ~90% false UserNotFound since Feb 2, 2026. Use [`/gql/user/web_profile_info`](../gql/index.md#get-gqluserweb_profile_info) instead (accepts numeric user ID, much more reliable).

### <del><span class="http-method">GET</span> `/v1/user/clips`</del> { #get-v1userclips .endpoint data-toc-label="/v1/user/clips" }

!!! warning
    Use v1/user/clips/chunk. Get user clips - first page

### <del><span class="http-method">GET</span> `/v1/user/followers`</del> { #get-v1userfollowers .endpoint data-toc-label="/v1/user/followers" }

!!! warning
    Use [`/g2/user/followers`](../gql/index.md#get-g2userfollowers) of [`/v1/user/followers/chunk`](#get-v1userfollowerschunk). Get first page user followers

### <del><span class="http-method">GET</span> `/v1/user/following`</del> { #get-v1userfollowing .endpoint data-toc-label="/v1/user/following" }

!!! warning
    Use [`/v2/user/following`](../v2/user.md#get-v2userfollowing) or [`/v1/user/following/chunk`](#get-v1userfollowingchunk). Get first page user following

### <del><span class="http-method">GET</span> `/v1/user/guides`</del> { #get-v1userguides .endpoint data-toc-label="/v1/user/guides" }

!!! warning
    User Guides V1

### <del><span class="http-method">GET</span> `/v1/user/medias`</del> { #get-v1usermedias .endpoint data-toc-label="/v1/user/medias" }

!!! warning
    Use [`/g2/user/medias`](../gql/index.md#get-g2usermedias). Get user medias - first page

### <del><span class="http-method">GET</span> `/v1/user/tag/medias`</del> { #get-v1usertagmedias .endpoint data-toc-label="/v1/user/tag/medias" }

!!! warning
    Usertag Medias

### <del><span class="http-method">GET</span> `/v1/user/videos`</del> { #get-v1uservideos .endpoint data-toc-label="/v1/user/videos" }

!!! warning
    Prefer using [`/v2/user/clips`](../v2/user.md#get-v2userclips) or [`/v2/user/medias`](../v2/user.md#get-v2usermedias) instead

### <del><span class="http-method">GET</span> `/v1/user/videos/chunk`</del> { #get-v1uservideoschunk .endpoint data-toc-label="/v1/user/videos/chunk" }

!!! warning
    Prefer using [`/v2/user/clips`](../v2/user.md#get-v2userclips) or [`/v2/user/medias`](../v2/user.md#get-v2usermedias) instead

---

New to HikerAPI? [Get an API key](https://hikerapi.com/p/7it8oc2i?utm_source=docs&utm_medium=cta&utm_content=api-v1-user){ target=_blank } with 100 free requests.
