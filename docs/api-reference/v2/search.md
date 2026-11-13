# Search Endpoints

Search across users, hashtags, places, reels.

!!! info "Authentication & errors"
    All endpoints require `x-access-key` header. See [Authentication](../../getting-started/authentication.md). Error responses: [Response Codes](../response-codes.md).

**Endpoints:** [`/v2/fbsearch/accounts`](#get-v2fbsearchaccounts) | [`/v2/fbsearch/places`](#get-v2fbsearchplaces) | [`/v2/search/hashtags`](#get-v2searchhashtags) | [`/v2/search/music`](#get-v2searchmusic)

---

### GET /v2/fbsearch/accounts

Search accounts. Returns a list of matching results.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `query` | string | Yes | Query |
| `page_token` | string | No | Page Token |
| `safe_int` | boolean | No | Convert all big integers to strings |

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/v2/fbsearch/accounts?query=natgeo"
    # Next page: add &page_token=... from previous response
    ```

=== "Python"

    ```python
    from hikerapi import Client

    cl = Client(token="YOUR_TOKEN")
    result = cl.fbsearch_accounts_v2(query="natgeo")
    # Next page: cl.fbsearch_accounts_v2(query="natgeo", page_token="...")
    ```

=== "Python (requests)"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/v2/fbsearch/accounts",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"query": "natgeo"},
    )
    # Next page: add "page_token": "..." to params
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/v2/fbsearch/accounts?query=natgeo",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    const data = await response.json();
    // Next page: add &page_token=... to URL
    ```

<details>
<summary>Example response</summary>

```json
{
  "num_results": 20,
  "users": [
    {
      "strong_id__": "787132",
      "fbid_v2": 17841400573960012,
      "pk": 787132,
      "pk_id": "787132",
      "is_verified_search_boosted": false,
      "search_serp_type": 3,
      "third_party_downloads_enabled": 2,
      "id": "787132",
      "full_name": "National Geographic",
      "is_private": false,
      "is_verified": true,
      "profile_pic_id": "3865702555259028436_787132",
      "profile_pic_url": "https://scontent-iad3-2.cdninstagram.com/...",
      "username": "natgeo",
      "account_badges": [],
      "has_anonymous_profile_picture": false,
      "is_ring_creator": false,
      "latest_reel_media": 1775659002,
      "should_show_category": true,
      "show_ig_app_switcher_badge": true,
      "show_ring_award": false,
      "show_text_post_app_badge": true,
      "unseen_count": 0,
      "social_context": "274M followers",
      "search_social_context": "274M followers",
      "search_social_context_snippet_type": "typeahead_follow_count"
    },
    {
      "strong_id__": "18091046",
      "fbid_v2": 17841401291380282,
      "pk": 18091046,
      "pk_id": "18091046",
      "is_verified_search_boosted": false,
      "search_serp_type": 3,
      "third_party_downloads_enabled": 2,
      "id": "18091046",
      "full_name": "National Geographic TV",
      "is_private": false,
      "is_verified": true,
      "profile_pic_id": "3865691934048399589_18091046",
      "profile_pic_url": "https://scontent-iad3-2.cdninstagram.com/...",
      "username": "natgeotv",
      "account_badges": [],
      "has_anonymous_profile_picture": false,
      "is_ring_creator": false,
      "latest_reel_media": 1775600255,
      "should_show_category": true,
      "show_ig_app_switcher_badge": false,
      "show_ring_award": false,
      "show_text_post_app_badge": true,
      "unseen_count": 0,
      "social_context": "7.3M followers",
      "search_social_context": "7.3M followers",
      "search_social_context_snippet_type": "typeahead_follow_count"
    },
    {
      "strong_id__": "23947096",
      "fbid_v2": 17841400332880374,
      "pk": 23947096,
      "pk_id": "23947096",
      "is_verified_search_boosted": false,
      "search_serp_type": 3,
      "third_party_downloads_enabled": 2,
      "id": "23947096",
      "full_name": "National Geographic Travel",
      "is_private": false,
      "is_verified": true,
      "profile_pic_id": "3865702501739707616_23947096",
      "profile_pic_url": "https://scontent-iad3-2.cdninstagram.com/...",
      "username": "natgeotravel",
      "account_badges": [],
      "has_anonymous_profile_picture": false,
      "is_ring_creator": false,
      "latest_reel_media": 1775664181,
      "should_show_category": true,
      "show_ring_award": false,
      "show_text_post_app_badge": false,
      "unseen_count": 0,
      "social_context": "45.5M followers",
      "search_social_context": "45.5M followers",
      "search_social_context_snippet_type": "typeahead_follow_count"
    }
  ],
  "has_more": true,
  "rank_token": "1775669239975|7baf974b58aa2b98707f1dca2bfcffb0fc215729c9f30f69f0efc9b895e165eb",
  "clear_client_cache": false,
  "page_token": "e129a3f7111a4420a8b747d255c4e32c",
  "status": "ok"
}
```

</details>

---

### GET /v2/fbsearch/places

Search places. Returns a list of matching results.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `query` | string | Yes | Query |
| `safe_int` | boolean | No | Convert all big integers to strings |

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/v2/fbsearch/places?query=natgeo"
    ```

=== "Python"

    ```python
    from hikerapi import Client

    cl = Client(token="YOUR_TOKEN")
    result = cl.fbsearch_places_v2(query="natgeo")
    ```

=== "Python (requests)"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/v2/fbsearch/places",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"query": "natgeo"},
    )
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/v2/fbsearch/places?query=natgeo",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    const data = await response.json();
    ```

<details>
<summary>Example response</summary>

```json
{
  "items": [
    {
      "location": {
        "pk": 617882014,
        "facebook_places_id": 219266724863910,
        "external_source": "facebook_places",
        "name": "أسرار Nat Geo",
        "address": "625 Union St",
        "city": "",
        "has_viewer_saved": false,
        "short_name": "أسرار Nat Geo",
        "lng": -73.98444,
        "lat": 40.67817
      },
      "title": "أسرار Nat Geo",
      "subtitle": "4.9mi · 625 Union St"
    },
    {
      "location": {
        "pk": 252923412072688,
        "facebook_places_id": 252923412072688,
        "external_source": "facebook_places",
        "name": "NatGeo Roof Deck",
        "address": "161 6th Ave",
        "city": "",
        "has_viewer_saved": false,
        "short_name": "NatGeo Roof Deck",
        "lng": -74.004295349121,
        "lat": 40.725898742676
      },
      "title": "NatGeo Roof Deck",
      "subtitle": "3.5mi · 161 6th Ave"
    },
    {
      "location": {
        "pk": 103142692753506,
        "facebook_places_id": 103142692753506,
        "external_source": "facebook_places",
        "name": "NatGeo Fish",
        "address": "8593 Fawn St. Brooklyn",
        "city": "",
        "has_viewer_saved": false,
        "short_name": "NatGeo Fish",
        "lng": -73.89254,
        "lat": 40.66595
      },
      "title": "NatGeo Fish",
      "subtitle": "5.7mi · 8593 Fawn St. Brooklyn"
    }
  ],
  "has_more": false,
  "rank_token": "1775669241043|9177ec54ba4b548e0aaa55e3465283ab4ec8bd6401fa60b349abf4e987a58201",
  "status": "ok"
}
```

</details>

---

### GET /v2/search/hashtags

Search hashtags. Returns a list of matching results.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `query` | string | Yes | Query |
| `page_token` | string | No | Page Token |
| `safe_int` | boolean | No | Convert all big integers to strings |

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/v2/search/hashtags?query=love"
    # Next page: add &page_token=... from previous response
    ```

=== "Python"

    ```python
    from hikerapi import Client

    cl = Client(token="YOUR_TOKEN")
    result = cl.search_hashtags_v2(query="love")
    # Next page: cl.search_hashtags_v2(query="love", page_token="...")
    ```

=== "Python (requests)"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/v2/search/hashtags",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"query": "love"},
    )
    # Next page: add "page_token": "..." to params
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/v2/search/hashtags?query=love",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    const data = await response.json();
    // Next page: add &page_token=... to URL
    ```

<details>
<summary>Example response</summary>

```json
{
  "results": [
    {
      "id": 17843826142012701,
      "name": "love",
      "media_count": 2147483647,
      "formatted_media_count": "2.1B",
      "search_result_subtitle": "2.1B posts",
      "use_default_avatar": true,
      "challenge_id": 1
    },
    {
      "id": 17843851987047311,
      "name": "lovehim",
      "media_count": 41384635,
      "formatted_media_count": "41.3M",
      "search_result_subtitle": "41.3M posts",
      "use_default_avatar": true,
      "challenge_id": 1
    },
    {
      "id": 17843776981016110,
      "name": "lovestory",
      "media_count": 38695835,
      "formatted_media_count": "38.6M",
      "search_result_subtitle": "38.6M posts",
      "use_default_avatar": true,
      "challenge_id": 1
    }
  ],
  "has_more": false,
  "inform_module": null,
  "rank_token": "1775669243988|6148d0643739187d8b001535b3426722e9b0bcbc1b3d83bcd521ab34675a0ddc",
  "page_token": null,
  "status": "ok"
}
```

</details>

---

### GET /v2/search/music

Search music. Returns a list of matching results.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `query` | string | Yes | Query |
| `next_max_id` | string | No | Next Max Id |
| `safe_int` | boolean | No | Convert all big integers to strings |

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/v2/search/music?query=natgeo"
    # Next page: add &next_max_id=... from previous response
    ```

=== "Python"

    ```python
    from hikerapi import Client

    cl = Client(token="YOUR_TOKEN")
    result = cl.search_music_v2(query="natgeo")
    # Next page: cl.search_music_v2(query="natgeo", next_max_id="...")
    ```

=== "Python (requests)"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/v2/search/music",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"query": "natgeo"},
    )
    # Next page: add "next_max_id": "..." to params
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/v2/search/music?query=natgeo",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    const data = await response.json();
    // Next page: add &next_max_id=... to URL
    ```

<details>
<summary>Example response</summary>

```json
{
  "items": [
    {
      "track": {
        "audio_cluster_id": "2045685665695806",
        "id": "1283502475113803",
        "title": "National Geographic",
        "sanitized_title": null,
        "subtitle": "",
        "display_artist": "Winterlight",
        "artist_id": null,
        "cover_artwork_uri": "https://scontent-sea5-1.cdninstagram.com/...",
        "cover_artwork_thumbnail_uri": "https://scontent-sea5-1.cdninstagram.com/...",
        "fast_start_progressive_download_url": "https://scontent-sea5-1.cdninstagram.com/...",
        "web_30s_preview_download_url": null,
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
        "ig_username": null,
        "is_eligible_for_audio_effects": false,
        "is_eligible_for_vinyl_sticker": true,
        "lyrics": null,
        "licensed_music_subtype": "DEFAULT",
        "spotify_track_metadata": null,
        "song_monetization_info": null,
        "related_audios": null
      },
      "metadata": {
        "is_bookmarked": false,
        "allow_media_creation_with_music": true,
        "is_trending_in_clips": false,
        "trend_rank": null,
        "previous_trend_rank": null,
        "formatted_clips_media_count": "1,601 reels",
        "display_labels": null,
        "display_media_id": null,
        "user_notes": null,
        "bookmarked_start_time_in_ms": null,
        "inline_audio_label": null,
        "availability_info": null,
        "audio_filter_infos": null,
        "example_medias": null
      }
    },
    {
      "track": {
        "audio_cluster_id": "354492766725899",
        "id": "3071277199804105",
        "title": "Until I Found You",
        "sanitized_title": null,
        "subtitle": "",
        "display_artist": "Stephen Sanchez, Em Beihold",
        "artist_id": null,
        "cover_artwork_uri": "https://scontent-sea5-1.cdninstagram.com/...",
        "cover_artwork_thumbnail_uri": "https://scontent-sea5-1.cdninstagram.com/...",
        "fast_start_progressive_download_url": "https://scontent-sea5-1.cdninstagram.com/...",
        "web_30s_preview_download_url": null,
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
        "ig_username": null,
        "is_eligible_for_audio_effects": true,
        "is_eligible_for_vinyl_sticker": true,
        "lyrics": null,
        "licensed_music_subtype": "DEFAULT",
        "spotify_track_metadata": null,
        "song_monetization_info": null,
        "related_audios": null
      },
      "metadata": {
        "is_bookmarked": false,
        "allow_media_creation_with_music": true,
        "is_trending_in_clips": true,
        "trend_rank": null,
        "previous_trend_rank": null,
        "formatted_clips_media_count": "437K reels",
        "display_labels": null,
        "display_media_id": null,
        "user_notes": null,
        "bookmarked_start_time_in_ms": null,
        "inline_audio_label": null,
        "availability_info": null,
        "audio_filter_infos": null,
        "example_medias": null
      }
    },
    {
      "track": {
        "audio_cluster_id": "521947385822142",
        "id": "796720467705509",
        "title": "Nanila",
        "sanitized_title": null,
        "subtitle": "",
        "display_artist": "Sukhishvili Georgian National Ballet",
        "artist_id": null,
        "cover_artwork_uri": "https://scontent-sea5-1.cdninstagram.com/...",
        "cover_artwork_thumbnail_uri": "https://scontent-sea5-1.cdninstagram.com/...",
        "fast_start_progressive_download_url": "https://scontent-sea5-1.cdninstagram.com/...",
        "web_30s_preview_download_url": null,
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
        "ig_username": null,
        "is_eligible_for_audio_effects": true,
        "is_eligible_for_vinyl_sticker": true,
        "lyrics": null,
        "licensed_music_subtype": "DEFAULT",
        "spotify_track_metadata": null,
        "song_monetization_info": null,
        "related_audios": null
      },
      "metadata": {
        "is_bookmarked": false,
        "allow_media_creation_with_music": true,
        "is_trending_in_clips": false,
        "trend_rank": null,
        "previous_trend_rank": null,
        "formatted_clips_media_count": "2,149 reels",
        "display_labels": null,
        "display_media_id": null,
        "user_notes": null,
        "bookmarked_start_time_in_ms": null,
        "inline_audio_label": null,
        "availability_info": null,
        "audio_filter_infos": null,
        "example_medias": null
      }
    }
  ],
  "page_info": {
    "next_max_id": "11",
    "more_available": true
  },
  "alacorn_session_id": "0DNywnCDt2C4kLURD6462",
  "music_reels": null,
  "dark_banner_message": null,
  "inform_module": null,
  "licensed_music_eligibility_state": "ELIGIBLE",
  "status": "ok"
}
```

</details>

---

## Deprecated endpoints

These endpoints are deprecated — use the recommended alternatives. Retired ones respond with **410 Gone** and are never charged (see [Response Codes](../response-codes.md)); the rest still work but will be removed in a future version.

### ~~GET /v2/fbsearch/reels~~

!!! warning
    Gone: use /gql/topsearch (mostly reels)

### ~~GET /v2/fbsearch/topsearch~~

!!! warning
    Gone: use /gql/topsearch

### ~~GET /v2/search/accounts~~

!!! warning
    Switch to /v2/fbsearch/accounts — this endpoint will be deprecated soon. The current route doesn't support paging.

### ~~GET /v2/search/places~~

!!! warning
    Prefer using /v3/fbsearch/places as this endpoint will be deprecated soon

### ~~GET /v2/search/reels~~

!!! warning
    Gone: use /gql/topsearch (mostly reels)

### ~~GET /v2/search/topsearch~~

!!! warning
    Gone: use /gql/topsearch

---

**Ready to integrate?** First 100 requests free — [Get your API key →](https://hikerapi.com/p/7it8oc2i?utm_source=docs&utm_medium=cta&utm_content=api-v2-search){ target=_blank }
