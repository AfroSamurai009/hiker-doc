---
title: "Locations endpoints (REST v1)"
description: "Find places by coordinates, get a place by ID and page through its top and recent posts."
---

# Locations endpoints (REST v1)

Find places by coordinates, get a place by ID and page through its top and recent posts.

Every endpoint is a `GET` request with your key in the `x-access-key` header ([Authentication](../../getting-started/authentication.md)) and answers with JSON. Errors are listed in [Response codes](../response-codes.md).

| Endpoint | What it does |
|----------|--------------|
| [`/v1/location/medias/recent/chunk`](#get-v1locationmediasrecentchunk) | Recent posts from a place, one page per call |
| [`/v1/location/medias/recent`](#get-v1locationmediasrecent) | Recent posts from a place |
| [`/v1/location/search`](#get-v1locationsearch) | Places near a point, by latitude and longitude |
| [`/v1/location/medias/top`](#get-v1locationmediastop) | Top posts from a place |
| [`/v1/location/medias/top/chunk`](#get-v1locationmediastopchunk) | Top posts from a place, one page per call |
| [`/v1/location/by/id`](#get-v1locationbyid) | Place by ID, without coordinates |
| [`/v1/location/guides`](#get-v1locationguides) | Guides that mention a place |

## <span class="http-method">GET</span> `/v1/location/medias/recent/chunk` { #get-v1locationmediasrecentchunk .endpoint data-toc-label="/v1/location/medias/recent/chunk" }

Recent posts from a place, one page per call.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `location_pk` | integer | Yes | Location ID (`pk`), for example `213131048` |
| `max_id` | string | No | The cursor is short-lived: request the next page right away, otherwise duplicates are possible. |

**Pagination:** the cursor of the next page is the second item of the response array. Pass it as `max_id`. An empty value means it was the last page.

**Returns** an array of two items: the list of [`Media`](../objects.md#media) objects, then the cursor for the next page (string or null).

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/v1/location/medias/recent/chunk?location_pk=213131048"
    # Next page: add max_id=... from the previous response
    ```

=== "Python SDK"

    ```python
    from hikerapi import Client

    cl = Client(token="YOUR_TOKEN")
    result = cl.location_medias_recent_chunk_v1(location_pk="213131048")
    # Next page: cl.location_medias_recent_chunk_v1(location_pk="213131048", max_id="...")
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/v1/location/medias/recent/chunk",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"location_pk": "213131048"},
        timeout=30,
    )
    # Next page: add "max_id": "..." to params
    response.raise_for_status()
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/v1/location/medias/recent/chunk?location_pk=213131048",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    // Next page: add max_id=... to the query
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/Location/location_medias_recent_chunk_v1_location_medias_recent_chunk_get){ .explorer-link target=_blank rel=noopener }

<details data-search-exclude>
<summary>Example response (abridged: long lists and strings are cut)</summary>

```json
[
  [
    {
      "pk": "3870914238210689846",
      "id": "3870914238210689846_3658495812",
      "code": "DW4P_2cjMs2",
      "taken_at": "2026-04-08T17:26:08Z",
      "taken_at_ts": 1775669168,
      "media_type": 2,
      "product_type": "clips",
      "thumbnail_url": "https://scontent-lax3-1.cdninstagram.com/...",
      "location": {
        "pk": 213131048,
        "name": "Berlin, Germany",
        "phone": "",
        "website": "",
        "category": "",
        "hours": {},
        "address": "",
        "city": "",
        "zip": null,
        "lng": 13.401251,
        "lat": 52.518391,
        "external_id": "111175118906315",
        "external_id_source": "facebook_places"
      },
      "user": {
        "pk": "3658495812",
        "id": "3658495812",
        "username": "laurahanns",
        "full_name": "Laura",
        "profile_pic_url": "https://scontent-lax7-1.cdninstagram.com/...",
        "profile_pic_url_hd": null,
        "is_private": false,
        "is_verified": false
      },
      "comment_count": 0,
      "comments_disabled": false,
      "like_count": 0,
      "play_count": 0,
      "has_liked": false,
      "caption_text": "🤠",
      "accessibility_caption": null,
      "usertags": [],
      "sponsor_tags": [],
      "video_url": "https://scontent-lax3-1.cdninstagram.com/...",
      "view_count": 0,
      "video_duration": 3.434999942779541,
      "title": "",
      "resources": [],
      "image_versions": [
        {
          "estimated_scans_sizes": [
            10051,
            20103,
            30155
          ],
          "height": 900,
          "scans_profile": "e15",
          "url": "https://scontent-lax3-1.cdninstagram.com/...",
          "width": 508,
          "is_spatial_image": false
        }
      ],
      "video_versions": [
        {
          "bandwidth": 991751,
          "height": 1024,
          "id": "1278343891048193v",
          "type": 101,
          "url": "https://scontent-lax3-1.cdninstagram.com/...",
          "url_expiration_timestamp_us": null,
          "width": 576,
          "fallback": null
        }
      ],
      "like_and_view_counts_disabled": false,
      "coauthor_producers": [],
      "is_paid_partnership": false
    }
  ],
  "WzEsWzM4NzA5MTE1NzkxMDU4NDg2MjldLCJRVkZCUXpFelZubElNamc0UjA1bVVFTXpNbEJwTFd0WFZGWlVWRGhUVGpFeWVuTmZhRFZIZDJOSFJIZzJkMWxu…"
]
```

</details>

## <span class="http-method">GET</span> `/v1/location/medias/recent` { #get-v1locationmediasrecent .endpoint data-toc-label="/v1/location/medias/recent" }

Recent posts from a place.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `location_pk` | integer | Yes | Location ID (`pk`), for example `213131048` |
| `amount` | integer | No | Maximum number of items to return. Default: `63` |

**Returns** an array of [`Media`](../objects.md#media) objects.

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/v1/location/medias/recent?location_pk=213131048"
    ```

=== "Python SDK"

    ```python
    from hikerapi import Client

    cl = Client(token="YOUR_TOKEN")
    result = cl.location_medias_recent_v1(location_pk="213131048")
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/v1/location/medias/recent",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"location_pk": "213131048"},
        timeout=30,
    )
    response.raise_for_status()
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/v1/location/medias/recent?location_pk=213131048",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/Location/location_medias_recent_v1_v1_location_medias_recent_get){ .explorer-link target=_blank rel=noopener }

<details data-search-exclude>
<summary>Example response (abridged: long lists and strings are cut)</summary>

```json
[
  {
    "pk": "3870915854612290399",
    "id": "3870915854612290399_615150761",
    "code": "DW4QXX1l9tf",
    "taken_at": "2026-04-08T17:25:51Z",
    "taken_at_ts": 1775669151,
    "media_type": 1,
    "product_type": "feed",
    "thumbnail_url": "https://scontent-sea1-1.cdninstagram.com/...",
    "location": {
      "pk": 213131048,
      "name": "Berlin, Germany",
      "phone": "",
      "website": "",
      "category": "",
      "hours": {},
      "address": "",
      "city": "",
      "zip": null,
      "lng": 13.401251,
      "lat": 52.518391,
      "external_id": "111175118906315",
      "external_id_source": "facebook_places"
    },
    "user": {
      "pk": "615150761",
      "id": "615150761",
      "username": "bom_dia_oficial",
      "full_name": "BOM DIA",
      "profile_pic_url": "https://scontent-sea1-1.cdninstagram.com/...",
      "profile_pic_url_hd": null,
      "is_private": false,
      "is_verified": false
    },
    "comment_count": 0,
    "comments_disabled": false,
    "like_count": 0,
    "play_count": 0,
    "has_liked": false,
    "caption_text": "🗞️ Leia mais em bomdia.eu\n\n#comunidades #alemanha #berlim #embaixadadeportugal #apoiosocial #adidasocial #portugalpositi…",
    "accessibility_caption": null,
    "usertags": [],
    "sponsor_tags": [],
    "video_url": null,
    "view_count": 0,
    "video_duration": 0.0,
    "title": "",
    "resources": [],
    "image_versions": [
      {
        "estimated_scans_sizes": [
          26834,
          53669,
          80504
        ],
        "height": 1350,
        "scans_profile": "e35",
        "url": "https://scontent-sea1-1.cdninstagram.com/...",
        "width": 1080,
        "is_spatial_image": false
      }
    ],
    "video_versions": [],
    "like_and_view_counts_disabled": false,
    "coauthor_producers": [],
    "is_paid_partnership": false
  }
]
```

</details>

## <span class="http-method">GET</span> `/v1/location/search` { #get-v1locationsearch .endpoint data-toc-label="/v1/location/search" }

Places near a point, by latitude and longitude.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `lat` | number | Yes | Latitude in decimal degrees |
| `lng` | number | Yes | Longitude in decimal degrees |

**Returns** an array of [`Location`](../objects.md#location) objects.

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/v1/location/search?lat=40.7128&lng=-74.006"
    ```

=== "Python SDK"

    ```python
    from hikerapi import Client

    cl = Client(token="YOUR_TOKEN")
    result = cl.location_search_v1(lat=40.7128, lng=-74.006)
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/v1/location/search",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"lat": 40.7128, "lng": -74.006},
        timeout=30,
    )
    response.raise_for_status()
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/v1/location/search?lat=40.7128&lng=-74.006",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/Location/location_search_v1_location_search_get){ .explorer-link target=_blank rel=noopener }

<details data-search-exclude>
<summary>Example response</summary>

```json
[
  {
    "pk": null,
    "name": "Central Park",
    "phone": "",
    "website": "",
    "category": "",
    "hours": {},
    "address": "<0.1mi",
    "city": null,
    "zip": null,
    "lng": -74.0059728,
    "lat": 40.7127753,
    "external_id": "2233371183358453",
    "external_id_source": "facebook_places"
  },
  {
    "pk": null,
    "name": "München, Germany",
    "phone": "",
    "website": "",
    "category": "",
    "hours": {},
    "address": "<0.1mi",
    "city": null,
    "zip": null,
    "lng": -74.0059728,
    "lat": 40.7127753,
    "external_id": "436749889689403",
    "external_id_source": "facebook_places"
  },
  {
    "pk": null,
    "name": "Downtown New York",
    "phone": "",
    "website": "",
    "category": "",
    "hours": {},
    "address": "<0.1mi",
    "city": null,
    "zip": null,
    "lng": -74.0059728,
    "lat": 40.7127753,
    "external_id": "385666572019058",
    "external_id_source": "facebook_places"
  }
]
```

</details>

## <span class="http-method">GET</span> `/v1/location/medias/top` { #get-v1locationmediastop .endpoint data-toc-label="/v1/location/medias/top" }

Top posts from a place.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `location_pk` | integer | Yes | Location ID (`pk`), for example `213131048` |
| `amount` | integer | No | Maximum number of items to return. Default: `21` |

**Returns** an array of [`Media`](../objects.md#media) objects.

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/v1/location/medias/top?location_pk=213131048"
    ```

=== "Python SDK"

    ```python
    from hikerapi import Client

    cl = Client(token="YOUR_TOKEN")
    result = cl.location_medias_top_v1(location_pk="213131048")
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/v1/location/medias/top",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"location_pk": "213131048"},
        timeout=30,
    )
    response.raise_for_status()
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/v1/location/medias/top?location_pk=213131048",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/Location/location_medias_top_v1_v1_location_medias_top_get){ .explorer-link target=_blank rel=noopener }

<details data-search-exclude>
<summary>Example response (abridged: long lists and strings are cut)</summary>

```json
[
  {
    "pk": "3870914042428987856",
    "id": "3870914042428987856_2108273813",
    "code": "DW4P9AHDRnQ",
    "taken_at": "2026-04-08T17:22:14Z",
    "taken_at_ts": 1775668934,
    "media_type": 8,
    "product_type": "carousel_container",
    "thumbnail_url": null,
    "location": {
      "pk": 105061,
      "name": "Berliner Dom",
      "phone": "",
      "website": "",
      "category": "",
      "hours": {},
      "address": "Am Lustgarten ",
      "city": "",
      "zip": null,
      "lng": 13.401190816472,
      "lat": 52.518973442797,
      "external_id": "112795185449050",
      "external_id_source": "facebook_places"
    },
    "user": {
      "pk": "2108273813",
      "id": "2108273813",
      "username": "ju.evelina",
      "full_name": "Эвелина Штейн",
      "profile_pic_url": "https://scontent-dfw5-1.cdninstagram.com/...",
      "profile_pic_url_hd": null,
      "is_private": false,
      "is_verified": false
    },
    "comment_count": 0,
    "comments_disabled": false,
    "like_count": 0,
    "play_count": 0,
    "has_liked": false,
    "caption_text": "💛🌼🌻🔆🏛️🍯",
    "accessibility_caption": null,
    "usertags": [],
    "sponsor_tags": [],
    "video_url": null,
    "view_count": 0,
    "video_duration": 0.0,
    "title": "",
    "resources": [
      {
        "pk": "3870913757669297027",
        "id": "3870913757669297027_2108273813",
        "video_url": null,
        "thumbnail_url": "https://scontent-dfw5-1.cdninstagram.com/...",
        "media_type": 1,
        "product_type": "carousel_item",
        "image_versions": [
          {
            "estimated_scans_sizes": [
              56846,
              113693,
              170540
            ],
            "height": 1920,
            "scans_profile": "e35",
            "url": "https://scontent-dfw5-1.cdninstagram.com/...",
            "width": 1440,
            "is_spatial_image": false
          }
        ],
        "video_versions": [],
        "preview": null,
        "carousel_parent_id": "3870914042428987856_2108273813",
        "commerciality_status": "not_commercial",
        "taken_at": 1775668933
      }
    ],
    "image_versions": [
      {
        "estimated_scans_sizes": [
          56846,
          113693,
          170540
        ],
        "height": 1920,
        "scans_profile": "e35",
        "url": "https://scontent-dfw5-1.cdninstagram.com/...",
        "width": 1440,
        "is_spatial_image": false
      }
    ],
    "video_versions": [],
    "like_and_view_counts_disabled": false,
    "coauthor_producers": [],
    "is_paid_partnership": false
  }
]
```

</details>

## <span class="http-method">GET</span> `/v1/location/medias/top/chunk` { #get-v1locationmediastopchunk .endpoint data-toc-label="/v1/location/medias/top/chunk" }

Top posts from a place, one page per call.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `location_pk` | integer | Yes | Location ID (`pk`), for example `213131048` |
| `max_id` | string | No | The cursor is short-lived: request the next page right away, otherwise duplicates are possible. |

**Pagination:** the cursor of the next page is the second item of the response array. Pass it as `max_id`. An empty value means it was the last page.

**Returns** an array of two items: the list of [`Media`](../objects.md#media) objects, then the cursor for the next page (string or null).

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/v1/location/medias/top/chunk?location_pk=213131048"
    # Next page: add max_id=... from the previous response
    ```

=== "Python SDK"

    ```python
    from hikerapi import Client

    cl = Client(token="YOUR_TOKEN")
    result = cl.location_medias_top_chunk_v1(location_pk="213131048")
    # Next page: cl.location_medias_top_chunk_v1(location_pk="213131048", max_id="...")
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/v1/location/medias/top/chunk",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"location_pk": "213131048"},
        timeout=30,
    )
    # Next page: add "max_id": "..." to params
    response.raise_for_status()
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/v1/location/medias/top/chunk?location_pk=213131048",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    // Next page: add max_id=... to the query
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/Location/location_medias_top_chunk_v1_location_medias_top_chunk_get){ .explorer-link target=_blank rel=noopener }

<details data-search-exclude>
<summary>Example response (abridged: long lists and strings are cut)</summary>

```json
[
  [
    {
      "pk": "3870892662081778265",
      "id": "3870892662081778265_1720226721",
      "code": "DW4LF4HDPJZ",
      "taken_at": "2026-04-08T16:39:45Z",
      "taken_at_ts": 1775666385,
      "media_type": 8,
      "product_type": "carousel_container",
      "thumbnail_url": null,
      "location": null,
      "user": {
        "pk": "1720226721",
        "id": "1720226721",
        "username": "foxat61",
        "full_name": "Alexandra Schofield",
        "profile_pic_url": "https://scontent-lax3-2.cdninstagram.com/...",
        "profile_pic_url_hd": null,
        "is_private": false,
        "is_verified": false
      },
      "comment_count": 0,
      "comments_disabled": false,
      "like_count": 1,
      "play_count": 0,
      "has_liked": false,
      "caption_text": "View from the loo! \nOverlooking Tiergarten and specifically the gorillas and monkeys at Berlin Zoo, top spot for sunshin…",
      "accessibility_caption": null,
      "usertags": [],
      "sponsor_tags": [],
      "video_url": null,
      "view_count": 0,
      "video_duration": 0.0,
      "title": "",
      "resources": [
        {
          "pk": "3870892648223751332",
          "id": "3870892648223751332_1720226721",
          "video_url": null,
          "thumbnail_url": "https://scontent-lax3-1.cdninstagram.com/...",
          "media_type": 1,
          "product_type": "carousel_item",
          "image_versions": [
            {
              "estimated_scans_sizes": [
                6116,
                12232,
                18349
              ],
              "height": 900,
              "scans_profile": "e35",
              "url": "https://scontent-lax3-1.cdninstagram.com/...",
              "width": 720,
              "is_spatial_image": false
            }
          ],
          "video_versions": [],
          "preview": null,
          "carousel_parent_id": "3870892662081778265_1720226721",
          "commerciality_status": "not_commercial",
          "taken_at": 1775666385
        }
      ],
      "image_versions": [
        {
          "estimated_scans_sizes": [
            6116,
            12232,
            18349
          ],
          "height": 900,
          "scans_profile": "e35",
          "url": "https://scontent-lax3-1.cdninstagram.com/...",
          "width": 720,
          "is_spatial_image": false
        }
      ],
      "video_versions": [],
      "like_and_view_counts_disabled": false,
      "coauthor_producers": [],
      "is_paid_partnership": false
    }
  ],
  "WzEsWzM4NzA4NDA4MjE5ODU4NDIwMjJdLCJmNWM2NjhiMmUzMzA0NzMxOGFmYWNjNTk2ZjQxMGY0YyJd"
]
```

</details>

## <span class="http-method">GET</span> `/v1/location/by/id` { #get-v1locationbyid .endpoint data-toc-label="/v1/location/by/id" }

Place by ID, without coordinates.

Get location object by id (legacy: lat/lng are no longer returned — prefer [`/g2/location/by/id`](../gql/index.md#get-g2locationbyid))

Legacy endpoint: Instagram no longer returns lat/lng here (always null).
For coordinates, category and description use [`/g2/location/by/id`](../gql/index.md#get-g2locationbyid)

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `id` | string | Yes | Location ID (`pk`), for example `213131048` |

**Returns** a [`Location`](../objects.md#location) object.

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/v1/location/by/id?id=213131048"
    ```

=== "Python SDK"

    ```python
    from hikerapi import Client

    cl = Client(token="YOUR_TOKEN")
    result = cl.location_by_id_v1(id="213131048")
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/v1/location/by/id",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"id": "213131048"},
        timeout=30,
    )
    response.raise_for_status()
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/v1/location/by/id?id=213131048",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/Location/location_by_id_v1_location_by_id_get){ .explorer-link target=_blank rel=noopener }

<details data-search-exclude>
<summary>Example response</summary>

```json
{
  "pk": 213131048,
  "name": "Berlin, Germany",
  "phone": "",
  "website": "https://www.berlin.de/",
  "category": "Region",
  "hours": {
    "status": "",
    "current_status": "",
    "hours_today": "",
    "schedule": [],
    "is_open": false
  },
  "address": "",
  "city": "",
  "zip": "",
  "lng": null,
  "lat": null,
  "external_id": "111175118906315",
  "external_id_source": null
}
```

</details>

## <span class="http-method">GET</span> `/v1/location/guides` { #get-v1locationguides .endpoint data-toc-label="/v1/location/guides" }

Guides that mention a place.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `location_pk` | integer | Yes | Location ID (`pk`), for example `213131048` |

**Returns** an array of [`Guide`](../objects.md#guide) objects.

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/v1/location/guides?location_pk=213131048"
    ```

=== "Python SDK"

    ```python
    from hikerapi import Client

    cl = Client(token="YOUR_TOKEN")
    result = cl.location_guides_v1(location_pk="213131048")
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/v1/location/guides",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"location_pk": "213131048"},
        timeout=30,
    )
    response.raise_for_status()
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/v1/location/guides?location_pk=213131048",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/Location/location_guides_v1_v1_location_guides_get){ .explorer-link target=_blank rel=noopener }

---

New to HikerAPI? [Get an API key](https://hikerapi.com/p/7it8oc2i?utm_source=docs&utm_medium=cta&utm_content=api-v1-locations){ target=_blank } with 100 free requests.
