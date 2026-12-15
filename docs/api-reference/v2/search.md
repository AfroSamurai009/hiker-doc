---
title: "Search endpoints (REST v2)"
description: "Search accounts, hashtags and music."
---

# Search endpoints (REST v2)

Search accounts, hashtags and music.

Every endpoint is a `GET` request with your key in the `x-access-key` header ([Authentication](../../getting-started/authentication.md)) and answers with JSON. Errors are listed in [Response codes](../response-codes.md).

| Endpoint | What it does |
|----------|--------------|
| [`/v3/fbsearch/accounts`](#get-v3fbsearchaccounts) | Search accounts by keyword, with pagination |
| [`/v2/fbsearch/accounts`](#get-v2fbsearchaccounts) | Search accounts by keyword, with pagination |
| [`/v2/search/music`](#get-v2searchmusic) | Search audio tracks by keyword, with pagination |
| [`/v2/search/hashtags`](#get-v2searchhashtags) | Search hashtags by keyword, with pagination |

## <span class="http-method">GET</span> `/v3/fbsearch/accounts` { #get-v3fbsearchaccounts .endpoint data-toc-label="/v3/fbsearch/accounts" }

Search accounts by keyword, with pagination.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `query` | string | Yes | Text to search for |
| `page_token` | string | No | The cursor is short-lived: request the next page right away, otherwise duplicates are possible. |

**Pagination:** the cursor of the next page is `page_token` of the response. Pass it as `page_token`. An empty value means it was the last page.

**Returns** a JSON object as Instagram returns it. It has no fixed schema, see the example.

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/v3/fbsearch/accounts?query=natgeo"
    # Next page: add page_token=... from the previous response
    ```

=== "Python SDK"

    ```python
    from hikerapi import Client

    cl = Client(token="YOUR_TOKEN")
    result = cl.fbsearch_accounts_v3(query="natgeo")
    # Next page: cl.fbsearch_accounts_v3(query="natgeo", page_token="...")
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/v3/fbsearch/accounts",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"query": "natgeo"},
        timeout=30,
    )
    # Next page: add "page_token": "..." to params
    response.raise_for_status()
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/v3/fbsearch/accounts?query=natgeo",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    // Next page: add page_token=... to the query
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/Search/fbsearch_accounts_v3_fbsearch_accounts_get){ .explorer-link target=_blank rel=noopener }

<details data-search-exclude>
<summary>Example response (abridged: long lists and strings are cut)</summary>

```json
{
  "num_results": 20,
  "users": [
    {
      "strong_id__": "787132",
      "coeff_weight": null,
      "fbid_v2": 17841400573960012,
      "is_active": null,
      "pk": 787132,
      "pk_id": "787132",
      "all_media_count": null,
      "allowed_commenter_type": null,
      "following_tag_count": null,
      "is_verified_search_boosted": false,
      "liked_clips_count": null,
      "reel_auto_archive": null,
      "search_serp_type": 3,
      "text_post_app_take_a_break_setting": null,
      "third_party_downloads_enabled": 2,
      "live_invite_only_branding_enabled": null,
      "id": "787132",
      "full_name": "National Geographic",
      "has_onboarded_to_text_post_app": null,
      "is_private": false,
      "is_verified": true,
      "profile_pic_id": "3865702555259028436_787132",
      "profile_pic_url": "https://scontent-iad6-1.cdninstagram.com/...",
      "username": "natgeo",
      "account_badges": [],
      "ai_agent_owner_username": null,
      "has_anonymous_profile_picture": false,
      "interop_messaging_user_fbid": null,
      "is_ai_user": null,
      "is_ring_creator": false,
      "latest_reel_media": 1775659002,
      "reachability_status": null,
      "reel_media_seen_timestamp": null,
      "should_show_category": true,
      "show_ig_app_switcher_badge": true,
      "show_ring_award": false,
      "show_text_post_app_badge": true,
      "unseen_count": 0,
      "aigm_account_label_info": null,
      "live_broadcast_id": null,
      "live_broadcast_visibility": null,
      "social_context": "274M followers",
      "search_social_context": "274M followers",
      "search_social_context_snippet_type": "typeahead_follow_count",
      "search_social_context_facepiles": null
    },
    {
      "strong_id__": "18091046",
      "coeff_weight": null,
      "fbid_v2": 17841401291380282,
      "is_active": null,
      "pk": 18091046,
      "pk_id": "18091046",
      "all_media_count": null,
      "allowed_commenter_type": null,
      "following_tag_count": null,
      "is_verified_search_boosted": false,
      "liked_clips_count": null,
      "reel_auto_archive": null,
      "search_serp_type": 3,
      "text_post_app_take_a_break_setting": null,
      "third_party_downloads_enabled": 2,
      "live_invite_only_branding_enabled": null,
      "id": "18091046",
      "full_name": "National Geographic TV",
      "has_onboarded_to_text_post_app": null,
      "is_private": false,
      "is_verified": true,
      "profile_pic_id": "3865691934048399589_18091046",
      "profile_pic_url": "https://scontent-iad6-1.cdninstagram.com/...",
      "username": "natgeotv",
      "account_badges": [],
      "ai_agent_owner_username": null,
      "has_anonymous_profile_picture": false,
      "interop_messaging_user_fbid": null,
      "is_ai_user": null,
      "is_ring_creator": false,
      "latest_reel_media": 1775600255,
      "reachability_status": null,
      "reel_media_seen_timestamp": null,
      "should_show_category": true,
      "show_ig_app_switcher_badge": false,
      "show_ring_award": false,
      "show_text_post_app_badge": true,
      "unseen_count": 0,
      "aigm_account_label_info": null,
      "live_broadcast_id": null,
      "live_broadcast_visibility": null,
      "social_context": "7.3M followers",
      "search_social_context": "7.3M followers",
      "search_social_context_snippet_type": "typeahead_follow_count",
      "search_social_context_facepiles": null
    }
  ],
  "has_more": true,
  "rank_token": "1775669263684|d6b7fcade63be922896df1a2fa779e1ec48e7babab33d377ec998b0ed3cd9de8",
  "clear_client_cache": false,
  "page_token": "e9b86a326ab540b988097ce0830a66cd",
  "status": "ok"
}
```

</details>

## <span class="http-method">GET</span> `/v2/fbsearch/accounts` { #get-v2fbsearchaccounts .endpoint data-toc-label="/v2/fbsearch/accounts" }

Search accounts by keyword, with pagination.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `query` | string | Yes | Text to search for |
| `page_token` | string | No | The cursor is short-lived: request the next page right away, otherwise duplicates are possible. |
| `safe_int` | boolean | No | Convert all big integers to strings |

**Pagination:** the cursor of the next page is `page_token` of the response. Pass it as `page_token`. An empty value means it was the last page.

**Returns** a JSON object as Instagram returns it. It has no fixed schema, see the example.

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/v2/fbsearch/accounts?query=natgeo"
    # Next page: add page_token=... from the previous response
    ```

=== "Python SDK"

    ```python
    from hikerapi import Client

    cl = Client(token="YOUR_TOKEN")
    result = cl.fbsearch_accounts_v2(query="natgeo")
    # Next page: cl.fbsearch_accounts_v2(query="natgeo", page_token="...")
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/v2/fbsearch/accounts",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"query": "natgeo"},
        timeout=30,
    )
    # Next page: add "page_token": "..." to params
    response.raise_for_status()
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/v2/fbsearch/accounts?query=natgeo",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    // Next page: add page_token=... to the query
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/Search/fbsearch_accounts_v2_fbsearch_accounts_get){ .explorer-link target=_blank rel=noopener }

<details data-search-exclude>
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

## <span class="http-method">GET</span> `/v2/search/music` { #get-v2searchmusic .endpoint data-toc-label="/v2/search/music" }

Search audio tracks by keyword, with pagination.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `query` | string | Yes | Text to search for |
| `next_max_id` | string | No | The cursor is short-lived: request the next page right away, otherwise duplicates are possible. |
| `safe_int` | boolean | No | Convert all big integers to strings |

**Pagination:** the cursor of the next page is `page_info.next_max_id` of the response. Pass it as `next_max_id`. An empty value means it was the last page.

**Returns** a JSON object as Instagram returns it. It has no fixed schema, see the example.

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/v2/search/music?query=natgeo"
    # Next page: add next_max_id=... from the previous response
    ```

=== "Python SDK"

    ```python
    from hikerapi import Client

    cl = Client(token="YOUR_TOKEN")
    result = cl.search_music_v2(query="natgeo")
    # Next page: cl.search_music_v2(query="natgeo", next_max_id="...")
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/v2/search/music",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"query": "natgeo"},
        timeout=30,
    )
    # Next page: add "next_max_id": "..." to params
    response.raise_for_status()
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/v2/search/music?query=natgeo",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    // Next page: add next_max_id=... to the query
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/Search/search_music_v2_search_music_get){ .explorer-link target=_blank rel=noopener }

<details data-search-exclude>
<summary>Example response (abridged: long lists and strings are cut)</summary>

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

## <span class="http-method">GET</span> `/v2/search/hashtags` { #get-v2searchhashtags .endpoint data-toc-label="/v2/search/hashtags" }

Search hashtags by keyword, with pagination.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `query` | string | Yes | Text to search for |
| `page_token` | string | No | The cursor is short-lived: request the next page right away, otherwise duplicates are possible. |
| `safe_int` | boolean | No | Convert all big integers to strings |

**Pagination:** the cursor of the next page is `page_token` of the response. Pass it as `page_token`. An empty value means it was the last page.

**Returns** a JSON object as Instagram returns it. It has no fixed schema, see the example.

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/v2/search/hashtags?query=love"
    # Next page: add page_token=... from the previous response
    ```

=== "Python SDK"

    ```python
    from hikerapi import Client

    cl = Client(token="YOUR_TOKEN")
    result = cl.search_hashtags_v2(query="love")
    # Next page: cl.search_hashtags_v2(query="love", page_token="...")
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/v2/search/hashtags",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"query": "love"},
        timeout=30,
    )
    # Next page: add "page_token": "..." to params
    response.raise_for_status()
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/v2/search/hashtags?query=love",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    // Next page: add page_token=... to the query
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/Search/search_hashtags_v2_search_hashtags_get){ .explorer-link target=_blank rel=noopener }

<details data-search-exclude>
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

## Deprecated endpoints

Use the alternative named for each endpoint. Retired endpoints answer **410 Gone** and are never charged, see [Response codes](../response-codes.md). The rest still work and will be removed in a future version.

### <del><span class="http-method">GET</span> `/v3/fbsearch/topsearch`</del> { #get-v3fbsearchtopsearch .endpoint data-toc-label="/v3/fbsearch/topsearch" }

!!! warning
    Gone: use [`/gql/topsearch`](../gql/index.md#get-gqltopsearch)

### <del><span class="http-method">GET</span> `/v3/fbsearch/reels`</del> { #get-v3fbsearchreels .endpoint data-toc-label="/v3/fbsearch/reels" }

!!! warning
    Gone: use [`/gql/topsearch`](../gql/index.md#get-gqltopsearch) (mostly reels)

### <del><span class="http-method">GET</span> `/v2/fbsearch/reels`</del> { #get-v2fbsearchreels .endpoint data-toc-label="/v2/fbsearch/reels" }

!!! warning
    Gone: use [`/gql/topsearch`](../gql/index.md#get-gqltopsearch) (mostly reels)

### <del><span class="http-method">GET</span> `/v2/search/accounts`</del> { #get-v2searchaccounts .endpoint data-toc-label="/v2/search/accounts" }

!!! warning
    Switch to [`/v2/fbsearch/accounts`](#get-v2fbsearchaccounts) — this endpoint will be deprecated soon. The current route doesn't support paging.

### <del><span class="http-method">GET</span> `/v2/search/topsearch`</del> { #get-v2searchtopsearch .endpoint data-toc-label="/v2/search/topsearch" }

!!! warning
    Gone: use [`/gql/topsearch`](../gql/index.md#get-gqltopsearch)

### <del><span class="http-method">GET</span> `/v2/search/reels`</del> { #get-v2searchreels .endpoint data-toc-label="/v2/search/reels" }

!!! warning
    Gone: use [`/gql/topsearch`](../gql/index.md#get-gqltopsearch) (mostly reels)

### <del><span class="http-method">GET</span> `/v2/search/places`</del> { #get-v2searchplaces .endpoint data-toc-label="/v2/search/places" }

!!! warning
    Gone: use [`/v2/location/search`](locations.md#get-v2locationsearch) (different contract)

### <del><span class="http-method">GET</span> `/v2/fbsearch/topsearch`</del> { #get-v2fbsearchtopsearch .endpoint data-toc-label="/v2/fbsearch/topsearch" }

!!! warning
    Gone: use [`/gql/topsearch`](../gql/index.md#get-gqltopsearch)

### <del><span class="http-method">GET</span> `/v3/fbsearch/places`</del> { #get-v3fbsearchplaces .endpoint data-toc-label="/v3/fbsearch/places" }

!!! warning
    Gone: use [`/v2/location/search`](locations.md#get-v2locationsearch) (different contract)

### <del><span class="http-method">GET</span> `/v2/fbsearch/places`</del> { #get-v2fbsearchplaces .endpoint data-toc-label="/v2/fbsearch/places" }

!!! warning
    Gone: use [`/v2/location/search`](locations.md#get-v2locationsearch) (different contract)

---

New to HikerAPI? [Get an API key](https://hikerapi.com/p/7it8oc2i?utm_source=docs&utm_medium=cta&utm_content=api-v2-search){ target=_blank } with 100 free requests.
