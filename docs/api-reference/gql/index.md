---
title: "GraphQL endpoints"
description: "Endpoints backed by Instagram's GraphQL API: profiles, posts, reels, followers, comments, stories, hashtags and locations. You call them with plain GET requests, not GraphQL queries."
---

# GraphQL endpoints

Endpoints backed by Instagram's GraphQL API: profiles, posts, reels, followers, comments, stories, hashtags and locations. You call them with plain GET requests, not GraphQL queries.

Every endpoint is a `GET` request with your key in the `x-access-key` header ([Authentication](../../getting-started/authentication.md)) and answers with JSON. Errors are listed in [Response codes](../response-codes.md).

| Endpoint | What it does |
|----------|--------------|
| [`/gql/topsearch`](#get-gqltopsearch) | Search accounts and posts by keyword, in one ranked list |
| [`/gql/user/medias`](#get-gqlusermedias) | Posts of a user, one page per call |
| [`/gql/user/following/chunk`](#get-gqluserfollowingchunk) | Accounts a user follows, one page per call |
| [`/gql/user/followers/chunk`](#get-gqluserfollowerschunk) | Followers of a user, one page per call |
| [`/gql/user/reposts`](#get-gqluserreposts) | Posts a user has reposted, one page per call |
| [`/gql/user/clips`](#get-gqluserclips) | Reels of a user, one page per call, optionally by views |
| [`/g2/user/followers`](#get-g2userfollowers) | Followers of a user, one page per call |
| [`/g2/user/following`](#get-g2userfollowing) | Accounts a user follows, one page per call |
| [`/gql/user/about`](#get-gqluserabout) | "About this account" panel: country, date joined, former usernames |
| [`/g2/user/clips`](#get-g2userclips) | Reels of a user from Instagram's web API |
| [`/g2/user/followers/search`](#get-g2userfollowerssearch) | Search among the followers of a user, with pagination |
| [`/g2/user/following/search`](#get-g2userfollowingsearch) | Search among the accounts a user follows, with pagination |
| [`/g2/user/medias`](#get-g2usermedias) | Posts of a user, one page per call |
| [`/g2/user/posts`](#get-g2userposts) | Posts of a user by username from Instagram's web API |
| [`/g2/user/reposts`](#get-g2userreposts) | Posts a user has reposted, from Instagram's web API |
| [`/g2/user/tagged`](#get-g2usertagged) | Posts a user is tagged in, from Instagram's web API |
| [`/gql/user/highlights`](#get-gqluserhighlights) | Story highlights of a user from Instagram's web API |
| [`/gql/user/stories`](#get-gqluserstories) | Active stories of a user from Instagram's web API |
| [`/gql/user/stories/typed`](#get-gqluserstoriestyped) | Active stories of a user as typed objects |
| [`/gql/user/web_profile_info`](#get-gqluserweb_profile_info) | Profile by user ID from Instagram's web profile request |
| [`/gql/media/usertags`](#get-gqlmediausertags) | Accounts tagged in up to 10 posts |
| [`/gql/media/likers`](#get-gqlmedialikers) | Accounts that liked a post, without pagination |
| [`/gql/media/clips_metadata`](#get-gqlmediaclips_metadata) | Audio and music info of up to 10 reels |
| [`/gql/comment/likers/chunk`](#get-gqlcommentlikerschunk) | Accounts that liked a comment, one page per call |
| [`/g2/media/comments`](#get-g2mediacomments) | Comments of a post from Instagram's web API |
| [`/g2/hashtag/medias`](#get-g2hashtagmedias) | Posts with a hashtag, ranked the way the app shows them |
| [`/g2/location/by/id`](#get-g2locationbyid) | Place by ID: name, coordinates, category, description |
| [`/g2/location/web/by/id`](#get-g2locationwebbyid) | Place by ID from Instagram's web API: category, coordinates, hours |
| [`/gql/highlight/by/id`](#get-gqlhighlightbyid) | Highlight with its stories, from Instagram's web API |

## <span class="http-method">GET</span> `/gql/topsearch` { #get-gqltopsearch .endpoint data-toc-label="/gql/topsearch" }

Search accounts and posts by keyword, in one ranked list.

Returns top accounts AND top media interleaved in one stream —
discriminate by `__typename` (`XDTUserDict` / `XDTMediaDict`).

`flat=true` returns flat `items[]` instead of `stream_rows`.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `query` | string | Yes | Text to search for |
| `end_cursor` | string | No | The cursor is short-lived: request the next page right away, otherwise duplicates are possible. |
| `flat` | boolean | No | Flatten stream_rows into a single items[] list. Default: `false` |

**Pagination:** the cursor of the next page is `end_cursor` of the response when you pass `flat=true`. Pass it as `end_cursor`. An empty value means it was the last page.

**Returns** a JSON object as Instagram returns it. It has no fixed schema, see the example.

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/gql/topsearch?query=natgeo"
    # Next page: add end_cursor=... from the previous response
    ```

=== "Python SDK"

    ```python
    from hikerapi import Client

    cl = Client(token="YOUR_TOKEN")
    result = cl.topsearch_gql(query="natgeo")
    # Next page: cl.topsearch_gql(query="natgeo", end_cursor="...")
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/gql/topsearch",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"query": "natgeo"},
        timeout=30,
    )
    # Next page: add "end_cursor": "..." to params
    response.raise_for_status()
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/gql/topsearch?query=natgeo",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    // Next page: add end_cursor=... to the query
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/Search/topsearch_gql_topsearch_get){ .explorer-link target=_blank rel=noopener }

<details data-search-exclude>
<summary>Example response (abridged: long lists and strings are cut)</summary>

```json
{
  "stream_rows": [
    {
      "data": {
        "__typename": "Query",
        "strong_id__": null,
        "1$xdt_fbsearch__top_serp_graphql(after:$after,first:null,request_data:{\"is_discovery_grid_enabled\":$is_discovery_grid_enabled,\"is_pagination_request\":$is_pagination_request,\"journey_session_id\":$journey_session_id,\"post_id\":$post_id,\"query\":$query,\"requested_unit_types\":$requested_unit_types,\"search_session_id\":$search_session_id,\"serp_origination_context\":$serp_origination_context,\"serp_session_id\":$serp_session_id,\"turn_id\":$turn_id})": {
          "edges": [
            {
              "__typename": "XDTTopSerpGraphQLConnectionEdge",
              "strong_id__": null,
              "node": {
                "__typename": "XDTTopSerpMetaAIHCMUnit",
                "strong_id__": null,
                "is_fulfilled__(name:\"XDTTopSerpUnitInterface\")": true,
                "unit_type": "META_AI_HCM",
                "is_fulfilled__(name:\"XDTTopSerpMetaAIHCMUnit\")": true
              },
              "cursor": null
            }
          ]
        }
      },
      "extensions": {
        "is_final": false,
        "server_metadata": {
          "request_start_time_ms": 1775669295929,
          "time_at_flush_ms": 1775669296099
        }
      },
      "status": "ok"
    },
    {
      "path": [
        "1$xdt_fbsearch__top_serp_graphql(after:$after,first:null,request_data:{\"is_discovery_grid_enabled\":$is_discovery_grid_en…",
        "edges",
        0
      ],
      "label": "TopSerpMetaAIHCMFragment__force_flush",
      "data": {
        "is_fulfilled__(name:\"XDTTopSerpMetaAIHCMUnit\")": true,
        "1$meta_ai_hcm(hcm_request_data:{\"entrypoint\":$hcm_entrypoint})": [
          {
            "is_fulfilled__(name:\"XDTMetaAIHCMCompletion\")": true,
            "status": "FETCHING",
            "text_response_id": null,
            "text": null,
            "text_request_id": null,
            "replacement_text": null,
            "is_final_text_chunk": false,
            "module_type": "RESPONSE",
            "prompts_display_behavior": "HIDE_BEHIND_SEE_MORE",
            "search_plugin_response": null,
            "prompts": null,
            "entities": null,
            "debug_information": null
          }
        ]
      },
      "extensions": {
        "is_final": false
      }
    },
    [
      {
        "path": [
          "1$xdt_fbsearch__top_serp_graphql(after:$after,first:null,request_data:{\"is_discovery_grid_enabled\":$is_discovery_grid_en…",
          "edges",
          1
        ],
        "label": "units",
        "data": {
          "__typename": "XDTTopSerpGraphQLConnectionEdge",
          "strong_id__": null,
          "node": {
            "__typename": "XDTTopSerpHeaderUnit",
            "strong_id__": null,
            "is_fulfilled__(name:\"XDTTopSerpUnitInterface\")": true,
            "unit_type": "HEADER",
            "is_fulfilled__(name:\"XDTTopSerpHeaderUnit\")": true,
            "header": "Accounts"
          },
          "cursor": null
        },
        "extensions": {
          "is_final": false,
          "fulfilled_payloads": [
            {
              "label": "TopSerpHeaderFragment__force_flush",
              "path": [
                "1$xdt_fbsearch__top_serp_graphql(after:$after,first:null,request_data:{\"is_discovery_grid_enabled\":$is_discovery_grid_en…",
                "edges",
                1
              ]
            }
          ]
        }
      }
    ]
  ]
}
```

</details>

## <span class="http-method">GET</span> `/gql/user/medias` { #get-gqlusermedias .endpoint data-toc-label="/gql/user/medias" }

Posts of a user, one page per call.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `user_id` | string | Yes | User ID (`pk`), for example `787132` |
| `profile_grid_items_cursor` | string | No | The cursor is short-lived: request the next page right away, otherwise duplicates are possible. |
| `flat` | boolean | No | Flatten nested media objects into a single list. Default: `false` |

**Pagination:** the cursor of the next page is `profile_grid_items_cursor` of the response when you pass `flat=true`. Pass it as `profile_grid_items_cursor`. An empty value means it was the last page.

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/gql/user/medias?user_id=787132"
    # Next page: add profile_grid_items_cursor=... from the previous response
    ```

=== "Python SDK"

    ```python
    from hikerapi import Client

    cl = Client(token="YOUR_TOKEN")
    result = cl.user_medias_gql(user_id="787132")
    # Next page: cl.user_medias_gql(user_id="787132", profile_grid_items_cursor="...")
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/gql/user/medias",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"user_id": "787132"},
        timeout=30,
    )
    # Next page: add "profile_grid_items_cursor": "..." to params
    response.raise_for_status()
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/gql/user/medias?user_id=787132",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    // Next page: add profile_grid_items_cursor=... to the query
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/User%20Profile/user_medias_gql_user_medias_get){ .explorer-link target=_blank rel=noopener }

<details data-search-exclude>
<summary>Example response (abridged: long lists and strings are cut)</summary>

```json
{
  "stream_rows": [
    {
      "data": {
        "__typename": "Query",
        "strong_id__": null,
        "1$xdt_api__v1__profile_timeline(_request_data:{\"count\":$count,\"exclude_comment\":$exclude_comment,\"fetch_all_highlights\":$fetch_all_highlights,\"fetch_media_for_highlights\":$include_associated_highlights,\"fetch_profile_grid_items\":$fetch_profile_grid_items,\"is_pull_to_refresh\":$is_pull_to_refresh,\"max_id\":$max_id,\"pinned_profile_grid_items_ids\":$pinned_profile_grid_items_ids,\"profile_grid_items_cursor\":$profile_grid_items_cursor},user_id:$user_id)": {
          "is_fulfilled__(name:\"XDTProfileFeedDict\")": true,
          "__typename": "XDTProfileFeedDict",
          "strong_id__": null,
          "is_fulfilled__(name:\"XDTHintableResponse\")": true,
          "client_hints": {
            "is_fulfilled__(name:\"XDTClientHints\")": true,
            "version": 4,
            "media": [
              {
                "is_fulfilled__(name:\"XDTMediaHint\")": true,
                "resources": [
                  {
                    "is_fulfilled__(name:\"XDTMediaResourceHint\")": true,
                    "image": {
                      "is_fulfilled__(name:\"XDTImageCandidate\")": true,
                      "width": 750,
                      "height": 1333,
                      "url": "https://scontent-lga3-3.cdninstagram.com/...",
                      "scans_profile": "e35"
                    }
                  }
                ]
              }
            ]
          }
        }
      },
      "extensions": {
        "is_final": false,
        "fulfilled_payloads": [
          {
            "label": "ClientHintsResponse__force_flush",
            "path": [
              "1$xdt_api__v1__profile_timeline(_request_data:{\"count\":$count,\"exclude_comment\":$exclude_comment,\"fetch_all_highlights\":…"
            ]
          }
        ],
        "server_metadata": {
          "request_start_time_ms": 1775669043059,
          "time_at_flush_ms": 1775669043410
        }
      },
      "status": "ok"
    }
  ]
}
```

</details>

## <span class="http-method">GET</span> `/gql/user/following/chunk` { #get-gqluserfollowingchunk .endpoint data-toc-label="/gql/user/following/chunk" }

Accounts a user follows, one page per call.

**Cost:** 2 requests per call, 1 with `force=true`. See [Request costs](../../guides/request-costs.md).

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `user_id` | string | Yes | User ID (`pk`), for example `787132` |
| `end_cursor` | string | No | The cursor is short-lived: request the next page right away, otherwise duplicates are possible. |
| `force` | boolean | No | Skip account privacy check |

**Pagination:** the cursor of the next page is the second item of the response array. Pass it as `end_cursor`. An empty value means it was the last page.

**Returns** an array of two items: the list of [`UserShort`](../objects.md#usershort) objects, then the cursor for the next page (string or null).

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/gql/user/following/chunk?user_id=787132"
    # Next page: add end_cursor=... from the previous response
    ```

=== "Python SDK"

    ```python
    from hikerapi import Client

    cl = Client(token="YOUR_TOKEN")
    result = cl.user_following_chunk_gql(user_id="787132")
    # Next page: cl.user_following_chunk_gql(user_id="787132", end_cursor="...")
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/gql/user/following/chunk",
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
      "https://api.hikerapi.com/gql/user/following/chunk?user_id=787132",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    // Next page: add end_cursor=... to the query
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/User%20Profile/user_following_chunk_gql_user_following_chunk_get){ .explorer-link target=_blank rel=noopener }

<details data-search-exclude>
<summary>Example response</summary>

```json
[
  [
    {
      "pk": "68012770661",
      "id": "68012770661",
      "username": "natgeofamily",
      "full_name": "National Geographic Family",
      "profile_pic_url": "https://scontent-lga3-1.cdninstagram.com/...",
      "is_private": false,
      "is_verified": false
    },
    {
      "pk": "20650647",
      "id": "20650647",
      "username": "russwest44",
      "full_name": "Russell Westbrook",
      "profile_pic_url": "https://scontent-lga3-2.cdninstagram.com/...",
      "is_private": false,
      "is_verified": true
    },
    {
      "pk": "3956077735",
      "id": "3956077735",
      "username": "borgeousland",
      "full_name": "Børge Ousland",
      "profile_pic_url": "https://scontent-lga3-2.cdninstagram.com/...",
      "is_private": false,
      "is_verified": true
    }
  ],
  "QVFCWGNtMTAzWDZLY3lvRk8wSFdDX3VTcDRrbDhmV3lCcXBaZGVaekU1azZ6SG9WWmZyaUJRZzNKb2MzcmJObm5TdzNJRjhoN2FOS3R3WEFRVjluZ2Zzcg=="
]
```

</details>

## <span class="http-method">GET</span> `/gql/user/followers/chunk` { #get-gqluserfollowerschunk .endpoint data-toc-label="/gql/user/followers/chunk" }

Followers of a user, one page per call.

**Cost:** 2 requests per call, 1 with `force=true`. See [Request costs](../../guides/request-costs.md).

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `user_id` | string | Yes | User ID (`pk`), for example `787132` |
| `end_cursor` | string | No | The cursor is short-lived: request the next page right away, otherwise duplicates are possible. |
| `force` | boolean | No | Skip account privacy check |

**Pagination:** the cursor of the next page is the second item of the response array. Pass it as `end_cursor`. An empty value means it was the last page.

**Returns** an array of two items: the list of [`UserShortWithReel`](../objects.md#usershortwithreel) objects, then the cursor for the next page (string or null).

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/gql/user/followers/chunk?user_id=787132"
    # Next page: add end_cursor=... from the previous response
    ```

=== "Python SDK"

    ```python
    from hikerapi import Client

    cl = Client(token="YOUR_TOKEN")
    result = cl.user_followers_chunk_gql(user_id="787132")
    # Next page: cl.user_followers_chunk_gql(user_id="787132", end_cursor="...")
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/gql/user/followers/chunk",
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
      "https://api.hikerapi.com/gql/user/followers/chunk?user_id=787132",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    // Next page: add end_cursor=... to the query
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/User%20Profile/user_followers_chunk_gql_user_followers_chunk_get){ .explorer-link target=_blank rel=noopener }

<details data-search-exclude>
<summary>Example response</summary>

```json
[
  [
    {
      "pk": "39306753607",
      "id": "39306753607",
      "username": "mollahnathan",
      "full_name": "Nathan Mollah",
      "profile_pic_url": "https://scontent-lax3-2.cdninstagram.com/...",
      "is_private": false,
      "is_verified": false,
      "reel": {
        "id": 39306753607,
        "expiring_at": 1775755446,
        "has_pride_media": false,
        "latest_reel_media": 0,
        "owner": {
          "id": 39306753607,
          "profile_pic_url": "https://scontent-lax3-2.cdninstagram.com/...",
          "username": "mollahnathan"
        }
      }
    },
    {
      "pk": "79702408816",
      "id": "79702408816",
      "username": "ilsrtr",
      "full_name": "李 聖 靈 統 領",
      "profile_pic_url": "https://scontent-lax3-1.cdninstagram.com/...",
      "is_private": false,
      "is_verified": false,
      "reel": {
        "id": 79702408816,
        "expiring_at": 1775755446,
        "has_pride_media": false,
        "latest_reel_media": 1775643912,
        "owner": {
          "id": 79702408816,
          "profile_pic_url": "https://scontent-lax3-1.cdninstagram.com/...",
          "username": "ilsrtr"
        }
      }
    },
    {
      "pk": "32456705511",
      "id": "32456705511",
      "username": "was_wildanimalssurvival",
      "full_name": "Wild Animals Survival",
      "profile_pic_url": "https://scontent-lax3-1.cdninstagram.com/...",
      "is_private": false,
      "is_verified": false,
      "reel": {
        "id": 32456705511,
        "expiring_at": 1775755446,
        "has_pride_media": false,
        "latest_reel_media": 0,
        "owner": {
          "id": 32456705511,
          "profile_pic_url": "https://scontent-lax3-1.cdninstagram.com/...",
          "username": "was_wildanimalssurvival"
        }
      }
    }
  ],
  "QVFDVHduT05fM3B5SnIyNko4X3VHRVBSMXdURU9vaWEtVm5OVFB4OGszMEpZcVpOaTB5N1RRSU9haVozOTFpNURoeEhXN1hOVHkyRlFsZldnYmcybVEtQg=="
]
```

</details>

## <span class="http-method">GET</span> `/gql/user/reposts` { #get-gqluserreposts .endpoint data-toc-label="/gql/user/reposts" }

Posts a user has reposted, one page per call.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `user_id` | string | Yes | User ID (`pk`), for example `787132` |
| `repost_next_max_id` | string | No | The cursor is short-lived: request the next page right away, otherwise duplicates are possible. |
| `flat` | boolean | No | Flatten nested response into simple items list. Default: `false` |

**Pagination:** the cursor of the next page is `max_id` of the response when you pass `flat=true`. Pass it as `repost_next_max_id`. An empty value means it was the last page.

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/gql/user/reposts?user_id=787132"
    # Next page: add repost_next_max_id=... from the previous response
    ```

=== "Python SDK"

    ```python
    from hikerapi import Client

    cl = Client(token="YOUR_TOKEN")
    result = cl.user_reposts_gql(user_id="787132")
    # Next page: cl.user_reposts_gql(user_id="787132", repost_next_max_id="...")
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/gql/user/reposts",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"user_id": "787132"},
        timeout=30,
    )
    # Next page: add "repost_next_max_id": "..." to params
    response.raise_for_status()
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/gql/user/reposts?user_id=787132",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    // Next page: add repost_next_max_id=... to the query
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/User%20Profile/fetch_user_reposts_query_gql_user_reposts_get){ .explorer-link target=_blank rel=noopener }

<details data-search-exclude>
<summary>Example response (abridged: long lists and strings are cut)</summary>

```json
{
  "data": {
    "__typename": "Query",
    "strong_id__": null,
    "1$fetch__XDTUserDict(id:$id)": {
      "__typename": "XDTUserDict",
      "strong_id__": "787132",
      "id": "787132",
      "username": "natgeo",
      "1$user_reposts_timeline(max_id:$max_id)": {
        "is_fulfilled__(name:\"XDTProfileFeedDict\")": true,
        "repost_grid_items": [
          {
            "item_type": "media",
            "media": {
              "__typename": "XDTMediaDict",
              "strong_id__": "3870843069143258083_30018101",
              "id": "3870843069143258083_30018101",
              "is_fulfilled__(name:\"XDTMediaDict\")": true,
              "all_previous_submitters": null,
              "carousel_media": null,
              "carousel_media_count": null,
              "carousel_media_pending_post_count": null,
              "channel_tag_data": null,
              "content_views_count": null,
              "enable_media_notes_production": true,
              "enable_waist": true,
              "facepile_top_likers": null,
              "gen_ai_detection_method": {
                "detection_method": "NONE"
              },
              "has_delayed_metadata": false,
              "image_versions2": {
                "additional_candidates": {
                  "first_frame": {
                    "height": 1136,
                    "scans_profile": "e15",
                    "url": "https://scontent-lax7-1.cdninstagram.com/...",
                    "width": 640
                  },
                  "igtv_first_frame": {
                    "height": 1136,
                    "scans_profile": "e15",
                    "url": "https://scontent-lax7-1.cdninstagram.com/...",
                    "width": 640
                  },
                  "smart_frame": null
                },
                "candidates": [
                  {
                    "estimated_scans_sizes": [
                      7834,
                      15669,
                      23504
                    ],
                    "height": 1280,
                    "scans_profile": "e15",
                    "url": "https://scontent-lax3-2.cdninstagram.com/...",
                    "width": 720
                  }
                ],
                "scrubber_spritesheet_info_candidates": {
                  "default": {
                    "file_size_kb": 504,
                    "max_thumbnails_per_sprite": 105,
                    "rendered_width": 96,
                    "sprite_height": 1232,
                    "sprite_width": 1500,
                    "1fthumbnail_duration": 1.4113333333333333,
                    "thumbnail_height": 176,
                    "thumbnail_width": 100,
                    "thumbnails_per_row": 15,
                    "total_thumbnail_num_per_sprite": 105,
                    "1fvideo_length": 148.19
                  }
                },
                "smart_thumbnail_enabled": null
              },
              "is_dismiss_pending_media_banner": null,
              "main_feed_carousel_starting_media_id": null,
              "media_cropping_info": {
                "four_by_three_crop": {
                  "1fcrop_bottom": 0.842105263157894,
                  "1fcrop_left": 0.0,
                  "1fcrop_right": 1.0,
                  "1fcrop_top": 0.092426187419768
                },
                "square_crop": null
              },
              "media_notes": {
                "is_fulfilled__(name:\"XDTMediaNotesResponse\")": true,
                "items": [
                  {
                    "audience": 7,
                    "1lcreated_at": 1775668091,
                    "has_translation": false,
                    "id": "18067580990658315",
                    "note_response_info": null,
                    "note_style": 13,
                    "reactions": [],
                    "text": "",
                    "user": {
                      "__typename": "XDTUserDict",
                      "strong_id__": "787132",
                      "id": "787132",
                      "profile_pic_url": "https://scontent-lax7-1.cdninstagram.com/...",
                      "username": "natgeo"
                    },
                    "user_id": "787132"
                  }
                ]
              },
              "media_repost_count": 1,
              "media_reposter_bottomsheet_enabled": false,
              "media_type": 2,
              "open_carousel_submission_state": null,
              "open_to_public_submission_description_text": null,
              "organic_cta_info": null,
              "organic_cta_type": null,
              "organic_tracking_token": "eyJ2ZXJzaW9uIjo1LCJwYXlsb2FkIjp7ImlzX2FuYWx5dGljc190cmFja2VkIjp0cnVlLCJ1dWlkIjoiZGE4MGE2NDlhNGU1NGMzNGEzYmY0YWMyMzUwMjBh…",
              "original_height": 1920,
              "original_width": 1080,
              "pk": "3870843069143258083",
              "product_type": "clips",
              "profile_grid_thumbnail_fitting_style": "UNSET",
              "save_count": null,
              "story_prompts": null,
              "1ltaken_at": 1775660746,
              "1ftallest_media_aspect_ratio": null,
              "timeline_pinned_user_ids": [],
              "user": {
                "__typename": "XDTUserDict",
                "strong_id__": "30018101",
                "id": "30018101",
                "account_type": 2,
                "all_media_count": null,
                "allowed_commenter_type": null,
                "can_boost_post": null,
                "can_see_organic_insights": null,
                "fan_club_info": {
                  "autosave_to_exclusive_highlight": null,
                  "connected_member_count": null,
                  "fan_club_id": null,
                  "fan_club_name": null,
                  "fan_consideration_page_revamp_eligiblity": null,
                  "has_enough_subscribers_for_ssc": null,
                  "is_fan_club_gifting_eligible": null,
                  "is_fan_club_referral_eligible": null,
                  "subscriber_count": null
                },
                "fbid_v2": "17841400063030469",
                "feed_post_reshare_disabled": false,
                "full_name": "Hollywood Records",
                "has_anonymous_profile_picture": false,
                "has_onboarded_to_text_post_app": null,
                "interop_messaging_user_fbid": "102264417840763",
                "is_active_on_text_post_app": true,
                "is_favorite": false,
                "is_private": false,
                "is_unpublished": false,
                "is_verified": true,
                "liked_clips_count": null,
                "pk": "30018101",
                "profile_pic_id": "3801355028326713704_30018101",
                "profile_pic_url": "https://scontent-lax7-1.cdninstagram.com/...",
                "reel_auto_archive": null,
                "show_account_transparency_details": true,
                "show_insights_terms": null,
                "third_party_downloads_enabled": 1,
                "transparency_product_enabled": false,
                "username": "hollywoodrecords"
              },
              "wearable_attribution_info": null,
              "accessibility_caption": null,
              "are_remixes_crosspostable": true,
              "attribution_content_url": null,
              "audience": null,
              "autodub_status": null,
              "boost_unavailable_identifier": null,
              "boost_unavailable_reason": null,
              "boost_upsell_banner_payload": null,
              "boosted_post_id": null,
              "boosted_status": null,
              "byoa_langs": null,
              "can_modify_carousel": null,
              "can_see_insights_as_brand": false,
              "can_view_more_preview_comments": false,
              "can_viewer_reshare": true,
              "can_viewer_save": true,
              "caption": {
                "__typename": "XDTCommentDict",
                "strong_id__": "18067566809658315",
                "pk": "18067566809658315",
                "bit_flags": 0,
                "content_type": "comment",
                "1lcreated_at": 1775660697,
                "1lcreated_at_utc": 1775660697,
                "did_report_as_spam": false,
                "has_translation": null,
                "is_covered": false,
                "is_ranked_comment": false,
                "media_id": "3870843069143258083",
                "private_reply_status": 0,
                "share_enabled": false,
                "status": "Active",
                "text": "We are all one, vibrating together. 🙏🍃 @maejor dives into the inspiration behind @natgeo’s Earth Moods: Frequencies, Vol…",
                "type": 1,
                "user": {
                  "__typename": "XDTUserDict",
                  "strong_id__": "30018101",
                  "id": "30018101",
                  "1fcoeff_weight": null,
                  "fbid_v2": "17841400063030469",
                  "follower_count": 306651,
                  "full_name": "Hollywood Records",
                  "has_onboarded_to_text_post_app": null,
                  "is_active": null,
                  "is_private": false,
                  "is_verified": true,
                  "pk": "30018101",
                  "profile_pic_id": "3801355028326713704_30018101",
                  "profile_pic_url": "https://scontent-lax7-1.cdninstagram.com/...",
                  "social_context": null,
                  "username": "hollywoodrecords"
                }
              },
              "caption_add_on": null,
              "caption_is_edited": false,
              "carousel_last_edited_at": null,
              "client_cache_key": "Mzg3MDg0MzA2OTE0MzI1ODA4Mw==.3",
              "clips_attribution_info": null,
              "clips_karaoke_caption": null,
              "clips_captions": null,
              "clips_captions_translations_urls": null,
              "clips_tab_pinned_user_ids": [],
              "clips_text": null,
              "coauthor_producer_can_see_organic_insights": false,
              "coauthor_producers": [
                {
                  "__typename": "XDTUserDict",
                  "strong_id__": "18091046",
                  "id": "18091046",
                  "full_name": "National Geographic TV",
                  "is_private": false,
                  "is_verified": true,
                  "pk": "18091046",
                  "profile_pic_id": "3865691934048399589_18091046",
                  "profile_pic_url": "https://scontent-lax7-1.cdninstagram.com/...",
                  "username": "natgeotv"
                }
              ],
              "code": "DW3_0NFkRPj",
              "comment_count": 0,
              "comment_inform_treatment": {
                "action_type": null,
                "should_have_inform_treatment": false,
                "text": "",
                "url": null
              },
              "comment_likes_enabled": true,
              "comment_threading_enabled": true,
              "comments_disabled": null,
              "community_notes_info": {
                "enable_submission_friction": false,
                "has_viewer_submitted_note": false,
                "note_submission_disabled": false
              },
              "creative_config": null,
              "creator_viewer_insights": null,
              "crosspost": null,
              "crosspost_metadata": {
                "fb_crosspost_deeplink_profile_id": null,
                "fb_crosspost_fbid": null,
                "fb_downstream_use_xpost_metadata": {
                  "downstream_use_xpost_deny_reason": "NONE"
                },
                "is_feedback_aggregated": null,
                "th_unified_feedback_row_tap_target_url": null,
                "unified_feedback_enabled": null
              },
              "deleted_reason": 0,
              "dominant_color": null,
              "fb_comment_count": null,
              "fb_like_count": null,
              "fb_play_count": null,
              "filter_type": 0,
              "fundraiser_tag": {
                "beneficiary_name": null,
                "beneficiary_username": null,
                "can_viewer_donate": null,
                "can_viewer_remove_fundraiser_tag": null,
                "contextual_title_str": null,
                "formatted_amount_raised": null,
                "formatted_fundraiser_progress_info_text": null,
                "formatted_goal_amount": null,
                "fundraiser_id": null,
                "fundraiser_owner_username": null,
                "fundraiser_title": null,
                "fundraiser_type": null,
                "has_standalone_fundraiser": false,
                "is_media_owner_fundraiser_owner": null,
                "progress_str": null,
                "show_fundraiser_owner_attribution": null,
                "thumbnail_display_url": null
              },
              "has_audio": true,
              "has_hidden_comments": null,
              "has_liked": false,
              "has_more_comments": false,
              "has_reshares": null,
              "has_shared_to_fb": 0,
              "has_tagged_users": true,
              "has_viewer_saved": null,
              "hide_view_all_comment_entrypoint": true,
              "ig_media_sharing_disabled": false,
              "ig_play_count": 3228,
              "igbio_product": null,
              "inline_composer_display_condition": null,
              "1finline_composer_imp_trigger_time": null,
              "invited_coauthor_producers": [],
              "is_artist_pick": false,
              "is_auto_created": null,
              "is_comments_gif_composer_enabled": true,
              "is_currently_promoting_by_sponsor": null,
              "is_cutout_sticker_allowed": false,
              "is_dash_eligible": 1,
              "is_eligible_for_media_note_recs_nux": null,
              "is_fb_only": null,
              "is_in_profile_grid": false,
              "is_organic_product_tagging_eligible": true,
              "is_paid_partnership": false,
              "is_post_live": null,
              "is_post_live_clips_media": false,
              "is_quiet_post": false,
              "is_reshare_of_text_post_app_media_in_ig": false,
              "is_reuse_allowed": false,
              "is_shared_from_basel": null,
              "is_third_party_downloads_eligible": true,
              "is_visual_reply_commenter_notice_enabled": true,
              "like_and_view_counts_disabled": false,
              "like_count": 51,
              "media_attributions_data": [],
              "location": null,
              "mashup_info": null,
              "max_num_visible_preview_comments": 2,
              "media_notice": null,
              "media_overlay_info": null,
              "music_metadata": null,
              "mv_link": null,
              "number_of_qualities": 4,
              "original_media_has_visual_reply_media": false,
              "owner": {
                "__typename": "XDTUserDict",
                "strong_id__": "30018101",
                "id": "30018101",
                "can_see_quiet_post_attribution": true,
                "fbid_v2": "17841400063030469",
                "feed_post_reshare_disabled": false,
                "full_name": "Hollywood Records",
                "has_anonymous_profile_picture": false,
                "is_favorite": false,
                "is_private": false,
                "is_unpublished": false,
                "is_verified": true,
                "pk": "30018101",
                "profile_pic_id": "3801355028326713704_30018101",
                "profile_pic_url": "https://scontent-lax7-1.cdninstagram.com/...",
                "show_account_transparency_details": true,
                "transparency_product_enabled": false,
                "username": "hollywoodrecords"
              },
              "photo_of_you": false,
              "play_count": 3228,
              "preview": null,
              "product_collection_tag": null,
              "product_suggestions": null,
              "product_tags": null,
              "profile_grid_control_enabled": false,
              "reshare_count": 0,
              "share_count_disabled": false,
              "shimmed_mv_link": null,
              "should_request_ads": false,
              "should_show_author_pog_for_tagged_media_shared_to_profile_grid": false,
              "social_context": [],
              "sticker_translations_enabled": null,
              "subscribe_cta_visible": false,
              "threads_xpost_deny_reason": null,
              "top_likers": [],
              "translated_video_subtitles": null,
              "upcoming_event": null,
              "usertags": null,
              "video_codec": "vp09.00.21.08.00.01.01.01.00",
              "1fvideo_duration": 148.20799255371094,
              "video_sticker_locales": [],
              "1fvideo_subtitles_confidence": null,
              "video_subtitles_enabled": null,
              "video_subtitles_locale": null,
              "video_subtitles_status": null,
              "video_subtitles_uri": null,
              "video_versions": [
                {
                  "height": 1280,
                  "id": "1430983184998566v",
                  "type": 101,
                  "url": "https://scontent-lax3-1.cdninstagram.com/...",
                  "width": 720
                }
              ],
              "view_count": null,
              "visibility": null,
              "visual_comment_reply_sticker_info": null,
              "visual_replies_info": null,
              "xpost_deny_reason": null,
              "xpost_deny_reason_enum": null,
              "floating_context_items": []
            }
          }
        ],
        "repost_next_max_id": "QVFCSG5IOHEtcG9fejFjTE14dEY0NXVlX1VoZWQ5b1ZCaDRkNHhpdDR1QXlodUNjcmZndkQtUFRpLWlWQ0Vta1pkc09ldlhMRGFvN0kxSDY3U1hKYmtGWA==",
        "repost_more_available": true
      }
    }
  },
  "extensions": {
    "is_final": true,
    "fulfilled_payloads": [
      {
        "label": "DeferrableSharedMedia",
        "path": [
          "1$fetch__XDTUserDict(id:$id)",
          "1$user_reposts_timeline(max_id:$max_id)",
          "repost_grid_items"
        ]
      }
    ],
    "server_metadata": {
      "request_start_time_ms": 1775669047333,
      "time_at_flush_ms": 1775669048592
    }
  },
  "status": "ok"
}
```

</details>

## <span class="http-method">GET</span> `/gql/user/clips` { #get-gqluserclips .endpoint data-toc-label="/gql/user/clips" }

Reels of a user, one page per call, optionally by views.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `user_id` | string | Yes | User ID (`pk`), for example `787132` |
| `max_id` | string | No | The cursor is short-lived: request the next page right away, otherwise duplicates are possible. |
| `sort_by_views` | boolean | No | `true` to get the most viewed reels first. Default: `false` |
| `flat` | boolean | No | Flatten nested media objects into a single list. Default: `false` |

**Pagination:** the cursor of the next page is `max_id` of the response when you pass `flat=true`. Pass it as `max_id`. An empty value means it was the last page.

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/gql/user/clips?user_id=787132"
    # Next page: add max_id=... from the previous response
    ```

=== "Python SDK"

    ```python
    from hikerapi import Client

    cl = Client(token="YOUR_TOKEN")
    result = cl.user_clips_gql(user_id="787132")
    # Next page: cl.user_clips_gql(user_id="787132", max_id="...")
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/gql/user/clips",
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
      "https://api.hikerapi.com/gql/user/clips?user_id=787132",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    // Next page: add max_id=... to the query
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/User%20Profile/user_clips_gql_user_clips_get){ .explorer-link target=_blank rel=noopener }

<details data-search-exclude>
<summary>Example response (abridged: long lists and strings are cut)</summary>

```json
{
  "stream_rows": [
    {
      "data": {
        "__typename": "Query",
        "strong_id__": null,
        "1$xdt_user_clips_graphql(data:$data)": {
          "is_fulfilled__(name:\"XDTGraphqlUserClipsResponse\")": true,
          "first_seen_media_id": null,
          "just_watched_context": null,
          "items": [
            {
              "media": {
                "__typename": "XDTMediaDict",
                "strong_id__": "3870025531093850440_1029649300",
                "id": "3870025531093850440_1029649300",
                "is_fulfilled__(name:\"XDTMediaDict\")": true,
                "clips_tab_pinned_user_ids": [],
                "clips_trial": null,
                "enable_media_notes_production": true,
                "inventory_source": null,
                "media_notes": {
                  "items": []
                },
                "floating_context_items": [],
                "media_overlay_info": null,
                "wearable_attribution_info": null,
                "image_versions2": {
                  "additional_candidates": {
                    "first_frame": {
                      "height": 1136,
                      "scans_profile": "e15",
                      "url": "https://scontent-jnb2-1.cdninstagram.com/...",
                      "width": 640
                    },
                    "igtv_first_frame": {
                      "width": 640,
                      "height": 1136,
                      "url": "https://scontent-jnb2-1.cdninstagram.com/...",
                      "scans_profile": "e15"
                    },
                    "smart_frame": null
                  },
                  "candidates": [
                    {
                      "height": 1333,
                      "scans_profile": "e35",
                      "url": "https://scontent-jnb2-1.cdninstagram.com/...",
                      "width": 750
                    }
                  ],
                  "smart_thumbnail_enabled": null,
                  "scrubber_spritesheet_info_candidates": {
                    "default": {
                      "1fvideo_length": 60.727,
                      "thumbnail_width": 100,
                      "thumbnail_height": 176,
                      "1fthumbnail_duration": 0.578352380952381,
                      "sprite_urls": [
                        "https://scontent-jnb2-1.cdninstagram.com/v/t51.71878-15/661377490_4446710915609804_6368747692439450584_n.jpg?_nc_ht=scon…"
                      ],
                      "thumbnails_per_row": 15,
                      "total_thumbnail_num_per_sprite": 105,
                      "max_thumbnails_per_sprite": 105,
                      "sprite_width": 1500,
                      "sprite_height": 1232,
                      "rendered_width": 96,
                      "file_size_kb": 271
                    }
                  }
                },
                "media_type": 2,
                "original_height": 1920,
                "original_width": 1080,
                "pk": "3870025531093850440",
                "play_count": 2626281,
                "product_type": "clips",
                "video_versions": [
                  {
                    "height": 1280,
                    "id": "4284559321859069v",
                    "type": 101,
                    "url": "https://scontent-jnb2-1.cdninstagram.com/...",
                    "width": 720
                  }
                ],
                "1fvideo_duration": 60.736000061035156,
                "meta_ai_content_deep_dive_prompt_v2": null,
                "meta_ai_contextual_voice_data": null,
                "crosspost_metadata": {
                  "fb_downstream_use_xpost_metadata": {
                    "downstream_use_xpost_deny_reason": "NONE"
                  }
                },
                "mv_link": null,
                "shimmed_mv_link": null
              }
            }
          ]
        }
      },
      "extensions": {
        "is_final": false,
        "server_metadata": {
          "request_start_time_ms": 1775669050005,
          "time_at_flush_ms": 1775669050307
        }
      },
      "status": "ok"
    }
  ]
}
```

</details>

## <span class="http-method">GET</span> `/g2/user/followers` { #get-g2userfollowers .endpoint data-toc-label="/g2/user/followers" }

Followers of a user, one page per call.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `user_id` | string | Yes | User ID (`pk`), for example `787132` |
| `page_id` | string | No | The cursor is short-lived: request the next page right away, otherwise duplicates are possible. |

**Pagination:** the cursor of the next page is `next_page_id` of the response. Pass it as `page_id`. An empty value means it was the last page.

**Returns** an object with Instagram's JSON in `response` and the cursor for the next page in `next_page_id` ([`PageResponse`](../objects.md#pageresponse)).

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/g2/user/followers?user_id=787132"
    # Next page: add page_id=... from the previous response
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/g2/user/followers",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"user_id": "787132"},
        timeout=30,
    )
    # Next page: add "page_id": "..." to params
    response.raise_for_status()
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/g2/user/followers?user_id=787132",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    // Next page: add page_id=... to the query
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/User%20Profile/user_followers_g2_user_followers_get){ .explorer-link target=_blank rel=noopener }

<details data-search-exclude>
<summary>Example response</summary>

```json
{
  "response": {
    "users": [
      {
        "__typename": "XDTUserDict",
        "strong_id__": "43714748721",
        "id": "43714748721",
        "is_fulfilled__(name:\"XDTUserDict\")": true,
        "allowed_commenter_type": null,
        "fbid_v2": "17841443821634343",
        "full_name": "",
        "has_anonymous_profile_picture": true,
        "interop_messaging_user_fbid": null,
        "is_private": true,
        "is_verified": false,
        "1llatest_reel_media": 0,
        "liked_clips_count": null,
        "account_badges": [],
        "social_context": null,
        "pk": "43714748721",
        "profile_pic_id": null,
        "profile_pic_url": "https://scontent-phx1-1.cdninstagram.com/...",
        "reel_auto_archive": null,
        "username": "shruti_pvttttttt",
        "all_media_count": null
      },
      {
        "__typename": "XDTUserDict",
        "strong_id__": "60997697028",
        "id": "60997697028",
        "is_fulfilled__(name:\"XDTUserDict\")": true,
        "allowed_commenter_type": null,
        "fbid_v2": "17841460990844712",
        "full_name": "자살",
        "has_anonymous_profile_picture": false,
        "interop_messaging_user_fbid": null,
        "is_private": true,
        "is_verified": false,
        "1llatest_reel_media": 0,
        "liked_clips_count": null,
        "account_badges": [],
        "social_context": null,
        "pk": "60997697028",
        "profile_pic_id": "3860713229006140436_60997697028",
        "profile_pic_url": "https://scontent-lax7-1.cdninstagram.com/...",
        "reel_auto_archive": null,
        "username": "sisforspiderman",
        "all_media_count": null
      },
      {
        "__typename": "XDTUserDict",
        "strong_id__": "39562800177",
        "id": "39562800177",
        "is_fulfilled__(name:\"XDTUserDict\")": true,
        "allowed_commenter_type": null,
        "fbid_v2": "17841439365335350",
        "full_name": "Zoran Pirel",
        "has_anonymous_profile_picture": false,
        "interop_messaging_user_fbid": null,
        "is_private": false,
        "is_verified": false,
        "1llatest_reel_media": 0,
        "liked_clips_count": null,
        "account_badges": [],
        "social_context": null,
        "pk": "39562800177",
        "profile_pic_id": "3868362992077388192_39562800177",
        "profile_pic_url": "https://scontent-lax3-2.cdninstagram.com/...",
        "reel_auto_archive": null,
        "username": "zpirel2026",
        "all_media_count": null
      }
    ],
    "next_max_id": null,
    "should_limit_list_of_followers": true
  },
  "next_page_id": null
}
```

</details>

## <span class="http-method">GET</span> `/g2/user/following` { #get-g2userfollowing .endpoint data-toc-label="/g2/user/following" }

Accounts a user follows, one page per call.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `user_id` | string | Yes | User ID (`pk`), for example `787132` |
| `page_id` | string | No | The cursor is short-lived: request the next page right away, otherwise duplicates are possible. |

**Pagination:** the cursor of the next page is `next_page_id` of the response. Pass it as `page_id`. An empty value means it was the last page.

**Returns** an object with Instagram's JSON in `response` and the cursor for the next page in `next_page_id` ([`PageResponse`](../objects.md#pageresponse)).

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/g2/user/following?user_id=787132"
    # Next page: add page_id=... from the previous response
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/g2/user/following",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"user_id": "787132"},
        timeout=30,
    )
    # Next page: add "page_id": "..." to params
    response.raise_for_status()
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/g2/user/following?user_id=787132",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    // Next page: add page_id=... to the query
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/User%20Profile/user_following_g2_user_following_get){ .explorer-link target=_blank rel=noopener }

<details data-search-exclude>
<summary>Example response</summary>

```json
{
  "response": {
    "users": [
      {
        "__typename": "XDTUserDict",
        "strong_id__": "14331657700",
        "id": "14331657700",
        "is_fulfilled__(name:\"XDTUserDict\")": true,
        "allowed_commenter_type": null,
        "fbid_v2": "17841414211021457",
        "full_name": "ナショナルジオグラフィック日本版",
        "has_anonymous_profile_picture": false,
        "interop_messaging_user_fbid": null,
        "is_private": false,
        "is_verified": false,
        "1llatest_reel_media": 0,
        "liked_clips_count": null,
        "account_badges": [],
        "social_context": null,
        "pk": "14331657700",
        "profile_pic_id": "2073867961613189688_14331657700",
        "profile_pic_url": "https://scontent-iad6-1.cdninstagram.com/...",
        "reel_auto_archive": null,
        "username": "natgeomagjp",
        "all_media_count": null
      },
      {
        "__typename": "XDTUserDict",
        "strong_id__": "8958735",
        "id": "8958735",
        "is_fulfilled__(name:\"XDTUserDict\")": true,
        "allowed_commenter_type": null,
        "fbid_v2": "17841401882050139",
        "full_name": "Christie Hemm Klok",
        "has_anonymous_profile_picture": false,
        "interop_messaging_user_fbid": null,
        "is_private": false,
        "is_verified": true,
        "1llatest_reel_media": 0,
        "liked_clips_count": null,
        "account_badges": [],
        "social_context": null,
        "pk": "8958735",
        "profile_pic_id": "3354861487016662033_8958735",
        "profile_pic_url": "https://scontent-iad3-1.cdninstagram.com/...",
        "reel_auto_archive": null,
        "username": "christiehemmklok",
        "all_media_count": null
      },
      {
        "__typename": "XDTUserDict",
        "strong_id__": "12802178",
        "id": "12802178",
        "is_fulfilled__(name:\"XDTUserDict\")": true,
        "allowed_commenter_type": null,
        "fbid_v2": "17841400065340200",
        "full_name": "Stephanie Mei-Ling",
        "has_anonymous_profile_picture": false,
        "interop_messaging_user_fbid": null,
        "is_private": false,
        "is_verified": true,
        "1llatest_reel_media": 0,
        "liked_clips_count": null,
        "account_badges": [],
        "social_context": null,
        "pk": "12802178",
        "profile_pic_id": "3274170007750843044_12802178",
        "profile_pic_url": "https://scontent-iad6-1.cdninstagram.com/...",
        "reel_auto_archive": null,
        "username": "stephaniemeiling",
        "all_media_count": null
      }
    ],
    "next_max_id": "25",
    "has_more": true
  },
  "next_page_id": "25"
}
```

</details>

## <span class="http-method">GET</span> `/gql/user/about` { #get-gqluserabout .endpoint data-toc-label="/gql/user/about" }

"About this account" panel: country, date joined, former usernames.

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
      "https://api.hikerapi.com/gql/user/about?id=787132"
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/gql/user/about",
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
      "https://api.hikerapi.com/gql/user/about?id=787132",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/User%20Profile/user_about_gql_user_about_get){ .explorer-link target=_blank rel=noopener }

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

## <span class="http-method">GET</span> `/g2/user/clips` { #get-g2userclips .endpoint data-toc-label="/g2/user/clips" }

Reels of a user from Instagram's web API.

Web alternative to [`/gql/user/clips`](#get-gqluserclips) with its own raw envelope and cursor.

Pass next_page_id as page_id. Serving-viewer data is omitted.
Media items are reduced web profile cards (about 30-40 fields instead of
~180 in the mobile route); video_versions and other video data may be
missing. Not a drop-in replacement: JSON layout and cursor differ.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `user_id` | string | Yes | User ID (`pk`), for example `787132` |
| `page_id` | string | No | The cursor is short-lived: request the next page right away, otherwise duplicates are possible. |
| `count` | integer | No | Requested page size; Instagram currently returns at most 12. Default: `12` |

**Pagination:** the cursor of the next page is `next_page_id` of the response. Pass it as `page_id`. An empty value means it was the last page.

**Returns** an object with Instagram's JSON in `response` and the cursor for the next page in `next_page_id` ([`PageResponse`](../objects.md#pageresponse)).

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/g2/user/clips?user_id=787132"
    # Next page: add page_id=... from the previous response
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/g2/user/clips",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"user_id": "787132"},
        timeout=30,
    )
    # Next page: add "page_id": "..." to params
    response.raise_for_status()
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/g2/user/clips?user_id=787132",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    // Next page: add page_id=... to the query
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/User%20Profile/user_clips_g2_user_clips_get){ .explorer-link target=_blank rel=noopener }

<details data-search-exclude>
<summary>Example response (abridged: long lists and strings are cut)</summary>

```json
{
  "response": {
    "data": {
      "fetch__XDTUserDict": {
        "clips_connection": {
          "edges": [
            {
              "node": {
                "media": {
                  "pk": "4010760174779391973",
                  "id": "4010760174779391973_787132",
                  "code": "DepFSEJAl_l",
                  "media_overlay_info": null,
                  "carousel_media": null,
                  "boosted_status": null,
                  "boost_unavailable_identifier": null,
                  "boost_unavailable_reason": null,
                  "user": {
                    "pk": "787132",
                    "id": "787132",
                    "aigm_account_label_info": {
                      "attribution_label_text": null,
                      "is_auto_detected": false,
                      "is_enabled": false,
                      "is_manually_enabled": false
                    }
                  },
                  "product_type": "clips",
                  "play_count": 663521,
                  "view_count": null,
                  "like_and_view_counts_disabled": false,
                  "comment_count": 125,
                  "like_count": 24858,
                  "audience": null,
                  "clips_tab_pinned_user_ids": [],
                  "media_type": 2,
                  "image_versions2": {
                    "candidates": [
                      {
                        "height": 1920,
                        "url": "https://scontent-dfw5-2.cdninstagram.com/...",
                        "width": 1080
                      }
                    ]
                  },
                  "preview": null,
                  "original_height": 1920,
                  "original_width": 1080,
                  "ai_interactive_embodiment_attachment_style_info": null,
                  "coauthor_producers": [],
                  "is_fb_only": null,
                  "is_internal_only": null,
                  "longform_clip_metadata": null
                },
                "__typename": "XDTClipsItemDict"
              },
              "cursor": null
            }
          ],
          "page_info": {
            "end_cursor": "AQHTHVPqacyweVDYabtrDrQkBe2g2sbYpJvojCwMQseUxWZfZly4v8ZTFWtCzsKoUzTsgdEvWs_-g5s6wvjaF9V4eQ",
            "has_next_page": true
          }
        },
        "id": "787132"
      }
    },
    "extensions": {
      "server_metadata": {
        "request_start_time_ms": 1792408760141,
        "time_at_flush_ms": 1792408760553
      },
      "is_final": true
    }
  },
  "next_page_id": "AQHTHVPqacyweVDYabtrDrQkBe2g2sbYpJvojCwMQseUxWZfZly4v8ZTFWtCzsKoUzTsgdEvWs_-g5s6wvjaF9V4eQ"
}
```

</details>

## <span class="http-method">GET</span> `/g2/user/followers/search` { #get-g2userfollowerssearch .endpoint data-toc-label="/g2/user/followers/search" }

Search among the followers of a user, with pagination.

Search among followers of a user, the way the Instagram app does it.

Returns one page of followers whose username or full name matches `query`;
pass `next_page_id` back as `page_id` for the next page. Replaces the older
[`/v1/user/search/followers`](../v1/user.md#get-v1usersearchfollowers).

If a whole username is not found, search by a part of it without the
leading and trailing `.` and `_` (for `_.john.doe._` search `john`):
Instagram can return nothing for such a username even when that account
is a follower.

**Cost:** 2 requests per call, 1 with `force=true`. See [Request costs](../../guides/request-costs.md).

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `user_id` | string | Yes | User ID (`pk`), for example `787132` |
| `query` | string | Yes | Part of a username or full name; drop `.` and `_` at the edges |
| `page_id` | string | No | The cursor is short-lived: request the next page right away, otherwise duplicates are possible. |
| `force` | boolean | No | Skip account privacy check |

**Pagination:** the cursor of the next page is `next_page_id` of the response. Pass it as `page_id`. An empty value means it was the last page.

**Returns** an object with Instagram's JSON in `response` and the cursor for the next page in `next_page_id` ([`PageResponse`](../objects.md#pageresponse)).

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/g2/user/followers/search?user_id=787132&query=john"
    # Next page: add page_id=... from the previous response
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/g2/user/followers/search",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"user_id": "787132", "query": "john"},
        timeout=30,
    )
    # Next page: add "page_id": "..." to params
    response.raise_for_status()
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/g2/user/followers/search?user_id=787132&query=john",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    // Next page: add page_id=... to the query
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/User%20Profile/user_followers_search_g2_user_followers_search_get){ .explorer-link target=_blank rel=noopener }

<details data-search-exclude>
<summary>Example response</summary>

```json
{
  "response": {
    "users": [
      {
        "__typename": "XDTUserDict",
        "strong_id__": "49544204912",
        "id": "49544204912",
        "is_fulfilled__(name:\"XDTUserDict\")": true,
        "allowed_commenter_type": null,
        "fbid_v2": "17841449587373025",
        "full_name": "Meriem _:)",
        "has_anonymous_profile_picture": false,
        "interop_messaging_user_fbid": null,
        "is_private": true,
        "unseen_count": null,
        "is_verified": false,
        "1llatest_reel_media": 0,
        "account_badges": [],
        "social_context": null,
        "profile_pic_id": "4029020125831213263_49544204912",
        "profile_pic_url": "https://instagram.fsjc1-4.fna.fbcdn.net/v/t51.82787-19/901924444_18059954342652913_3817044632386336957_n.jpg?stp=dst-jpg_e0_s150x150_tt6&efg=eyJ2ZW5jb2RlX3RhZyI6InByb2ZpbGVfcGljLmRqYW5nby4xMDgwLmMyIn0&_nc_ht=instagram.fsjc1-4.fna.fbcdn.net&_nc_cat=101&_nc_oc=Q6cZ2gEv0emd5brLxJzfo9CIPrtHaV2RvKvCpQeWY8Srq4JtMwrIth9LLwy09kENQ8XYVpg&_nc_ohc=YksxbNDK9f8Q7kNvwElm81w&_nc_gid=UZCHTABrAEHGZR7nB_UkMg&edm=AIfao94BAAAA&ccb=7-5&ig_cache_key=GFxGwjXx60DLbilAAL34Mp3e3fg0bmNDAQAB1501500j-ccb7-5&_nc_ct=RQAsPBUCFQIAAAA&oh=00_AQSmR9oIYQMDiJrWpPphWYiGnUOpHsHICpBRPhV5eU7s0A&oe=6AFCF6DD&_nc_sid=9f8d40",
        "reel_auto_archive": null,
        "username": "momo_riem"
      },
      {
        "__typename": "XDTUserDict",
        "strong_id__": "26179867254",
        "id": "26179867254",
        "is_fulfilled__(name:\"XDTUserDict\")": true,
        "allowed_commenter_type": null,
        "fbid_v2": "17841426257622483",
        "full_name": "David Chávez",
        "has_anonymous_profile_picture": false,
        "interop_messaging_user_fbid": null,
        "is_private": true,
        "unseen_count": null,
        "is_verified": false,
        "1llatest_reel_media": 0,
        "account_badges": [],
        "social_context": null,
        "profile_pic_id": "3994778359193177898_26179867254",
        "profile_pic_url": "https://instagram.fsjc1-4.fna.fbcdn.net/v/t51.82787-19/825322338_18121295902875255_3473450530175243192_n.jpg?stp=dst-jpg_e0_s150x150_tt6&efg=eyJ2ZW5jb2RlX3RhZyI6InByb2ZpbGVfcGljLmRqYW5nby4xMDgwLmMyIn0&_nc_ht=instagram.fsjc1-4.fna.fbcdn.net&_nc_cat=103&_nc_oc=Q6cZ2gEv0emd5brLxJzfo9CIPrtHaV2RvKvCpQeWY8Srq4JtMwrIth9LLwy09kENQ8XYVpg&_nc_ohc=NjW5sJA-6DEQ7kNvwH0uJPa&_nc_gid=UZCHTABrAEHGZR7nB_UkMg&edm=AIfao94BAAAA&ccb=7-5&ig_cache_key=GGJrMTF3Hin9OGFAALjT-KPaLDQwbmNDAQAB1501500j-ccb7-5&_nc_ct=RQAsPBUCFQIAAAA&oh=00_AQThHfb_LmCIOIUE9W2GYPfW0p0QWxdM9wk7el-5Vl9UnQ&oe=6AFCCD97&_nc_sid=9f8d40",
        "reel_auto_archive": null,
        "username": "itsdave.chavsz"
      },
      {
        "__typename": "XDTUserDict",
        "strong_id__": "61789417933",
        "id": "61789417933",
        "is_fulfilled__(name:\"XDTUserDict\")": true,
        "allowed_commenter_type": null,
        "fbid_v2": "17841461738003677",
        "full_name": "Cole Elliott",
        "has_anonymous_profile_picture": false,
        "interop_messaging_user_fbid": null,
        "is_private": false,
        "unseen_count": null,
        "is_verified": false,
        "1llatest_reel_media": 0,
        "account_badges": [],
        "social_context": null,
        "profile_pic_id": "3997229964575665827_61789417933",
        "profile_pic_url": "https://instagram.fsjc1-4.fna.fbcdn.net/v/t51.82787-19/829842653_17990358930057934_3075412119551360650_n.jpg?stp=dst-jpg_e0_s150x150_tt6&efg=eyJ2ZW5jb2RlX3RhZyI6InByb2ZpbGVfcGljLmRqYW5nby4xMDgwLmMyIn0&_nc_ht=instagram.fsjc1-4.fna.fbcdn.net&_nc_cat=110&_nc_oc=Q6cZ2gEv0emd5brLxJzfo9CIPrtHaV2RvKvCpQeWY8Srq4JtMwrIth9LLwy09kENQ8XYVpg&_nc_ohc=3CCCo8gAaBsQ7kNvwH-OVJX&_nc_gid=UZCHTABrAEHGZR7nB_UkMg&edm=AIfao94BAAAA&ccb=7-5&ig_cache_key=GN1kdjHOamjZIuo-AIo_yksHD64qbmNDAQAB1501500j-ccb7-5&_nc_ct=RQAsPBUCFQIAAAA&oh=00_AQRJBqKDfG_xOc4e7QxhO5P1_WEOtLfHT-9WQb2FxkqGHw&oe=6AFCE594&_nc_sid=9f8d40",
        "reel_auto_archive": null,
        "username": "cole.elliott22"
      }
    ],
    "next_max_id": null,
    "should_limit_list_of_followers": true
  },
  "next_page_id": null
}
```

</details>

## <span class="http-method">GET</span> `/g2/user/following/search` { #get-g2userfollowingsearch .endpoint data-toc-label="/g2/user/following/search" }

Search among the accounts a user follows, with pagination.

Search among accounts a user follows, the way the Instagram app does it.

Returns one page of following users whose username or full name matches
`query`; pass `next_page_id` back as `page_id` for the next page. Replaces
the older [`/v1/user/search/following`](../v1/user.md#get-v1usersearchfollowing).

If a whole username is not found, search by a part of it without the
leading and trailing `.` and `_` (for `_.john.doe._` search `john`):
Instagram can return nothing for such a username even when the user
follows that account.

**Cost:** 2 requests per call, 1 with `force=true`. See [Request costs](../../guides/request-costs.md).

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `user_id` | string | Yes | User ID (`pk`), for example `787132` |
| `query` | string | Yes | Part of a username or full name; drop `.` and `_` at the edges |
| `page_id` | string | No | The cursor is short-lived: request the next page right away, otherwise duplicates are possible. |
| `force` | boolean | No | Skip account privacy check |

**Pagination:** the cursor of the next page is `next_page_id` of the response. Pass it as `page_id`. An empty value means it was the last page.

**Returns** an object with Instagram's JSON in `response` and the cursor for the next page in `next_page_id` ([`PageResponse`](../objects.md#pageresponse)).

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/g2/user/following/search?user_id=787132&query=a"
    # Next page: add page_id=... from the previous response
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/g2/user/following/search",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"user_id": "787132", "query": "a"},
        timeout=30,
    )
    # Next page: add "page_id": "..." to params
    response.raise_for_status()
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/g2/user/following/search?user_id=787132&query=a",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    // Next page: add page_id=... to the query
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/User%20Profile/user_following_search_g2_user_following_search_get){ .explorer-link target=_blank rel=noopener }

<details data-search-exclude>
<summary>Example response</summary>

```json
{
  "response": {
    "users": [
      {
        "__typename": "XDTUserDict",
        "strong_id__": "259925762",
        "id": "259925762",
        "is_fulfilled__(name:\"XDTUserDict\")": true,
        "allowed_commenter_type": null,
        "fbid_v2": "17841400652864061",
        "full_name": "Alia Bhatt 💛",
        "has_anonymous_profile_picture": false,
        "interop_messaging_user_fbid": "114150153309456",
        "is_private": false,
        "unseen_count": 0,
        "is_verified": true,
        "1llatest_reel_media": 0,
        "account_badges": [],
        "social_context": null,
        "profile_pic_id": "4023063307938398761_259925762",
        "profile_pic_url": "https://scontent-sea5-2.cdninstagram.com/...",
        "reel_auto_archive": null,
        "username": "aliaabhatt",
        "profile_update_info": []
      },
      {
        "__typename": "XDTUserDict",
        "strong_id__": "1029649300",
        "id": "1029649300",
        "is_fulfilled__(name:\"XDTUserDict\")": true,
        "allowed_commenter_type": null,
        "fbid_v2": "17841400519016088",
        "full_name": "National Geographic Animals",
        "has_anonymous_profile_picture": false,
        "interop_messaging_user_fbid": "122600375795297",
        "is_private": false,
        "unseen_count": 0,
        "is_verified": true,
        "1llatest_reel_media": 1794495620,
        "account_badges": [],
        "social_context": null,
        "profile_pic_id": "3887347951911616032_1029649300",
        "profile_pic_url": "https://scontent-sea5-2.cdninstagram.com/...",
        "reel_auto_archive": null,
        "username": "natgeoanimals",
        "profile_update_info": []
      },
      {
        "__typename": "XDTUserDict",
        "strong_id__": "225429667",
        "id": "225429667",
        "is_fulfilled__(name:\"XDTUserDict\")": true,
        "allowed_commenter_type": null,
        "fbid_v2": "17841400650013522",
        "full_name": "Joel Sartore- Photo Ark",
        "has_anonymous_profile_picture": false,
        "interop_messaging_user_fbid": "119370942783436",
        "is_private": false,
        "unseen_count": 0,
        "is_verified": true,
        "1llatest_reel_media": 0,
        "account_badges": [],
        "social_context": null,
        "profile_pic_id": null,
        "profile_pic_url": "https://scontent-sea5-1.cdninstagram.com/...",
        "reel_auto_archive": null,
        "username": "joelsartore",
        "profile_update_info": []
      }
    ],
    "next_max_id": "25",
    "has_more": true
  },
  "next_page_id": "25"
}
```

</details>

## <span class="http-method">GET</span> `/g2/user/medias` { #get-g2usermedias .endpoint data-toc-label="/g2/user/medias" }

Posts of a user, one page per call.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `user_id` | string | Yes | User ID (`pk`), for example `787132` |
| `next_page_id` | string | No | The cursor is short-lived: request the next page right away, otherwise duplicates are possible. |
| `flat` | boolean | No | Return the items as one flat list. Default: `true` |

**Pagination:** the cursor of the next page is `next_page_id` of the response. Pass it as `next_page_id`. An empty value means it was the last page.

**Returns** an object with Instagram's JSON in `response` and the cursor for the next page in `next_page_id` ([`PageResponse`](../objects.md#pageresponse)).

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/g2/user/medias?user_id=787132"
    # Next page: add next_page_id=... from the previous response
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/g2/user/medias",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"user_id": "787132"},
        timeout=30,
    )
    # Next page: add "next_page_id": "..." to params
    response.raise_for_status()
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/g2/user/medias?user_id=787132",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    // Next page: add next_page_id=... to the query
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/User%20Profile/user_medias_g2_user_medias_get){ .explorer-link target=_blank rel=noopener }

<details data-search-exclude>
<summary>Example response (abridged: long lists and strings are cut)</summary>

```json
{
  "response": {
    "is_fulfilled__(name:\"XDTProfileFeedDict\")": true,
    "pinned_profile_grid_items_ids": "",
    "profile_grid_items_cursor": "QVFCbGVKc0Nkc2NkVE5rUHZhbXZVWHluMnUxTGdmTkRaWS1Jb3N0bDZTbDdxbGRma0FIVkxtQWdYUDhJNTZMZ0EzXzE3LXhnR1VMTV9oU2MzQWNoekdTZw==",
    "more_available": true,
    "next_max_id": "3930350924921293024",
    "num_results": 9,
    "auto_load_more_enabled": true,
    "items": [
      {
        "__typename": "XDTMediaDict",
        "strong_id__": "3920738671208852726_787132",
        "id": "3920738671208852726_787132",
        "is_fulfilled__(name:\"XDTMediaDict\")": true,
        "is_unseen_by_viewer": false,
        "carousel_media_count": null,
        "carousel_media": null,
        "content_views_count": null,
        "image_versions2": {
          "additional_candidates": {
            "first_frame": {
              "height": 1136,
              "scans_profile": "e15",
              "url": "https://scontent-dfw6-2.cdninstagram.com/...",
              "width": 640
            },
            "igtv_first_frame": {
              "height": 1136,
              "scans_profile": "e15",
              "url": "https://scontent-dfw6-2.cdninstagram.com/...",
              "width": 640
            }
          },
          "candidates": [
            {
              "estimated_scans_sizes": [
                19047,
                38095,
                57143
              ],
              "height": 1333,
              "scans_profile": "e35",
              "url": "https://scontent-dfw5-2.cdninstagram.com/...",
              "width": 750
            }
          ],
          "scrubber_spritesheet_info_candidates": {
            "default": {
              "file_size_kb": 197,
              "max_thumbnails_per_sprite": 105,
              "rendered_width": 96,
              "sprite_height": 1232,
              "sprite_width": 1500,
              "1fthumbnail_duration": 1.0384761905,
              "thumbnail_height": 176,
              "thumbnail_width": 100,
              "thumbnails_per_row": 15,
              "total_thumbnail_num_per_sprite": 105,
              "1fvideo_length": 109.04
            }
          }
        },
        "media_cropping_info": null,
        "media_type": 2,
        "original_height": 1920,
        "original_width": 1080,
        "profile_grid_thumbnail_fitting_style": "UNSET",
        "product_type": "clips",
        "timeline_pinned_user_ids": [
          "18091046",
          "379895100",
          "787132"
        ],
        "user": {
          "__typename": "XDTUserDict",
          "strong_id__": "787132",
          "id": "787132",
          "account_type": 2,
          "all_media_count": null,
          "allowed_commenter_type": null,
          "can_boost_post": null,
          "can_see_organic_insights": null,
          "fan_club_info": {
            "autosave_to_exclusive_highlight": null,
            "connected_member_count": null,
            "fan_club_id": null,
            "fan_club_name": null,
            "fan_consideration_page_revamp_eligiblity": null,
            "has_enough_subscribers_for_ssc": null,
            "is_fan_club_referral_eligible": null,
            "is_fan_club_gifting_eligible": null,
            "subscriber_count": null
          },
          "fbid_v2": "17841400573960012",
          "feed_post_reshare_disabled": false,
          "full_name": "National Geographic",
          "has_anonymous_profile_picture": false,
          "has_onboarded_to_text_post_app": null,
          "interop_messaging_user_fbid": "113671860027320",
          "is_active_on_text_post_app": true,
          "is_favorite": false,
          "is_private": false,
          "is_unpublished": false,
          "is_verified": true,
          "liked_clips_count": null,
          "profile_pic_id": "3887353266858160741_787132",
          "profile_pic_url": "https://scontent-dfw6-2.cdninstagram.com/...",
          "reel_auto_archive": null,
          "show_account_transparency_details": true,
          "show_insights_terms": null,
          "third_party_downloads_enabled": 2,
          "transparency_product_enabled": false,
          "username": "natgeo"
        },
        "1ltaken_at": 1781625607,
        "media_ui_attributions_data": [],
        "linked_media_data": null,
        "linked_media_playlist_data": null,
        "is_eligible_for_shoppable_everything": null,
        "related_ads_pivots_media_info": "USER_NOT_IN_TEST_GROUP",
        "injected": null,
        "1lbrs_severity": 80,
        "ai_interactive_embodiment_attachment_style_info": null,
        "channel_tag_data": null,
        "story_prompts": null,
        "carousel_media_pending_post_count": null,
        "main_feed_carousel_starting_media_id": null,
        "1ftallest_media_aspect_ratio": null,
        "open_to_public_submission_description_text": null,
        "is_dismiss_pending_media_banner": null,
        "is_early_access_reel": false,
        "save_count": 17473,
        "enable_waist": true,
        "open_carousel_submission_state": null,
        "all_previous_submitters": null,
        "gen_ai_detection_method": {
          "detection_method": "NONE"
        },
        "ai_label_info": null,
        "organic_tracking_token": "eyJ2ZXJzaW9uIjo1LCJwYXlsb2FkIjp7ImlzX2FuYWx5dGljc190cmFja2VkIjp0cnVlLCJ1dWlkIjoiMjc3NmZhZTgwNWExNDE5MThiZjQ4NTA0NWM3MzMy…",
        "wearable_attribution_info": null,
        "accessibility_caption": null,
        "are_remixes_crosspostable": true,
        "crosspost": null,
        "crosspost_metadata": {
          "fb_crosspost_deeplink_profile_id": null,
          "fb_crosspost_fbid": null,
          "is_feedback_aggregated": null,
          "is_feed_feedback_aggregated": null,
          "th_unified_feedback_row_tap_target_url": null,
          "unified_feedback_enabled": null,
          "fb_downstream_use_xpost_metadata": {
            "downstream_use_xpost_deny_reason": "NONE"
          }
        },
        "cta_rendering_config": {
          "multiple_cta_style": null,
          "primary_cta_type": "NONE",
          "primary_cta": {
            "cta_type": null,
            "enable_swap_for_cdd": true,
            "enable_swap_for_rap": false
          },
          "secondary_cta_type": null,
          "secondary_cta": null
        },
        "attribution_content_url": null,
        "audience": null,
        "boost_unavailable_identifier": null,
        "boost_unavailable_reason": null,
        "boosted_post_id": null,
        "boosted_status": null,
        "original_media_has_visual_reply_media": false,
        "like_and_view_counts_disabled": false,
        "share_count_disabled": false,
        "code": "DZpQwxqimz2",
        "coauthor_producer_can_see_organic_insights": false,
        "coauthor_producers": [
          {
            "__typename": "XDTUserDict",
            "strong_id__": "191074609",
            "id": "191074609",
            "full_name": "Hulu",
            "is_private": false,
            "is_verified": true,
            "profile_pic_id": "3756416250542097738_191074609",
            "profile_pic_url": "https://scontent-dfw6-2.cdninstagram.com/...",
            "username": "hulu",
            "user_activation_info": {
              "activation_type": null
            }
          }
        ],
        "invited_coauthor_producers": [],
        "caption": {
          "__typename": "XDTCommentDict",
          "strong_id__": "18048063437557840",
          "pk": "18048063437557840",
          "bit_flags": 0,
          "content_type": "comment",
          "1lcreated_at": 1781625610,
          "1lcreated_at_utc": 1781625610,
          "did_report_as_spam": false,
          "fb_mentioned_users": null,
          "has_translation": null,
          "is_covered": false,
          "is_ranked_comment": false,
          "media_id": "3920738671208852726",
          "private_reply_status": 0,
          "share_enabled": false,
          "status": "Active",
          "text": "There's more to the story of Pompeii than just destruction. Join Tom Hiddleston as he traces the stories of those who ex…",
          "text_translation": "There's more to the story of Pompeii than just destruction. Join Tom Hiddleston as he traces the stories of those who ex…",
          "type": 1,
          "user": {
            "__typename": "XDTUserDict",
            "strong_id__": "787132",
            "id": "787132",
            "username": "natgeo",
            "full_name": "National Geographic",
            "is_private": false,
            "1fcoeff_weight": null,
            "social_context": null,
            "is_active": null,
            "is_verified": true,
            "profile_pic_id": "3887353266858160741_787132",
            "profile_pic_url": "https://scontent-dfw6-2.cdninstagram.com/...",
            "has_onboarded_to_text_post_app": null,
            "follower_count": 269145394,
            "fbid_v2": "17841400573960012"
          }
        },
        "caption_add_on": null,
        "caption_is_edited": false,
        "carousel_last_edited_at": null,
        "community_notes_info": {
          "has_viewer_submitted_note": false,
          "note_submission_disabled": false,
          "enable_submission_friction": false,
          "is_eligible_for_request_a_note": true
        },
        "can_modify_carousel": null,
        "can_viewer_save": true,
        "can_viewer_reshare": true,
        "eligible_insights_entrypoints": "NONE",
        "is_eligible_for_redesigned_insights": null,
        "has_liked": false,
        "top_likers": [],
        "facepile_top_likers": null,
        "floating_context_items": [],
        "social_context": [],
        "is_comments_gif_composer_enabled": false,
        "is_photo_comments_composer_enabled_for_author": false,
        "is_currently_promoting_by_sponsor": null,
        "is_cutout_sticker_allowed": false,
        "is_reuse_allowed": false,
        "is_post_live_clips_media": false,
        "is_quiet_post": false,
        "is_shared_from_basel": null,
        "media_attributions_data": [],
        "igbio_product": null,
        "location": null,
        "play_count": 4438023,
        "like_count": 127476,
        "client_cache_key": "MzkyMDczODY3MTIwODg1MjcyNg==.3",
        "filter_type": 0,
        "can_viewer_add_media_to_grid": null,
        "is_tagged_media_shared_to_viewer_profile_grid": false,
        "subscribe_cta_visible": false,
        "video_subtitles_locale": null,
        "translated_video_subtitles": null,
        "byoa_langs": null,
        "video_sticker_locales": [],
        "sticker_translations_enabled": null,
        "original_lang_for_translations": "en",
        "is_eligible_for_autodub": false,
        "is_eligible_for_autodub_upsell": false,
        "clips_captions": null,
        "snippets_overlays": null,
        "clips_captions_translations_urls": null,
        "clips_text": null,
        "should_request_ads": false,
        "is_paid_partnership": false,
        "sponsor_tags": null,
        "clips_tab_pinned_user_ids": [],
        "is_in_profile_grid": false,
        "profile_grid_control_enabled": false,
        "fundraiser_tag": {
          "beneficiary_username": null,
          "beneficiary_name": null,
          "can_viewer_donate": null,
          "contextual_title_str": null,
          "formatted_amount_raised": null,
          "formatted_fundraiser_progress_info_text": null,
          "formatted_goal_amount": null,
          "fundraiser_id": null,
          "fundraiser_title": null,
          "fundraiser_type": null,
          "has_standalone_fundraiser": false,
          "progress_str": null,
          "thumbnail_display_url": null,
          "is_media_owner_fundraiser_owner": null,
          "fundraiser_owner_username": null,
          "show_fundraiser_owner_attribution": null,
          "can_viewer_remove_fundraiser_tag": null
        },
        "comment_likes_enabled": true,
        "comments_disabled": null,
        "creative_config": null,
        "max_num_visible_preview_comments": 2,
        "has_more_comments": true,
        "has_tagged_users": true,
        "fb_user_tags": {
          "in": []
        },
        "has_reshares": null,
        "preview": null,
        "product_collection_tag": null,
        "product_suggestions": null,
        "product_tags": null,
        "photo_of_you": false,
        "is_organic_product_tagging_eligible": true,
        "media_notice": null,
        "media_overlay_info": null,
        "is_fb_only": null,
        "is_artist_pick": false,
        "can_see_insights_as_brand": false,
        "comment_count": 1038,
        "comment_inform_treatment": {
          "action_type": null,
          "should_have_inform_treatment": false,
          "text": "",
          "url": null
        },
        "can_view_more_preview_comments": false,
        "hide_view_all_comment_entrypoint": true,
        "is_third_party_downloads_eligible": false,
        "ig_media_sharing_disabled": false,
        "has_viewer_saved": null,
        "number_of_qualities": 8,
        "is_dash_eligible": 1,
        "upcoming_event": null,
        "usertags": null,
        "video_codec": "av01.0.05M.08.0.111.01.01.01.0",
        "video_versions": [
          {
            "url": "https://scontent-dfw6-2.cdninstagram.com/...",
            "type": 101,
            "width": 720,
            "height": 1280
          }
        ],
        "1fvideo_duration": 109.0559997559,
        "1fvideo_subtitles_confidence": null,
        "video_subtitles_enabled": false,
        "video_subtitles_generated": null,
        "video_subtitles_status": null,
        "video_subtitles_uri": null,
        "visibility": null,
        "view_count": null,
        "visual_comment_reply_sticker_info": null,
        "visual_replies_info": null,
        "xpost_deny_reason": null,
        "xpost_deny_reason_enum": null,
        "threads_xpost_deny_reason": null,
        "has_audio": true,
        "has_delayed_metadata": false,
        "has_hidden_comments": null,
        "reshare_count": 35812,
        "is_reshare_of_text_post_app_media_in_ig": false,
        "is_post_live": null,
        "deleted_reason": 0,
        "has_shared_to_fb": 0,
        "dominant_color": null,
        "music_metadata": null,
        "fb_comment_count": null,
        "fb_like_count": null,
        "fb_play_count": null,
        "ig_play_count": 4438023,
        "autodub_status": null,
        "snippets_attribution_info": null,
        "mashup_info": null,
        "enable_media_notes_production": true,
        "media_repost_count": 3514,
        "media_reposter_bottomsheet_enabled": false,
        "media_ui_attributions_data_v2": [],
        "media_notes": {
          "items": []
        },
        "voice_translations_consumption_data": null,
        "clips_attribution_info": null,
        "mv_link": null,
        "mv_link_info": null,
        "shimmed_mv_link": null,
        "pk": "3920738671208852726",
        "owner": {
          "__typename": "XDTUserDict",
          "strong_id__": "787132",
          "id": "787132",
          "account_type": 2,
          "all_media_count": null,
          "allowed_commenter_type": null,
          "can_boost_post": null,
          "can_see_organic_insights": null,
          "fan_club_info": {
            "autosave_to_exclusive_highlight": null,
            "connected_member_count": null,
            "fan_club_id": null,
            "fan_club_name": null,
            "fan_consideration_page_revamp_eligiblity": null,
            "has_enough_subscribers_for_ssc": null,
            "is_fan_club_referral_eligible": null,
            "is_fan_club_gifting_eligible": null,
            "subscriber_count": null
          },
          "fbid_v2": "17841400573960012",
          "feed_post_reshare_disabled": false,
          "full_name": "National Geographic",
          "has_anonymous_profile_picture": false,
          "has_onboarded_to_text_post_app": null,
          "interop_messaging_user_fbid": "113671860027320",
          "is_active_on_text_post_app": true,
          "is_favorite": false,
          "is_private": false,
          "is_unpublished": false,
          "is_verified": true,
          "liked_clips_count": null,
          "profile_pic_id": "3887353266858160741_787132",
          "profile_pic_url": "https://scontent-dfw6-2.cdninstagram.com/...",
          "reel_auto_archive": null,
          "show_account_transparency_details": true,
          "show_insights_terms": null,
          "third_party_downloads_enabled": 2,
          "transparency_product_enabled": false,
          "username": "natgeo"
        }
      }
    ]
  },
  "next_page_id": "QVFCbGVKc0Nkc2NkVE5rUHZhbXZVWHluMnUxTGdmTkRaWS1Jb3N0bDZTbDdxbGRma0FIVkxtQWdYUDhJNTZMZ0EzXzE3LXhnR1VMTV9oU2MzQWNoekdTZw=="
}
```

</details>

## <span class="http-method">GET</span> `/g2/user/posts` { #get-g2userposts .endpoint data-toc-label="/g2/user/posts" }

Posts of a user by username from Instagram's web API.

Web posts use a username and a raw envelope distinct from [`/g2/user/medias`](#get-g2usermedias).

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `username` | string | Yes | Username without the `@` |
| `page_id` | string | No | The cursor is short-lived: request the next page right away, otherwise duplicates are possible. |

**Pagination:** the cursor of the next page is `next_page_id` of the response. Pass it as `page_id`. An empty value means it was the last page.

**Returns** an object with Instagram's JSON in `response` and the cursor for the next page in `next_page_id` ([`PageResponse`](../objects.md#pageresponse)).

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/g2/user/posts?username=natgeo"
    # Next page: add page_id=... from the previous response
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/g2/user/posts",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"username": "natgeo"},
        timeout=30,
    )
    # Next page: add "page_id": "..." to params
    response.raise_for_status()
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/g2/user/posts?username=natgeo",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    // Next page: add page_id=... to the query
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/User%20Profile/user_posts_g2_user_posts_get){ .explorer-link target=_blank rel=noopener }

<details data-search-exclude>
<summary>Example response (abridged: long lists and strings are cut)</summary>

```json
{
  "response": {
    "data": {
      "xdt_api__v1__feed__user_timeline_graphql_connection": {
        "edges": [
          {
            "node": {
              "code": "Dfa5-jix5gw",
              "pk": "4024784204432119856",
              "id": "4024784204432119856_787132",
              "boosted_status": null,
              "boost_unavailable_identifier": null,
              "boost_unavailable_reason": null,
              "caption": {
                "has_translation": null,
                "created_at": 1794063603,
                "pk": "18121891846987462",
                "text": "From harsh conditions to rival predators, these wolves face danger at every turn. But one of their greatest struggles ma…"
              },
              "caption_is_edited": false,
              "feed_demotion_control": null,
              "feed_recs_demotion_control": null,
              "taken_at": 1794063602,
              "inventory_source": null,
              "video_versions": [
                {
                  "width": 720,
                  "height": 1280,
                  "url": "https://scontent-dfw6-2.cdninstagram.com/...",
                  "type": 101
                }
              ],
              "is_dash_eligible": 1,
              "number_of_qualities": 8,
              "image_versions2": {
                "candidates": [
                  {
                    "url": "https://scontent-dfw5-2.cdninstagram.com/...",
                    "height": 1920,
                    "width": 1080
                  }
                ]
              },
              "sharing_friction_info": {
                "bloks_app_url": null,
                "should_have_sharing_friction": false
              },
              "is_paid_partnership": false,
              "sponsor_tags": null,
              "original_height": 1920,
              "original_width": 1080,
              "organic_tracking_token": "eyJ2ZXJzaW9uIjo2LCJwYXlsb2FkIjp7ImlzX2FuYWx5dGljc190cmFja2VkIjp0cnVlLCJ1dWlkIjoiQUhldFF1TUh6SHVpZ3FrMWlDMVdKNlI0MDI0Nzg0…",
              "link": null,
              "story_cta": null,
              "user": {
                "pk": "787132",
                "profile_pic_url": "https://scontent-dfw6-2.cdninstagram.com/...",
                "username": "natgeo",
                "is_private": false,
                "is_embeds_disabled": false,
                "is_unpublished": false,
                "is_verified": true,
                "latest_besties_reel_media": null,
                "latest_reel_media": 1794520808,
                "live_broadcast_visibility": null,
                "live_broadcast_id": null,
                "show_account_transparency_details": true,
                "transparency_product": null,
                "transparency_product_enabled": false,
                "transparency_label": null,
                "ai_agent_owner_username": null,
                "id": "787132",
                "aigm_account_label_info": {
                  "attribution_label_text": null,
                  "is_auto_detected": false,
                  "is_enabled": false,
                  "is_manually_enabled": false
                },
                "is_ai_user": null,
                "hd_profile_pic_url_info": {
                  "url": "https://scontent-dfw6-2.cdninstagram.com/..."
                },
                "__typename": "XDTUserDict",
                "full_name": "National Geographic"
              },
              "group": null,
              "coauthor_producers": [
                {
                  "pk": "7522677467",
                  "profile_pic_url": "https://scontent-dfw6-2.cdninstagram.com/...",
                  "is_unpublished": false,
                  "username": "disneyplus",
                  "is_verified": true,
                  "id": "7522677467",
                  "aigm_account_label_info": {
                    "attribution_label_text": null,
                    "is_auto_detected": false,
                    "is_enabled": false,
                    "is_manually_enabled": false
                  },
                  "__typename": "XDTUserDict",
                  "full_name": "Disney+",
                  "supervision_info": null
                }
              ],
              "invited_coauthor_producers": [],
              "follow_hashtag_info": null,
              "title": null,
              "comment_count": 497,
              "comments_disabled": null,
              "commenting_disabled_for_viewer": null,
              "like_and_view_counts_disabled": false,
              "has_liked": false,
              "top_likers": [],
              "facepile_top_likers": [],
              "like_count": 128376,
              "preview": null,
              "can_see_insights_as_brand": false,
              "social_context": [],
              "view_count": null,
              "can_reshare": null,
              "can_viewer_reshare": true,
              "ig_media_sharing_disabled": false,
              "photo_of_you": false,
              "product_type": "clips",
              "media_type": 2,
              "usertags": {
                "in": [
                  {
                    "user": {
                      "pk": "18091046",
                      "full_name": "National Geographic TV",
                      "username": "natgeotv",
                      "profile_pic_url": "https://scontent-dfw6-2.cdninstagram.com/...",
                      "is_verified": true,
                      "id": "18091046",
                      "aigm_account_label_info": {
                        "attribution_label_text": null,
                        "is_auto_detected": false,
                        "is_enabled": false,
                        "is_manually_enabled": false
                      }
                    },
                    "position": [
                      0,
                      0
                    ]
                  }
                ]
              },
              "media_overlay_info": null,
              "carousel_parent_id": null,
              "carousel_media_count": null,
              "carousel_media": null,
              "location": null,
              "has_audio": true,
              "is_shared_from_basel": null,
              "clips_attribution_info": null,
              "media_attributions_data": [],
              "wearable_attribution_info": null,
              "ai_label_info": null,
              "accessibility_caption": null,
              "audience": null,
              "display_uri": null,
              "media_cropping_info": {
                "square_crop": null,
                "four_by_three_crop": {
                  "crop_bottom": 0.80090497737557,
                  "crop_left": 0,
                  "crop_right": 1,
                  "crop_top": 0.052036199095022
                }
              },
              "profile_grid_thumbnail_fitting_style": "UNSET",
              "thumbnails": null,
              "timeline_pinned_user_ids": [
                "1029649300",
                "787132"
              ],
              "upcoming_event": null,
              "media_notes": {
                "items": []
              },
              "ai_interactive_embodiment_attachment_style_info": null,
              "longform_clip_metadata": null,
              "longform_title": null,
              "associated_clip_medias": null,
              "is_fb_only": null,
              "is_internal_only": null,
              "logging_info_token": null,
              "explore": null,
              "main_feed_carousel_starting_media_id": null,
              "is_seen": null,
              "floating_context_items": [],
              "tappable_elements": [],
              "all_previous_submitters": null,
              "is_in_profile_grid": false,
              "profile_grid_control_enabled": false,
              "headline": null,
              "hidden_likes_string_variant": -1,
              "fb_like_count": null,
              "crosspost_metadata": {
                "is_feedback_aggregated": null,
                "is_feed_feedback_aggregated": null
              },
              "enable_media_notes_production": true,
              "media_repost_count": 2575,
              "saved_collection_ids": null,
              "has_viewer_saved": null,
              "owner_id": {
                "pk": "787132",
                "id": "787132"
              },
              "fb_comment_count": null,
              "creative_config": null,
              "link_text": null,
              "__typename": "XDTMediaDict"
            },
            "cursor": null
          }
        ],
        "page_info": {
          "end_cursor": "AQHTyITYnQye3l3XuiCp_k5r5B0mzeVhLg_DR5T5fd7uS3m0zBEfZ-twq1oqnIpGHerhO0ChXFotgiu9dTA0xe3z5Q",
          "has_next_page": true,
          "has_previous_page": false,
          "start_cursor": null
        }
      }
    },
    "extensions": {
      "all_video_dash_prefetch_representations": [
        {
          "initial_representation_ids": [],
          "representations": [
            {
              "representation_id": "1137359185700314v",
              "mime_type": "video/mp4",
              "codecs": "vp09.00.31.08.00.01.01.01.00",
              "base_url": "https://scontent-dfw6-2.cdninstagram.com/...",
              "bandwidth": 190731,
              "height": 1280,
              "width": 720,
              "playback_resolution_mos": "0:100,360:49.2,480:42.8,720:37.8,1080:36.1",
              "playback_resolution_csvqm": "0:100,360:87.1,480:82.1,720:72.6,1080:61.7",
              "segments": [
                {
                  "start": 0,
                  "end": 817
                }
              ]
            }
          ],
          "video_id": "4024784204432119856"
        }
      ],
      "server_metadata": {
        "request_start_time_ms": 1794577628814,
        "time_at_flush_ms": 1794577629195
      },
      "is_final": true
    }
  },
  "next_page_id": "AQHTyITYnQye3l3XuiCp_k5r5B0mzeVhLg_DR5T5fd7uS3m0zBEfZ-twq1oqnIpGHerhO0ChXFotgiu9dTA0xe3z5Q"
}
```

</details>

## <span class="http-method">GET</span> `/g2/user/reposts` { #get-g2userreposts .endpoint data-toc-label="/g2/user/reposts" }

Posts a user has reposted, from Instagram's web API.

Web alternative to [`/gql/user/reposts`](#get-gqluserreposts) with its own raw envelope and cursor.

Pass next_page_id as page_id. Serving-viewer data is omitted.
Media items are reduced web profile cards (about 30-40 fields instead of
~180 in the mobile route); video_versions and other video data may be
missing. Not a drop-in replacement: JSON layout and cursor differ.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `user_id` | string | Yes | User ID (`pk`), for example `787132` |
| `page_id` | string | No | The cursor is short-lived: request the next page right away, otherwise duplicates are possible. |

**Pagination:** the cursor of the next page is `next_page_id` of the response. Pass it as `page_id`. An empty value means it was the last page.

**Returns** an object with Instagram's JSON in `response` and the cursor for the next page in `next_page_id` ([`PageResponse`](../objects.md#pageresponse)).

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/g2/user/reposts?user_id=787132"
    # Next page: add page_id=... from the previous response
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/g2/user/reposts",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"user_id": "787132"},
        timeout=30,
    )
    # Next page: add "page_id": "..." to params
    response.raise_for_status()
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/g2/user/reposts?user_id=787132",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    // Next page: add page_id=... to the query
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/User%20Profile/user_reposts_g2_user_reposts_get){ .explorer-link target=_blank rel=noopener }

<details data-search-exclude>
<summary>Example response (abridged: long lists and strings are cut)</summary>

```json
{
  "response": {
    "data": {
      "fetch__XDTUserDict": {
        "user_reposts_timeline": {
          "repost_grid_items": [
            {
              "media": {
                "pk": "4009112900086468565",
                "accessibility_caption": null,
                "caption": {
                  "pk": "18095354498675462",
                  "text": "Pigeons weren't always considered pests. For thousands of years, humans prized them as pets, trusted them to deliver imp…"
                },
                "audience": null,
                "carousel_media_count": null,
                "display_uri": null,
                "media_type": 1,
                "carousel_media": null,
                "image_versions2": {
                  "candidates": [
                    {
                      "height": 1350,
                      "url": "https://scontent-bos5-1.cdninstagram.com/...",
                      "width": 1080
                    }
                  ]
                },
                "code": "DejOvECFw_V",
                "media_cropping_info": null,
                "profile_grid_thumbnail_fitting_style": "UNSET",
                "media_overlay_info": null,
                "preview": null,
                "product_type": "feed",
                "thumbnails": null,
                "timeline_pinned_user_ids": [],
                "upcoming_event": null,
                "user": {
                  "pk": "379895100",
                  "username": "natgeohistory",
                  "id": "379895100",
                  "aigm_account_label_info": {
                    "attribution_label_text": null,
                    "is_auto_detected": false,
                    "is_enabled": false,
                    "is_manually_enabled": false
                  }
                },
                "media_notes": {
                  "items": []
                },
                "like_count": 27092,
                "like_and_view_counts_disabled": false,
                "comment_count": 318,
                "comments_disabled": null,
                "view_count": null,
                "id": "4009112900086468565_379895100",
                "original_height": 1350,
                "original_width": 1080,
                "ai_interactive_embodiment_attachment_style_info": null,
                "ai_label_info": null,
                "coauthor_producers": [],
                "longform_clip_metadata": null,
                "longform_title": null,
                "associated_clip_medias": null,
                "is_fb_only": null,
                "is_internal_only": null,
                "boosted_status": null,
                "boost_unavailable_identifier": null,
                "boost_unavailable_reason": null
              }
            }
          ],
          "repost_more_available": true,
          "repost_next_max_id": "AQHT0fTDPnMRAD_7fz_nQKFzKA3WGCS9J2dkJ6YZw4Aa_pijL7-W0M7Joi3x_P04S2S4VRWScxpbrZqzvoxi-eQA1g"
        },
        "id": "787132"
      }
    },
    "extensions": {
      "server_metadata": {
        "request_start_time_ms": 1792408761842,
        "time_at_flush_ms": 1792408762251
      },
      "is_final": true
    }
  },
  "next_page_id": "AQHT0fTDPnMRAD_7fz_nQKFzKA3WGCS9J2dkJ6YZw4Aa_pijL7-W0M7Joi3x_P04S2S4VRWScxpbrZqzvoxi-eQA1g"
}
```

</details>

## <span class="http-method">GET</span> `/g2/user/tagged` { #get-g2usertagged .endpoint data-toc-label="/g2/user/tagged" }

Posts a user is tagged in, from Instagram's web API.

Web alternative to [`/v2/user/tag/medias`](../v2/user.md#get-v2usertagmedias) with its own raw envelope.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `user_id` | string | Yes | User ID (`pk`), for example `787132` |
| `page_id` | string | No | The cursor is short-lived: request the next page right away, otherwise duplicates are possible. |

**Pagination:** the cursor of the next page is `next_page_id` of the response. Pass it as `page_id`. An empty value means it was the last page.

**Returns** an object with Instagram's JSON in `response` and the cursor for the next page in `next_page_id` ([`PageResponse`](../objects.md#pageresponse)).

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/g2/user/tagged?user_id=787132"
    # Next page: add page_id=... from the previous response
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/g2/user/tagged",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"user_id": "787132"},
        timeout=30,
    )
    # Next page: add "page_id": "..." to params
    response.raise_for_status()
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/g2/user/tagged?user_id=787132",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    // Next page: add page_id=... to the query
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/User%20Profile/user_tagged_g2_user_tagged_get){ .explorer-link target=_blank rel=noopener }

<details data-search-exclude>
<summary>Example response (abridged: long lists and strings are cut)</summary>

```json
{
  "response": {
    "data": {
      "xdt_api__v1__usertags__user_id__feed_connection": {
        "edges": [
          {
            "node": {
              "pk": "1929261108986102451",
              "accessibility_caption": null,
              "caption": {
                "pk": "18006729967037433",
                "text": "Vardzia is a cave monastery site located in southern Georgia. It is excavated from the slopes of the Erusheti Mountain o…"
              },
              "audience": null,
              "carousel_media_count": null,
              "display_uri": null,
              "media_type": 1,
              "carousel_media": null,
              "image_versions2": {
                "candidates": [
                  {
                    "height": 1334,
                    "url": "https://scontent-ord5-2.cdninstagram.com/...",
                    "width": 1080
                  }
                ]
              },
              "code": "BrGHMHIF8Kz",
              "media_cropping_info": null,
              "profile_grid_thumbnail_fitting_style": "UNSET",
              "media_overlay_info": null,
              "preview": null,
              "product_type": "feed",
              "thumbnails": null,
              "timeline_pinned_user_ids": [],
              "upcoming_event": null,
              "user": {
                "pk": "429173",
                "username": "hynecheck",
                "id": "429173",
                "aigm_account_label_info": {
                  "attribution_label_text": null,
                  "is_auto_detected": false,
                  "is_enabled": false,
                  "is_manually_enabled": false
                }
              },
              "media_notes": {
                "items": []
              },
              "like_count": 14038,
              "like_and_view_counts_disabled": false,
              "boosted_status": null,
              "boost_unavailable_identifier": null,
              "boost_unavailable_reason": null,
              "comment_count": 580,
              "comments_disabled": null,
              "view_count": null,
              "id": "1929261108986102451_429173",
              "original_height": 1334,
              "original_width": 1080,
              "ai_interactive_embodiment_attachment_style_info": null,
              "ai_label_info": null,
              "coauthor_producers": [],
              "longform_clip_metadata": null,
              "longform_title": null,
              "associated_clip_medias": null,
              "is_fb_only": null,
              "is_internal_only": null,
              "__typename": "XDTMediaDict"
            },
            "cursor": null
          }
        ],
        "page_info": {
          "end_cursor": "1928051354388873282",
          "has_next_page": true,
          "has_previous_page": false,
          "start_cursor": null
        }
      }
    },
    "extensions": {
      "dtsg_token": "NAfzK5NH_znkfKyBkz9Emz0zWQlwQAIb9UMktr61udQHCkTJ19URDUg:17864970403026470:1794356780",
      "server_metadata": {
        "request_start_time_ms": 1794577630863,
        "time_at_flush_ms": 1794577631515
      },
      "is_final": true
    }
  },
  "next_page_id": "1928051354388873282"
}
```

</details>

## <span class="http-method">GET</span> `/gql/user/highlights` { #get-gqluserhighlights .endpoint data-toc-label="/gql/user/highlights" }

Story highlights of a user from Instagram's web API.

Web alternative to [`/v2/user/highlights`](../v2/user.md#get-v2userhighlights) with its own raw envelope and cursor.

Highlights: `response.data.highlights.edges[].node`. Pass `next_page_id` as
`page_id`. Tray nodes have no `created_at`, `media_count`,
`is_pinned_highlight`. Serving-viewer data is omitted.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `user_id` | string | Yes | User ID (`pk`), for example `787132` |
| `page_id` | string | No | Use next_page_id from the previous response. The cursor is short-lived: request the next page right away, otherwise duplicates are possible. |
| `count` | integer | No | Requested page size; Instagram may return a different size |

**Pagination:** the cursor of the next page is `next_page_id` of the response. Pass it as `page_id`. An empty value means it was the last page.

**Returns** an object with Instagram's JSON in `response` and the cursor for the next page in `next_page_id` ([`PageResponse`](../objects.md#pageresponse)).

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/gql/user/highlights?user_id=25025320"
    # Next page: add page_id=... from the previous response
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/gql/user/highlights",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"user_id": "25025320"},
        timeout=30,
    )
    # Next page: add "page_id": "..." to params
    response.raise_for_status()
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/gql/user/highlights?user_id=25025320",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    // Next page: add page_id=... to the query
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/User%20Profile/user_highlights_gql_user_highlights_get){ .explorer-link target=_blank rel=noopener }

<details data-search-exclude>
<summary>Example response</summary>

```json
{
  "response": {
    "data": {
      "highlights": {
        "edges": [
          {
            "node": {
              "id": "highlight:18223279177302854",
              "title": "close friends",
              "cover_media": {
                "cropped_image_version": {
                  "url": "https://instagram.fsjc1-4.fna.fbcdn.net/v/t51.71878-15/756700225_1653985762331725_8429300849500507026_n.jpg?stp=dst-jpg_s150x150_tt6&_nc_cat=1&ccb=7-5&_nc_sid=acbce5&_nc_ohc=y9B4jqUTvEkQ7kNvwEBgJVM&_nc_oc=AdqcOLq9Iw84APRwKveAynayd9Nq54U0_hsucD6qJ_xGo_mdiaN6pxQW6Py-D8BmJsQ&_nc_zt=23&_nc_ht=instagram.fsjc1-4.fna&_nc_gid=RBI4i1r0F6haVghgtmDZbQ&_nc_ss=706a8&oh=00_AQO17PGe5T3ZpuJHB70q-rHnh8nPF1R6x3WGNdEHkK1rWw&oe=6ADBB4BE"
                }
              },
              "user": {
                "username": "instagram",
                "id": "25025320"
              },
              "__typename": "XDTReelDict"
            },
            "cursor": ""
          },
          {
            "node": {
              "id": "highlight:18612622252018257",
              "title": "🎤🎶🎸",
              "cover_media": {
                "cropped_image_version": {
                  "url": "https://instagram.fsjc1-4.fna.fbcdn.net/v/t51.71878-15/755867844_1751720619182762_5430881549273743299_n.jpg?stp=dst-jpg_s150x150_tt6&_nc_cat=1&ccb=7-5&_nc_sid=acbce5&_nc_ohc=gyjlB1gMi7oQ7kNvwFHWE3W&_nc_oc=Adpf-KvTuWUpFEPEJFDgQ-_QwMeRNurzBfLYPgPHFt92H7PnTf8-GUMhYLmF0ysVhJo&_nc_zt=23&_nc_ht=instagram.fsjc1-4.fna&_nc_gid=RBI4i1r0F6haVghgtmDZbQ&_nc_ss=706a8&oh=00_AQNflGtXY1qBJsDTGEQaTZlosTs-7aHNXag3wPSC4vxmAA&oe=6ADBB8EF"
                }
              },
              "user": {
                "username": "instagram",
                "id": "25025320"
              },
              "__typename": "XDTReelDict"
            },
            "cursor": ""
          },
          {
            "node": {
              "id": "highlight:18029499352961095",
              "title": "what’s new",
              "cover_media": {
                "cropped_image_version": {
                  "url": "https://instagram.fsjc1-4.fna.fbcdn.net/v/t51.71878-15/755331856_1609699020573638_4426177467586352650_n.jpg?stp=dst-jpg_s150x150_tt6&_nc_cat=1&ccb=7-5&_nc_sid=acbce5&_nc_ohc=vCxJClyO6J8Q7kNvwHAi8bZ&_nc_oc=Adpgx2HSWgTeik6tPsTtuS-7XRAR8PP6-Zx0kG7uul6uAkcATqKPtKlNWKbwi-V0H5g&_nc_zt=23&_nc_ht=instagram.fsjc1-4.fna&_nc_gid=RBI4i1r0F6haVghgtmDZbQ&_nc_ss=706a8&oh=00_AQNp4XEW2Sy4pnc53omjODGObw_fPlQV0jFSjTxaFdeDNg&oe=6ADBE573"
                }
              },
              "user": {
                "username": "instagram",
                "id": "25025320"
              },
              "__typename": "XDTReelDict"
            },
            "cursor": ""
          }
        ],
        "page_info": {
          "end_cursor": null,
          "has_next_page": false,
          "has_previous_page": false,
          "start_cursor": null
        }
      }
    },
    "extensions": {
      "server_metadata": {
        "request_start_time_ms": 1792408768983,
        "time_at_flush_ms": 1792408769285
      },
      "is_final": true
    }
  },
  "next_page_id": null
}
```

</details>

## <span class="http-method">GET</span> `/gql/user/stories` { #get-gqluserstories .endpoint data-toc-label="/gql/user/stories" }

Active stories of a user from Instagram's web API.

Web alternative to [`/v2/user/stories`](../v2/user.md#get-v2userstories) with its own raw envelope.

Items: `data.xdt_api__v1__feed__reels_media.reels_media[].items`.
Web items carry fewer fields than mobile (about 60 instead of 100), and
`video_versions` have only `type` and `url`, no sizes. Serving-viewer data
is omitted.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `user_id` | string | Yes | User ID (`pk`), for example `787132` |

**Returns** a JSON object as Instagram returns it. It has no fixed schema, see the example.

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/gql/user/stories?user_id=787132"
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/gql/user/stories",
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
      "https://api.hikerapi.com/gql/user/stories?user_id=787132",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/User%20Profile/user_stories_gql_user_stories_get){ .explorer-link target=_blank rel=noopener }

<details data-search-exclude>
<summary>Example response (abridged: long lists and strings are cut)</summary>

```json
{
  "data": {
    "xdt_api__v1__feed__reels_media": {
      "reels_media": [
        {
          "id": "787132",
          "reel_type": "user_reel",
          "items": [
            {
              "id": "4010799462782954001_787132",
              "original_height": 1334,
              "original_width": 750,
              "image_versions2": {
                "candidates": [
                  {
                    "url": "https://scontent-sjc3-1.cdninstagram.com/...",
                    "height": 1334,
                    "width": 750
                  }
                ]
              },
              "media_type": 1,
              "pk": "4010799462782954001",
              "has_audio": null,
              "story_music_stickers": null,
              "ai_label_info": null,
              "carousel_media": null,
              "code": "DepONx8gWoR",
              "taken_at": 1792344578,
              "is_dash_eligible": null,
              "number_of_qualities": null,
              "video_versions": null,
              "visual_comment_reply_sticker_info": null,
              "story_bloks_stickers": null,
              "story_hashtags": null,
              "story_locations": null,
              "text_post_share_to_ig_story_stickers": null,
              "story_countdowns": null,
              "story_questions": null,
              "story_sliders": null,
              "link": null,
              "video_duration": null,
              "custom_list_info": null,
              "is_story_edited": false,
              "product_type": "story",
              "reshared_story_media_author": null,
              "story_app_attribution": null,
              "audience": null,
              "has_liked": null,
              "viewer_count": null,
              "viewers": [],
              "can_reshare": true,
              "__typename": "XDTMediaDict",
              "user": {
                "pk": "787132",
                "id": "787132",
                "is_ai_user": null,
                "aigm_account_label_info": {
                  "is_enabled": false
                },
                "instagram_pk": "787132",
                "interop_messaging_user_fbid": "113671860027320"
              },
              "inventory_source": null,
              "carousel_media_count": null,
              "media_overlay_info": null,
              "caption": null,
              "accessibility_caption": null,
              "organic_tracking_token": "eyJ2ZXJzaW9uIjo1LCJwYXlsb2FkIjp7ImlzX2FuYWx5dGljc190cmFja2VkIjp0cnVlLCJ1dWlkIjoiMTVlMThmNmYtODUzOC00YWZiLWE1ZDUtNmJlNDRh…",
              "story_link_stickers": [
                {
                  "x": 0.49960883270048,
                  "y": 0.2632238437593,
                  "width": 0.34321766540095,
                  "height": 0.05418381945264,
                  "rotation": 0,
                  "story_link": {
                    "url": "https://l.instagram.com/?u=https%3A%2F%2Fwww.nationalgeographic.com%2Fhealth%2Farticle%2Fintrinsic-cardiac-nervous-syste…"
                  },
                  "id": "18130431910695800"
                }
              ],
              "story_bloks_tappables": null,
              "story_feed_media": null,
              "story_cta": null,
              "reel_media_background": null,
              "preview": null,
              "expiring_at": 1792430978,
              "is_paid_partnership": false,
              "sponsor_tags": null,
              "wearable_attribution_info": null,
              "has_translation": false,
              "boosted_status": null,
              "can_see_insights_as_brand": false,
              "boost_unavailable_identifier": null,
              "boost_unavailable_reason": null,
              "can_viewer_reshare": null,
              "ig_media_sharing_disabled": false,
              "sharing_friction_info": {
                "should_have_sharing_friction": false,
                "bloks_app_url": null
              },
              "can_reply": false
            }
          ],
          "user": {
            "pk": "787132",
            "id": "787132",
            "username": "natgeo",
            "__typename": "XDTUserDict",
            "interop_messaging_user_fbid": "113671860027320",
            "user_id": "787132",
            "profile_pic_url": "https://scontent-sjc3-1.cdninstagram.com/...",
            "is_private": false,
            "is_verified": true,
            "aigm_account_label_info": {
              "attribution_label_text": null,
              "is_auto_detected": false,
              "is_enabled": false,
              "is_manually_enabled": false
            },
            "transparency_label": null,
            "transparency_product": null,
            "transparency_product_enabled": false
          },
          "seen": 0,
          "cover_media": null,
          "title": null,
          "can_reshare": true,
          "latest_reel_media": 1792404459,
          "muted": null
        }
      ],
      "unviewable_authors_infos": []
    }
  },
  "extensions": {
    "server_metadata": {
      "request_start_time_ms": 1792408765013,
      "time_at_flush_ms": 1792408765342
    },
    "is_final": true
  }
}
```

</details>

## <span class="http-method">GET</span> `/gql/user/stories/typed` { #get-gqluserstoriestyped .endpoint data-toc-label="/gql/user/stories/typed" }

Active stories of a user as typed objects.

Return one typed user with stories from the standalone reels query.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `user_id` | string | Yes | User ID (`pk`), for example `787132` |

**Returns** an array of [`UserShort`](../objects.md#usershort) objects.

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/gql/user/stories/typed?user_id=787132"
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/gql/user/stories/typed",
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
      "https://api.hikerapi.com/gql/user/stories/typed?user_id=787132",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/User%20Profile/user_stories_typed_gql_user_stories_typed_get){ .explorer-link target=_blank rel=noopener }

<details data-search-exclude>
<summary>Example response</summary>

```json
[
  {
    "pk": "787132",
    "id": "787132",
    "username": null,
    "full_name": "",
    "profile_pic_url": null,
    "profile_pic_url_hd": null,
    "is_private": null,
    "stories": [
      {
        "pk": "4029055057109491368",
        "id": "4029055057109491368_787132",
        "code": "DfqFDpDgJ6o",
        "taken_at": "2026-11-12T22:00:08Z",
        "media_type": 2,
        "product_type": "story",
        "thumbnail_url": "https://scontent-fra5-1.cdninstagram.com/...",
        "user": {
          "pk": "787132",
          "id": "787132",
          "username": null,
          "full_name": "",
          "profile_pic_url": null,
          "profile_pic_url_hd": null,
          "is_private": null,
          "stories": [],
          "is_verified": null,
          "account_badges": null
        },
        "video_url": "https://scontent-fra3-1.cdninstagram.com/...",
        "video_duration": 18.0,
        "sponsor_tags": [
          {
            "pk": "1165531538",
            "id": "1165531538",
            "username": "rolex",
            "full_name": "",
            "profile_pic_url": null,
            "profile_pic_url_hd": null,
            "is_private": null,
            "stories": [],
            "is_verified": null,
            "account_badges": null
          }
        ],
        "mentions": [],
        "links": [],
        "hashtags": [],
        "locations": [],
        "stickers": [
          {
            "id": "18111485849285361",
            "type": "gif",
            "x": 0.5,
            "y": 0.82065217391304,
            "z": 1000005,
            "width": 0.39194194639938,
            "height": 0.061906866275745,
            "rotation": 0.0,
            "story_link": {
              "url": "https://l.instagram.com/?u=https%3A%2F%2Fwww.nationalgeographic.com%2Four-one-ocean%2Fimmersive%3Fcmpid%3Dorg%253Dngp%253A%253Amc%253Dsocial%253A%253Asrc%253Dinstagram%253A%253Acmp%253Dsp_rolex-oceans-2025---2026-%2528sponsored%2529%253A%253Aadd%253Digs20261112environment-ouroneoceanfree%26fbclid%3DPAZXh0bgNhZW0CMTEAcGRvZgJzcnRjBmFwcF9pZA85MzY2MTk3NDMzOTI0NTkAAaeEQqGtRMpgPKP5fRBhri2sYDWc0wjxr_cpwYMIukMIk59JeH5GSpZwhVwkOQ_aem_wsEwB8qz7LY7SG7YjsB-zw&e=AUAzvJ_zZGfpas9o_sYbBb2FX64paKezbWVOwlJqUmelOaesh73QcM-5q4qtIyEbk3utukL6kvkgb8L3wv3Lqt7Icn8CnnlVqpVTEG5VKznOXvd5EJ-b_pvXNhmbzNGQGXhgF0PVysOwZPM6WN0V5QFQ",
              "link_title": null,
              "link_type": null,
              "display_url": null
            },
            "extra": {}
          }
        ],
        "medias": []
      }
    ],
    "is_verified": null,
    "account_badges": null
  }
]
```

</details>

## <span class="http-method">GET</span> `/gql/user/web_profile_info` { #get-gqluserweb_profile_info .endpoint data-toc-label="/gql/user/web_profile_info" }

Profile by user ID from Instagram's web profile request.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `user_id` | string | Yes | User ID (`pk`), for example `787132` |

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/gql/user/web_profile_info?user_id=787132"
    ```

=== "Python SDK"

    ```python
    from hikerapi import Client

    cl = Client(token="YOUR_TOKEN")
    result = cl.user_web_profile_info_gql(user_id="787132")
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/gql/user/web_profile_info",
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
      "https://api.hikerapi.com/gql/user/web_profile_info?user_id=787132",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/User%20Profile/user_web_profile_info_gql_user_web_profile_info_get){ .explorer-link target=_blank rel=noopener }

<details data-search-exclude>
<summary>Example response</summary>

```json
{
  "gating": null,
  "fbid_v2": "17841400573960012",
  "is_memorialized": false,
  "is_private": false,
  "has_story_archive": null,
  "is_coppa_enforced": false,
  "supervision_info": null,
  "is_regulated_c18": false,
  "regulated_news_in_locations": null,
  "bio_links": [
    {
      "image_url": "",
      "is_pinned": false,
      "link_type": "external",
      "lynx_url": "https://l.instagram.com/?u=http%3A%2F%2Fvisitstore.bio%2Fnatgeo%3Futm_source%3Dig%26utm_medium%3Dsocial%26utm_content%3Dlink_in_bio%26fbclid%3DPAZXh0bgNhZW0CMTEAc3J0YwZhcHBfaWQPOTM2NjE5NzQzMzkyNDU5AAGn_v952RdNO6yMUCTFbgykw-5EG-3Au3ZiHUyUrer18pY5hJgZCZaldokedhM_aem_0m1d1pihdTPuz9GU7q0FNg&e=AT6yIGHJ_8Op_8vOKM_f6oJbouft3SY9QZyloeo7tPcqX4JSNuBOyDoTiDMRh5_sAj25ZyBd-Dnxe5EjKa5cWUEkPOCL6eYftFa_hZ9omt90Z20pVbfkUWQgWIJsS2W_o5qJYcjUNQWn",
      "media_accent_color_hex": "",
      "media_type": "none",
      "title": "",
      "url": "http://visitstore.bio/natgeo",
      "creation_source": "NONE"
    }
  ],
  "linked_fb_info": null,
  "text_post_app_badge_label": "natgeo",
  "show_text_post_app_badge": true,
  "username": "natgeo",
  "pk": "787132",
  "live_broadcast_visibility": null,
  "live_broadcast_id": null,
  "profile_pic_url": "https://scontent-lga3-3.cdninstagram.com/...",
  "hd_profile_pic_url_info": {
    "url": "https://scontent-lga3-3.cdninstagram.com/..."
  },
  "is_unpublished": false,
  "latest_reel_media": 1775659002,
  "has_profile_pic": null,
  "profile_pic_genai_tool_info": null,
  "biography": "Step into wonder and find your inner explorer with National Geographic 🌎",
  "full_name": "National Geographic",
  "is_verified": true,
  "show_account_transparency_details": true,
  "account_type": 2,
  "follower_count": 274988955,
  "mutual_followers_count": 0,
  "profile_context_links_with_user_ids": [],
  "profile_context_facepile_users": [],
  "address_street": "",
  "city_name": "",
  "is_business": true,
  "zip": "",
  "biography_with_entities": {
    "entities": []
  },
  "category": "",
  "should_show_category": false,
  "is_ring_creator": false,
  "show_ring_award": false,
  "ring_creator_metadata": {
    "profile_background_color": null
  },
  "account_badges": [],
  "ai_agent_type": null,
  "external_lynx_url": null,
  "external_url": null,
  "pronouns": [],
  "transparency_label": null,
  "transparency_product": null,
  "hide_creator_marketplace_badge": false,
  "id": "787132",
  "has_chaining": true,
  "remove_message_entrypoint": false,
  "is_embeds_disabled": false,
  "is_cannes": false,
  "is_professional_account": null,
  "following_count": 193,
  "media_count": 31529,
  "total_clips_count": 1,
  "latest_besties_reel_media": null,
  "reel_media_seen_timestamp": null
}
```

</details>

## <span class="http-method">GET</span> `/gql/media/usertags` { #get-gqlmediausertags .endpoint data-toc-label="/gql/media/usertags" }

Accounts tagged in up to 10 posts.

Returns users tagged in the video. You can pass up to 10 media ids

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `media_ids` | array of string | No | Media IDs (`pk`). Repeat the parameter to pass several |

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/gql/media/usertags?media_ids=3776832898280228145"
    ```

=== "Python SDK"

    ```python
    from hikerapi import Client

    cl = Client(token="YOUR_TOKEN")
    result = cl.media_usertags_gql(media_ids="3776832898280228145")
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/gql/media/usertags",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"media_ids": "3776832898280228145"},
        timeout=30,
    )
    response.raise_for_status()
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/gql/media/usertags?media_ids=3776832898280228145",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/Post%20Details/graphql_query_getfulldatacomputingmediadictquery_chapi_gql_media_usertags_get){ .explorer-link target=_blank rel=noopener }

<details data-search-exclude>
<summary>Example response</summary>

```json
{
  "data": {
    "__typename": "Query",
    "strong_id__": null,
    "1$multifetch__XDTMediaDict(ids:$media_ids)": [
      {
        "node": {
          "__typename": "XDTMediaDict",
          "strong_id__": "3776832898280228145_787132",
          "id": "3776832898280228145_787132",
          "usertags": null
        }
      }
    ]
  },
  "extensions": {
    "server_metadata": {
      "request_start_time_ms": 1775669085934,
      "time_at_flush_ms": 1775669085965
    },
    "is_final": true
  }
}
```

</details>

## <span class="http-method">GET</span> `/gql/media/likers` { #get-gqlmedialikers .endpoint data-toc-label="/gql/media/likers" }

Accounts that liked a post, without pagination.

Get likers on a media (paging is unavailable on this endpoint).

The upstream response omits friendship_status.muting and
friendship_status.is_muting_reel.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `media_id` | string | Yes | Media ID (`pk`), for example `3776832898280228145` |

**Returns** a JSON array. Its items have no fixed schema, see the example.

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/gql/media/likers?media_id=3776832898280228145"
    ```

=== "Python SDK"

    ```python
    from hikerapi import Client

    cl = Client(token="YOUR_TOKEN")
    result = cl.media_likers_gql(media_id="3776832898280228145")
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/gql/media/likers",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"media_id": "3776832898280228145"},
        timeout=30,
    )
    response.raise_for_status()
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/gql/media/likers?media_id=3776832898280228145",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/Post%20Details/media_likers_gql_media_likers_get){ .explorer-link target=_blank rel=noopener }

<details data-search-exclude>
<summary>Example response</summary>

```json
[
  {
    "pk": "2228799241",
    "__typename": "XDTUserDict",
    "username": "miftasya._",
    "full_name": "Mifta D. Syafira",
    "profile_pic_url": "https://scontent-lhr6-1.cdninstagram.com/...",
    "is_verified": false,
    "social_context": null,
    "supervision_info": null,
    "id": "2228799241"
  },
  {
    "pk": "277099018",
    "__typename": "XDTUserDict",
    "username": "nikki_says_meow",
    "full_name": "Nikki Gosal",
    "profile_pic_url": "https://scontent-lhr8-2.cdninstagram.com/...",
    "is_verified": false,
    "social_context": null,
    "supervision_info": null,
    "id": "277099018"
  },
  {
    "pk": "3992818700",
    "__typename": "XDTUserDict",
    "username": "linethquirurgica",
    "full_name": "Lineth García González",
    "profile_pic_url": "https://scontent-lhr8-1.cdninstagram.com/...",
    "is_verified": false,
    "social_context": null,
    "supervision_info": null,
    "id": "3992818700"
  }
]
```

</details>

## <span class="http-method">GET</span> `/gql/media/clips_metadata` { #get-gqlmediaclips_metadata .endpoint data-toc-label="/gql/media/clips_metadata" }

Audio and music info of up to 10 reels.

Returns clips metadata for the given medias: original sound info (audio_asset_id, duration_in_ms, ig_artist, consumption_info), music_info and content appreciation (gifts) state. Batch endpoint — you can pass up to 10 media ids

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `media_ids` | array of string | No | Media IDs (`pk`). Repeat the parameter to pass several |

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/gql/media/clips_metadata?media_ids=3973791230319739409"
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/gql/media/clips_metadata",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"media_ids": "3973791230319739409"},
        timeout=30,
    )
    response.raise_for_status()
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/gql/media/clips_metadata?media_ids=3973791230319739409",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/Post%20Details/graphql_query_getfulldatacontentappreciationquery_chapi_gql_media_clips_metadata_get){ .explorer-link target=_blank rel=noopener }

<details data-search-exclude>
<summary>Example response</summary>

```json
{
  "data": {
    "__typename": "Query",
    "strong_id__": null,
    "1$multifetch__XDTMediaDict(ids:$media_ids)": [
      {
        "node": {
          "__typename": "XDTMediaDict",
          "strong_id__": "3973791230319739409_5879465547",
          "id": "3973791230319739409_5879465547",
          "is_fulfilled__(name:\"XDTMediaDict\")": true,
          "clips_metadata": {
            "content_appreciation_info": {
              "enabled": true,
              "entry_point_container": {
                "comment": {
                  "action_type": "gifting"
                },
                "pill": {
                  "action_type": "gifting",
                  "priority": 1
                }
              }
            },
            "music_info": {
              "music_asset_info": {
                "audio_asset_id": "550901680308919",
                "audio_cluster_id": "3359219667728116",
                "cover_artwork_thumbnail_uri": "https://scontent-iad3-1.cdninstagram.com/...",
                "cover_artwork_uri": "https://scontent-iad3-1.cdninstagram.com/...",
                "display_artist": "Kevin MacLeod, Kevin",
                "duration_in_ms": 125000,
                "id": "550901680308919",
                "title": "Monkeys Spinning Monkeys",
                "allows_saving": false,
                "is_explicit": false
              },
              "music_consumption_info": {
                "audio_asset_start_time_in_ms": 1500,
                "ig_artist": null,
                "is_bookmarked": false,
                "is_trending_in_clips": true,
                "overlap_duration_in_ms": 60000,
                "should_mute_audio": false,
                "trend_rank": null,
                "placeholder_profile_pic_url": "https://scontent-iad6-1.cdninstagram.com/...",
                "should_mute_audio_reason": ""
              }
            },
            "original_sound_info": null
          }
        }
      }
    ]
  },
  "extensions": {
    "is_final": true,
    "server_metadata": {
      "request_start_time_ms": 1788440701521,
      "time_at_flush_ms": 1788440701964
    }
  },
  "status": "ok"
}
```

</details>

## <span class="http-method">GET</span> `/gql/comment/likers/chunk` { #get-gqlcommentlikerschunk .endpoint data-toc-label="/gql/comment/likers/chunk" }

Accounts that liked a comment, one page per call.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `comment_id` | string | No | Comment ID (`pk`) |
| `media_id` | string | No | Media ID (`pk`), for example `3776832898280228145` |
| `end_cursor` | string | No | The cursor is short-lived: request the next page right away, otherwise duplicates are possible. |

**Pagination:** the cursor of the next page is the second item of the response array. Pass it as `end_cursor`. An empty value means it was the last page.

**Returns** an array of two items: the list of object objects, then the cursor for the next page (string or null).

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/gql/comment/likers/chunk?comment_id=17901801633335930&media_id=3776832898280228145"
    # Next page: add end_cursor=... from the previous response
    ```

=== "Python SDK"

    ```python
    from hikerapi import Client

    cl = Client(token="YOUR_TOKEN")
    result = cl.comment_likers_chunk_gql(comment_id="17901801633335930", media_id="3776832898280228145")
    # Next page: cl.comment_likers_chunk_gql(comment_id="17901801633335930", media_id="3776832898280228145", end_cursor="...")
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/gql/comment/likers/chunk",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"comment_id": "17901801633335930", "media_id": "3776832898280228145"},
        timeout=30,
    )
    # Next page: add "end_cursor": "..." to params
    response.raise_for_status()
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/gql/comment/likers/chunk?comment_id=17901801633335930&media_id=3776832898280228145",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    // Next page: add end_cursor=... to the query
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/Comments/comment_likers_chunk_gql_comment_likers_chunk_get){ .explorer-link target=_blank rel=noopener }

## <span class="http-method">GET</span> `/g2/media/comments` { #get-g2mediacomments .endpoint data-toc-label="/g2/media/comments" }

Comments of a post from Instagram's web API.

Web alternative to [`/gql/comments/chunk`](#get-gqlcommentschunk) with its own raw envelope.

Pass `next_page_id` as `page_id`. The raw response preserves Relay edges,
`page_info`, partial rows, and `geoblocked_comment_notices`. Serving-viewer
data is omitted. This is not a drop-in replacement for the old route's
extracted `[comments, cursor]` response.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `media_id` | string | Yes | Media ID (`pk`), for example `3776832898280228145` |
| `page_id` | string | No | The cursor is short-lived: request the next page right away, otherwise duplicates are possible. |

**Pagination:** the cursor of the next page is `next_page_id` of the response. Pass it as `page_id`. An empty value means it was the last page.

**Returns** an object with Instagram's JSON in `response` and the cursor for the next page in `next_page_id` ([`PageResponse`](../objects.md#pageresponse)).

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/g2/media/comments?media_id=3691011991037807194"
    # Next page: add page_id=... from the previous response
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/g2/media/comments",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"media_id": "3691011991037807194"},
        timeout=30,
    )
    # Next page: add "page_id": "..." to params
    response.raise_for_status()
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/g2/media/comments?media_id=3691011991037807194",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    // Next page: add page_id=... to the query
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/Comments/media_comments_g2_media_comments_get){ .explorer-link target=_blank rel=noopener }

<details data-search-exclude>
<summary>Example response</summary>

```json
{
  "response": {
    "data": {
      "xdt_api__v1__media__media_id__comments__connection": {
        "edges": [
          {
            "node": {
              "user": {
                "is_verified": false,
                "id": "61543808840",
                "pk": "61543808840",
                "is_unpublished": false,
                "profile_pic_url": "https://scontent-lga3-2.cdninstagram.com/...",
                "username": "invertedblonde",
                "fbid_v2": "17841461465212976"
              },
              "pk": "18089917000760064",
              "created_at": 1764825251,
              "is_covered": false,
              "child_comment_count": 0,
              "restricted_status": null,
              "has_translation": null,
              "has_liked_comment": false,
              "text": "You guys had 4 options 😅 why not go to Bangkok then Japan?",
              "giphy_media_info": null,
              "is_edited": false,
              "parent_comment_id": null,
              "fallback_user_info": null,
              "comment_like_count": 0,
              "__typename": "XDTCommentDict"
            },
            "cursor": ""
          },
          {
            "node": {
              "user": {
                "is_verified": false,
                "id": "350489866",
                "pk": "350489866",
                "is_unpublished": false,
                "profile_pic_url": "https://scontent-lga3-3.cdninstagram.com/...",
                "username": "leibautistaaa",
                "fbid_v2": "17841400775985476"
              },
              "pk": "18085319191822686",
              "created_at": 1762598696,
              "is_covered": false,
              "child_comment_count": 0,
              "restricted_status": null,
              "has_translation": null,
              "has_liked_comment": false,
              "text": "Wow this asian family doesn’t have land disputes 💕",
              "giphy_media_info": null,
              "is_edited": false,
              "parent_comment_id": null,
              "fallback_user_info": null,
              "comment_like_count": 0,
              "__typename": "XDTCommentDict"
            },
            "cursor": ""
          },
          {
            "node": {
              "user": {
                "is_verified": true,
                "id": "5537272874",
                "pk": "5537272874",
                "is_unpublished": false,
                "profile_pic_url": "https://scontent-lga3-2.cdninstagram.com/...",
                "username": "cj_kyutiiee",
                "fbid_v2": "17841405546222159"
              },
              "pk": "18534250249002012",
              "created_at": 1761928023,
              "is_covered": false,
              "child_comment_count": 0,
              "restricted_status": null,
              "has_translation": null,
              "has_liked_comment": false,
              "text": "Yeheyyyyy",
              "giphy_media_info": null,
              "is_edited": false,
              "parent_comment_id": null,
              "fallback_user_info": null,
              "comment_like_count": 0,
              "__typename": "XDTCommentDict"
            },
            "cursor": ""
          }
        ],
        "geoblocked_comment_notices": [],
        "page_info": {
          "end_cursor": "{\"cached_comments_cursor\":\"18046146425353020\",\"bifilter_token\":\"GgYYgQEAiPuCTQVDQAAAu9gEr0RAAF4BFIKAQEAAHBxFas3YQQCWg-6QDZg_AC7cidO-a0AASOG7jtqRPwBXA2kjkgZBAFZkzRPtOkEAk8T8D70eQABUaLPE6n1BADbL6mxX-UAAYPzsVdDZPwBryoIC7jRAAHijp6aQgz8AW8cukNtNQAAA\"}",
          "has_next_page": true,
          "start_cursor": null,
          "has_previous_page": false
        }
      }
    },
    "extensions": {
      "server_metadata": {
        "request_start_time_ms": 1794577633087,
        "time_at_flush_ms": 1794577633925
      },
      "is_final": true
    }
  },
  "next_page_id": "{\"cached_comments_cursor\":\"18046146425353020\",\"bifilter_token\":\"GgYYgQEAiPuCTQVDQAAAu9gEr0RAAF4BFIKAQEAAHBxFas3YQQCWg-6QDZg_AC7cidO-a0AASOG7jtqRPwBXA2kjkgZBAFZkzRPtOkEAk8T8D70eQABUaLPE6n1BADbL6mxX-UAAYPzsVdDZPwBryoIC7jRAAHijp6aQgz8AW8cukNtNQAAA\"}"
}
```

</details>

## <span class="http-method">GET</span> `/g2/hashtag/medias` { #get-g2hashtagmedias .endpoint data-toc-label="/g2/hashtag/medias" }

Posts with a hashtag, ranked the way the app shows them.

Hashtag media the way the Instagram app shows them: reels and posts
ranked by relevance, not sorted by date, no top/recent tabs. There is no
route for the newest posts: Instagram no longer serves hashtag media by
date. First page usually has ~8 items (sometimes 20), next pages ~20.
page_id expires in 24 hours.

By default, suspicious first pages (empty or a header/filler unit) trigger
a hashtag existence check. A fresh positive cache entry (5 minutes) skips
that lookup at no extra cost. Otherwise the lookup is billed normally:
a successful page can cost reqs=2 instead of 1. Failed-attempt and error
billing rules are unchanged; reqs=2 is not charged on every request.

force=true skips the existence check and its cost. A missing hashtag may
then return unrelated media or an empty 200 instead of 404. Empty-page
and upstream-error retries still apply. A cached positive result may be
stale for up to 5 minutes after a hashtag becomes unavailable.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `name` | string | Yes | Hashtag without the `#` |
| `page_id` | string | No | The cursor is short-lived: request the next page right away, otherwise duplicates are possible. |
| `force` | boolean | No | Skip hashtag existence check; may return unrelated media or empty 200 for a missing hashtag. Default: `false` |

**Pagination:** the cursor of the next page is `next_page_id` of the response. Pass it as `page_id`. An empty value means it was the last page.

**Returns** an object with Instagram's JSON in `response` and the cursor for the next page in `next_page_id` ([`PageResponse`](../objects.md#pageresponse)).

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/g2/hashtag/medias?name=love"
    # Next page: add page_id=... from the previous response
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/g2/hashtag/medias",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"name": "love"},
        timeout=30,
    )
    # Next page: add "page_id": "..." to params
    response.raise_for_status()
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/g2/hashtag/medias?name=love",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    // Next page: add page_id=... to the query
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/Hashtags/hashtag_medias_g2_hashtag_medias_get){ .explorer-link target=_blank rel=noopener }

<details data-search-exclude>
<summary>Example response (abridged: long lists and strings are cut)</summary>

```json
{
  "response": {
    "items": [
      {
        "__typename": "XDTMediaDict",
        "strong_id__": "4000991902298128551_5488851271",
        "__is_XDTMediaDict": true,
        "id": "4000991902298128551_5488851271",
        "audience": null,
        "attribution": null,
        "autodub_status": null,
        "audio": null,
        "basel_encoding_timeout": null,
        "carousel_last_edited_at": null,
        "lightweight_carousel": null,
        "carousel_media_count": null,
        "carousel_media_pending_post_count": null,
        "code": "DeGYO_dscCn",
        "content_views_count": null,
        "device_timestamp": 1791175422180980,
        "dynamic_ad_carousel_card_starting_index": null,
        "fbid": "17907006462563921",
        "has_views_fetching": true,
        "has_views_fetching_on_search_grid": null,
        "image_versions2": {
          "additional_candidates": {
            "first_frame": {
              "height": 1136,
              "scans_profile": "e15",
              "url": "https://scontent-fra3-1.cdninstagram.com/...",
              "width": 640
            },
            "igtv_first_frame": {
              "height": 1136,
              "scans_profile": "e15",
              "url": "https://scontent-fra3-1.cdninstagram.com/...",
              "width": 640
            }
          },
          "animated_thumbnail_spritesheet_info_candidates": null,
          "candidates": [
            {
              "height": 1333,
              "scans_profile": "e35",
              "url": "https://scontent-fra3-2.cdninstagram.com/...",
              "width": 750
            }
          ],
          "scrubber_spritesheet_info_candidates": {
            "default": {
              "file_size_kb": 526,
              "max_thumbnails_per_sprite": 105,
              "rendered_width": 96,
              "sprite_height": 1232,
              "sprite_urls": [
                "https://scontent-fra5-1.cdninstagram.com/v/t51.71878-15/837888061_1108735758410708_3508385496173788919_n.jpg?_nc_cat=108…"
              ],
              "sprite_width": 1500,
              "thumbnail_duration": 0.13491428571429,
              "thumbnail_height": 176,
              "thumbnail_width": 100,
              "thumbnails_per_row": 15,
              "total_thumbnail_num_per_sprite": 105,
              "video_length": 14.166
            }
          }
        },
        "injected": null,
        "product_type": "clips",
        "is_dash_eligible": 1,
        "is_paid_partnership": false,
        "user": {
          "__typename": "XDTUserDict",
          "strong_id__": "5488851271",
          "account_badges": [],
          "account_type": 3,
          "ai_agent_owner_username": null,
          "all_media_count": null,
          "allowed_commenter_type": null,
          "can_boost_post": null,
          "can_see_organic_insights": null,
          "eligible_for_text_app_activation_badge": false,
          "fan_club_info": {
            "autosave_to_exclusive_highlight": true,
            "connected_member_count": 0,
            "fan_club_id": "27186428557723420",
            "fan_club_name": "",
            "fan_consideration_page_revamp_eligiblity": {
              "should_show_content_preview": false,
              "should_show_social_context": false
            },
            "has_created_ssc": null,
            "has_enough_subscribers_for_ssc": null,
            "is_fan_club_gifting_eligible": false,
            "is_fan_club_referral_eligible": false,
            "largest_public_bc_id": null,
            "subscriber_count": 29
          },
          "fbid_v2": "17841405378156106",
          "feed_post_reshare_disabled": false,
          "full_name": "Erica 🌸",
          "has_anonymous_profile_picture": false,
          "interop_messaging_user_fbid": "100612158009427",
          "is_ai_user": null,
          "is_favorite": false,
          "is_ring_creator": false,
          "is_unpublished": false,
          "latest_reel_media": null,
          "liked_clips_count": null,
          "live_broadcast_id": null,
          "profile_pic_id": "3721645377620752699_5488851271",
          "profile_pic_url": "https://scontent-fra3-2.cdninstagram.com/...",
          "reel_auto_archive": null,
          "reel_media_seen_timestamp": null,
          "search_social_context": null,
          "show_account_transparency_details": true,
          "show_insights_terms": null,
          "show_ring_award": false,
          "text_post_app_take_a_break_setting": null,
          "third_party_downloads_enabled": 1,
          "transparency_label": null,
          "transparency_product": null,
          "transparency_product_enabled": false,
          "user_activation_info": {
            "activation_type": null
          },
          "username": "thehillsfamilyy",
          "views_on_grid_status": "SHOW_VIEWS_ON_GRID",
          "id": "5488851271",
          "has_onboarded_to_text_post_app": null,
          "is_active": null,
          "is_private": false,
          "is_verified": false,
          "__is_XDTUserDict": true,
          "follower_count": 59583,
          "social_context": null
        },
        "media_overlay_info": null,
        "is_reel_media": null,
        "is_seen": null,
        "media_type": 2,
        "carousel_media": null,
        "like_and_view_counts_disabled": false,
        "logging_info_token": null,
        "more_carousel_media_available": null,
        "number_of_qualities": 3,
        "organic_tracking_token": "eyJ2ZXJzaW9uIjo2LCJwYXlsb2FkIjp7ImlzX2FuYWx5dGljc190cmFja2VkIjp0cnVlLCJ1dWlkIjoiQU81M1BKQ3h5M09jcWFidWNPX2FSVjY0MDAwOTkx…",
        "original_height": 1280,
        "original_width": 720,
        "permalink": "https://www.instagram.com/reel/DeGYO_dscCn/",
        "pk": "4000991902298128551",
        "play_count": 4180317,
        "taken_at": 1791175448,
        "tallest_media_aspect_ratio": null,
        "total_carousel_media_count": null,
        "translated_video_subtitles": null,
        "video_codec": "av01.0.05M.08.0.111.01.01.01.0",
        "video_duration": 14.166,
        "video_imf_spec": null,
        "video_sticker_locales": [],
        "video_subtitles_confidence": null,
        "video_subtitles_enabled": true,
        "video_subtitles_generated": null,
        "video_subtitles_locale": "en_US",
        "video_subtitles_translations_enabled": null,
        "video_subtitles_uri": "https://scontent-fra3-1.cdninstagram.com/...",
        "video_versions": [
          {
            "height": 1280,
            "id": "1421717663385078v",
            "type": 101,
            "url": "https://scontent-fra3-2.cdninstagram.com/...",
            "width": 720
          }
        ],
        "view_count": null,
        "visibility": null,
        "ai_interactive_embodiment_attachment_style_info": null,
        "are_remixes_crosspostable": true,
        "branded_content_ads_boost_post_tokens": null,
        "can_modify_carousel": null,
        "can_see_insights_as_brand": false,
        "can_view_more_preview_comments": false,
        "caption": {
          "__typename": "XDTCommentDict",
          "strong_id__": "17907006558563921",
          "pk": "17907006558563921",
          "bit_flags": 0,
          "content_type": "comment",
          "created_at": 1791175427,
          "created_at_utc": 1791175427,
          "did_report_as_spam": false,
          "fb_mentioned_users": null,
          "is_covered": false,
          "is_ranked_comment": false,
          "media_id": "4000991902298128551",
          "private_reply_status": 0,
          "share_enabled": false,
          "status": "Active",
          "text": "💕 #foryou #love #explore #relationshipgoals❤️ #viral",
          "text_translation": null,
          "type": 1,
          "user": {
            "__typename": "XDTUserDict",
            "strong_id__": "5488851271",
            "__is_XDTUserDict": true,
            "id": "5488851271",
            "has_onboarded_to_text_post_app": null,
            "is_active": null,
            "is_private": false,
            "is_verified": false,
            "fbid_v2": "17841405378156106",
            "follower_count": 59583,
            "full_name": "Erica 🌸",
            "profile_pic_id": "3721645377620752699_5488851271",
            "profile_pic_url": "https://scontent-fra3-2.cdninstagram.com/...",
            "social_context": null,
            "username": "thehillsfamilyy"
          }
        },
        "caption_is_edited": false,
        "client_cache_key": "NDAwMDk5MTkwMjI5ODEyODU1MQ==.3",
        "clips_attribution_info": null,
        "coauthor_producer_can_see_organic_insights": false,
        "coauthor_producers": [],
        "comment_count": 918,
        "commenting_disabled_for_viewer": null,
        "comments_disabled": null,
        "dominant_color": null,
        "facepile_top_likers": null,
        "fb_like_count": 7469,
        "fb_play_count": 548154,
        "filter_type": 0,
        "fundraiser_tag": {
          "beneficiary_name": null,
          "beneficiary_username": null,
          "can_viewer_donate": null,
          "can_viewer_remove_fundraiser_tag": null,
          "contextual_title_str": null,
          "formatted_amount_raised": null,
          "formatted_fundraiser_progress_info_text": null,
          "formatted_goal_amount": null,
          "fundraiser_id": null,
          "fundraiser_owner_username": null,
          "fundraiser_title": null,
          "fundraiser_type": null,
          "is_media_owner_fundraiser_owner": null,
          "progress_str": null,
          "show_fundraiser_owner_attribution": null,
          "thumbnail_display_url": null
        },
        "gizmo_content_url": null,
        "has_audio": true,
        "has_liked": false,
        "hide_view_all_comment_entrypoint": true,
        "media_notes": {
          "items": []
        },
        "media_repost_count": 6665,
        "horizon_attribution_info": null,
        "igtv_series_info": null,
        "igtv_shopping_info": null,
        "collection_media": null,
        "invited_coauthor_producers": [],
        "is_artist_pick": null,
        "is_fb_only": null,
        "is_in_profile_grid": false,
        "is_internal_only": null,
        "is_post_live": null,
        "is_interactive_content": null,
        "is_post_live_clips_media": false,
        "is_social_ufi_disabled": false,
        "is_tagged_media_shared_to_viewer_profile_grid": false,
        "like_count": 82785,
        "share_count_disabled": false,
        "snippets_attribution_info": null,
        "music_metadata": null,
        "organic_cta_type": null,
        "original_media_has_visual_reply_media": false,
        "photo_of_you": null,
        "product_tags": null,
        "profile_grid_control_enabled": false,
        "reshare_count": 70308,
        "floating_context_items": [],
        "shop_routing_user_id": null,
        "should_request_ads": false,
        "social_context": [],
        "sponsor_tags": null,
        "story_notify_me_stickers": null,
        "story_polls": null,
        "story_prompts": null,
        "story_sliders": null,
        "subscription_media_visibility": null,
        "byoa_langs": null,
        "snippets_overlays": null,
        "title": null,
        "usertags": null,
        "video_subtitles_status": null,
        "visual_comment_reply_sticker_info": null,
        "top_likers": [],
        "related_ads_pivots_media_info": "HANDLED_BY_ASYNC_RAP_ELIGIBILITY",
        "is_eligible_for_shoppable_everything": null,
        "visual_replies_info": null,
        "boost_unavailable_identifier": null,
        "boost_unavailable_reason": null,
        "boosted_by_sponsor": null,
        "boosted_post_id": null,
        "boosted_status": null,
        "can_reply": null,
        "can_viewer_reshare": true,
        "can_viewer_save": true,
        "clips_tab_pinned_user_ids": [],
        "clips_trial": null,
        "comment_inform_treatment": {
          "should_have_inform_treatment": false,
          "text": ""
        },
        "comment_likes_enabled": true,
        "creative_config": null,
        "crosspost_metadata": {
          "fb_downstream_use_xpost_metadata": {
            "downstream_use_xpost_deny_reason": "NONE"
          }
        },
        "cta_rendering_config": {
          "multiple_cta_style": null,
          "primary_cta_type": "NONE",
          "primary_cta": {
            "cta_type": null,
            "enable_swap_for_cdd": true,
            "enable_swap_for_rap": false
          },
          "secondary_cta_type": null,
          "secondary_cta": null
        },
        "deleted_reason": 0,
        "enable_media_notes_production": true,
        "enable_waist": true,
        "explore_hide_comments": null,
        "gen_ai_detection_method": {
          "detection_method": "NONE"
        },
        "ai_label_info": null,
        "has_delayed_metadata": false,
        "has_hidden_comments": null,
        "has_more_comments": true,
        "has_reshares": null,
        "has_shared_to_fb": 0,
        "has_viewer_saved": null,
        "ig_media_sharing_disabled": false,
        "inventory_source": null,
        "media_reposter_bottomsheet_enabled": false,
        "media_ui_attributions_data": [],
        "mezql_token": "",
        "open_carousel_show_follow_button": null,
        "open_carousel_submission_state": null,
        "wearable_attribution_info": null,
        "is_comments_gif_composer_enabled": true,
        "is_photo_comments_composer_enabled_for_author": true,
        "is_currently_promoting_by_sponsor": null,
        "is_organic_product_tagging_eligible": true,
        "is_reshare_of_text_post_app_media_in_ig": false,
        "is_shared_from_basel": null,
        "is_third_party_downloads_eligible": true,
        "lat": null,
        "lng": null,
        "location": null,
        "mashup_info": null,
        "max_num_visible_preview_comments": 2,
        "media_appreciation_settings": null,
        "media_attributions_data": [],
        "media_cropping_info": null,
        "media_notice": null,
        "preview": null,
        "sharing_friction_info": {
          "should_have_sharing_friction": false
        },
        "subscribe_cta_visible": false,
        "thumbnails": null,
        "clips_captions": null,
        "clips_captions_translations_urls": null,
        "clips_text": null,
        "sticker_translations_enabled": null,
        "upcoming_event": null,
        "view_state_item_type": 128,
        "is_eligible_for_visual_discovery": null,
        "visual_discovery_ineligibility_reason": null,
        "voice_translations_consumption_data": null,
        "xpost_deny_reason": null
      }
    ],
    "more_available": true
  },
  "next_page_id": "3bc5348f6ce056d308cdccf94d3c02c59015da0caacfaeeba86b1a9ccec5cdc3"
}
```

</details>

## <span class="http-method">GET</span> `/g2/location/by/id` { #get-g2locationbyid .endpoint data-toc-label="/g2/location/by/id" }

Place by ID: name, coordinates, category, description.

Location details via mobile GraphQL — replaces [`/v1/location/by/id`](../v1/locations.md#get-v1locationbyid),
where Instagram stopped returning lat/lng

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `id` | string | Yes | Location ID (`pk`), for example `213131048` |

**Returns** a JSON object as Instagram returns it. It has no fixed schema, see the example.

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/g2/location/by/id?id=213131048"
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/g2/location/by/id",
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
      "https://api.hikerapi.com/g2/location/by/id?id=213131048",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/Location/location_by_id_g2_location_by_id_get){ .explorer-link target=_blank rel=noopener }

<details data-search-exclude>
<summary>Example response</summary>

```json
{
  "name": "Berlin, Germany",
  "lat": 52.518391,
  "lng": 13.401251,
  "category": "Region",
  "description": "Berlin is the capital and the largest city of Germany as well as one of its 16 constituent states. With a population of approximately 3.7 million, Berlin is the second most populous city proper in the European Union and the seventh most populous urban area in the European Union. Located in northeastern Germany on the banks of the rivers Spree and Havel, it is the centre of the Berlin-Brandenburg Metropolitan Region, which has roughly 6 million residents from more than 180 nations. Due to its location in the European Plain, Berlin is influenced by a temperate seasonal climate. Around one-third of the city's area is composed of forests, parks, gardens, rivers, canals and lakes.First documented in the 13th century and situated at the crossing of two important historic trade routes, Berlin became the capital of the Margraviate of Brandenburg, the Kingdom of Prussia (1701–1918), the German Empire (1871–1918), the Weimar Republic (1919–1933) and the Third Reich (1933–1945). Berlin in the 1920s was the third largest municipality in the world. After World War II and its subsequent occupation by the victorious countries, the city was divided; East Berlin was declared capital of East Germany, while West Berlin became a de facto West German exclave, surrounded by the Berlin Wall (1961–1989) and East German territory. Following German reunification in 1990, Berlin once again became the capital of all of Germany.",
  "thumbnail_url": null,
  "external_id": "111175118906315",
  "external_id_source": "facebook_places",
  "pk": "213131048"
}
```

</details>

## <span class="http-method">GET</span> `/g2/location/web/by/id` { #get-g2locationwebbyid .endpoint data-toc-label="/g2/location/web/by/id" }

Place by ID from Instagram's web API: category, coordinates, hours.

Web detail alternative with category, coordinates, media count and hours.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `location_id` | string | Yes | Location ID (`pk`), for example `213131048` |

**Returns** a JSON object as Instagram returns it. It has no fixed schema, see the example.

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/g2/location/web/by/id?location_id=213131048"
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/g2/location/web/by/id",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"location_id": "213131048"},
        timeout=30,
    )
    response.raise_for_status()
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/g2/location/web/by/id?location_id=213131048",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/Location/location_web_by_id_g2_location_web_by_id_get){ .explorer-link target=_blank rel=noopener }

<details data-search-exclude>
<summary>Example response</summary>

```json
{
  "data": {
    "xdt_location_get_web_info": {
      "native_location_data": {
        "location_info": {
          "name": "Berlin, Germany",
          "phone": "",
          "category": "Region",
          "media_count": 34256381,
          "price_range": 4,
          "lat": 52.518391,
          "lng": 13.401251,
          "slug": "berlin-germany",
          "location_id": "213131048",
          "location_address": "",
          "location_city": "",
          "location_zip": "",
          "ig_business": {
            "profile": null
          },
          "hours": {
            "status": ""
          }
        }
      }
    }
  },
  "extensions": {
    "server_metadata": {
      "request_start_time_ms": 1794577636210,
      "time_at_flush_ms": 1794577636276
    },
    "is_final": true
  }
}
```

</details>

## <span class="http-method">GET</span> `/gql/highlight/by/id` { #get-gqlhighlightbyid .endpoint data-toc-label="/gql/highlight/by/id" }

Highlight with its stories, from Instagram's web API.

Web alternative to [`/v2/highlight/by/id`](../v2/highlights.md#get-v2highlightbyid) with its own raw envelope.

Items: `data.xdt_api__v1__feed__reels_media__connection.edges[].node.items`.
Web items carry fewer fields than mobile (about 60 instead of 100), and
`video_versions` have only `type` and `url`, no sizes. Serving-viewer data
is omitted.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `id` | string | Yes | Highlight ID (`pk`), digits only |

**Returns** a JSON object as Instagram returns it. It has no fixed schema, see the example.

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/gql/highlight/by/id?id=18085475671830440"
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/gql/highlight/by/id",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"id": "18085475671830440"},
        timeout=30,
    )
    response.raise_for_status()
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/gql/highlight/by/id?id=18085475671830440",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/Highlights/highlight_by_id_gql_highlight_by_id_get){ .explorer-link target=_blank rel=noopener }

<details data-search-exclude>
<summary>Example response (abridged: long lists and strings are cut)</summary>

```json
{
  "data": {
    "xdt_api__v1__feed__reels_media__connection": {
      "edges": [
        {
          "node": {
            "id": "highlight:18085475671830440",
            "items": [
              {
                "pk": "3773586006193708855",
                "id": "3773586006193708855_75885841119",
                "has_audio": true,
                "ai_label_info": null,
                "carousel_media": null,
                "code": "DReeHq0j583",
                "image_versions2": {
                  "candidates": [
                    {
                      "height": 1138,
                      "url": "https://instagram.fsjc1-4.fna.fbcdn.net/v/t51.71878-15/588154318_728190939725494_5950880813983757081_n.jpg?stp=dst-jpg_e…",
                      "width": 640
                    }
                  ]
                },
                "original_width": 1076,
                "original_height": 1914,
                "taken_at": 1764066518,
                "is_dash_eligible": 1,
                "number_of_qualities": 4,
                "video_versions": [
                  {
                    "type": 101,
                    "url": "https://instagram.fsjc1-4.fna.fbcdn.net/o1/v/t2/f2/m78/AQOUjhHv0lGqQdnEa9pFVkGCLHQivW23hFrzQ-TB2B3PJmkSnN-NxgSpslUdeQJ8K…"
                  }
                ],
                "media_type": 2,
                "visual_comment_reply_sticker_info": null,
                "story_hashtags": null,
                "story_locations": null,
                "text_post_share_to_ig_story_stickers": null,
                "story_countdowns": null,
                "story_questions": null,
                "story_sliders": null,
                "link": null,
                "video_duration": 20.038,
                "custom_list_info": null,
                "is_story_edited": false,
                "product_type": "story",
                "reshared_story_media_author": null,
                "audience": null,
                "has_liked": null,
                "viewer_count": null,
                "viewers": [],
                "can_reshare": true,
                "story_music_stickers": [
                  {
                    "music_asset_info": {
                      "should_mute_audio": false,
                      "should_mute_audio_reason": "",
                      "title": "شو حلوة عيونك (feat. U)",
                      "display_artist": "زيد فيصل"
                    },
                    "id": "18557379073030905"
                  }
                ],
                "user": {
                  "pk": "75885841119",
                  "id": "75885841119",
                  "is_ai_user": null,
                  "aigm_account_label_info": {
                    "is_enabled": false
                  },
                  "instagram_pk": "75885841119",
                  "interop_messaging_user_fbid": "17843112720529120"
                },
                "inventory_source": null,
                "carousel_media_count": null,
                "media_overlay_info": null,
                "caption": null,
                "accessibility_caption": null,
                "organic_tracking_token": "eyJ2ZXJzaW9uIjo1LCJwYXlsb2FkIjp7ImlzX2FuYWx5dGljc190cmFja2VkIjp0cnVlLCJ1dWlkIjoiMTdjYTJhNjQtNzFiZC00ZWUyLTkwZWItZTQ1NTBk…",
                "story_bloks_stickers": null,
                "story_link_stickers": null,
                "story_bloks_tappables": null,
                "story_feed_media": null,
                "story_cta": null,
                "reel_media_background": null,
                "preview": null,
                "is_paid_partnership": false,
                "sponsor_tags": null,
                "wearable_attribution_info": null,
                "story_app_attribution": null,
                "has_translation": false,
                "boosted_status": null,
                "can_see_insights_as_brand": false,
                "boost_unavailable_identifier": null,
                "boost_unavailable_reason": null,
                "can_viewer_reshare": null,
                "expiring_at": 1764152918,
                "ig_media_sharing_disabled": false,
                "sharing_friction_info": {
                  "should_have_sharing_friction": false,
                  "bloks_app_url": null
                },
                "can_reply": true,
                "__typename": "XDTMediaDict"
              }
            ],
            "unviewable_authors_infos": [],
            "user": {
              "__typename": "XDTUserDict",
              "pk": "75885841119",
              "id": "75885841119",
              "interop_messaging_user_fbid": "17843112720529120",
              "username": "salwaaa_ki",
              "profile_pic_url": "https://instagram.fsjc1-4.fna.fbcdn.net/v/t51.82787-19/849772612_17917312242529120_6052971261470192571_n.jpg?stp=dst-jpg…",
              "is_private": false,
              "user_id": "75885841119",
              "is_verified": true,
              "aigm_account_label_info": {
                "attribution_label_text": null,
                "is_auto_detected": false,
                "is_enabled": false,
                "is_manually_enabled": false
              },
              "transparency_label": null,
              "transparency_product": null,
              "transparency_product_enabled": false
            },
            "seen": null,
            "reel_type": "highlight_reel",
            "cover_media": {
              "cropped_image_version": {
                "url": "https://instagram.fsjc1-4.fna.fbcdn.net/v/t51.82787-15/788574778_17909700327529120_54279256402145556_n.jpg?stp=c0.513.10…"
              },
              "full_image_version": null
            },
            "title": "me 🦋",
            "can_reshare": true,
            "latest_reel_media": 1788954910,
            "muted": null,
            "__typename": "XDTReelDict"
          },
          "cursor": null
        }
      ],
      "page_info": {
        "end_cursor": "highlight:18085475671830440",
        "has_next_page": false,
        "has_previous_page": false,
        "start_cursor": "highlight:18085475671830440"
      }
    }
  },
  "extensions": {
    "server_metadata": {
      "request_start_time_ms": 1792408772738,
      "time_at_flush_ms": 1792408775619
    },
    "is_final": true
  }
}
```

</details>

## Deprecated endpoints

Use the alternative named for each endpoint. Retired endpoints answer **410 Gone** and are never charged, see [Response codes](../response-codes.md). The rest still work and will be removed in a future version.

### <del><span class="http-method">GET</span> `/gql/comments/chunk`</del> { #get-gqlcommentschunk .endpoint data-toc-label="/gql/comments/chunk" }

!!! warning
    Use [`/v1/media/comments/chunk`](../v1/media.md#get-v1mediacommentschunk) or [`/v2/media/comments`](../v2/media.md#get-v2mediacomments) instead

### <del><span class="http-method">GET</span> `/gql/comments`</del> { #get-gqlcomments .endpoint data-toc-label="/gql/comments" }

!!! warning
    Use [`/v1/media/comments/chunk`](../v1/media.md#get-v1mediacommentschunk) or [`/v2/media/comments`](../v2/media.md#get-v2mediacomments) instead

### <del><span class="http-method">GET</span> `/gql/comments/threaded/chunk`</del> { #get-gqlcommentsthreadedchunk .endpoint data-toc-label="/gql/comments/threaded/chunk" }

!!! warning
    Use [`/v2/media/comments/replies`](../v2/media.md#get-v2mediacommentsreplies) instead

### <del><span class="http-method">GET</span> `/gql/comment/likers`</del> { #get-gqlcommentlikers .endpoint data-toc-label="/gql/comment/likers" }

!!! warning
    Preferable to use [`/gql/comment/likers/chunk`](#get-gqlcommentlikerschunk)

### <del><span class="http-method">GET</span> `/gql/user/related/profiles`</del> { #get-gqluserrelatedprofiles .endpoint data-toc-label="/gql/user/related/profiles" }

!!! warning
    Gone: use [`/v2/user/suggested/profiles`](../v2/user.md#get-v2usersuggestedprofiles)

### <del><span class="http-method">GET</span> `/g1/user/followers`</del> { #get-g1userfollowers .endpoint data-toc-label="/g1/user/followers" }

!!! warning
    Use [`/g2/user/followers`](#get-g2userfollowers). Get a user followers via legacy public GraphQL (one request required)

### <del><span class="http-method">GET</span> `/g1/user/following`</del> { #get-g1userfollowing .endpoint data-toc-label="/g1/user/following" }

!!! warning
    Use [`/g2/user/following`](#get-g2userfollowing). Get a user following via legacy public GraphQL (one request required)

### <del><span class="http-method">GET</span> `/gql/comments/threaded`</del> { #get-gqlcommentsthreaded .endpoint data-toc-label="/gql/comments/threaded" }

!!! warning
    Use [`/v2/media/comments/replies`](../v2/media.md#get-v2mediacommentsreplies) instead

### <del><span class="http-method">GET</span> `/gql/user/by/id`</del> { #get-gqluserbyid .endpoint data-toc-label="/gql/user/by/id" }

!!! warning
    User By Id

### <del><span class="http-method">GET</span> `/gql/user/by/username`</del> { #get-gqluserbyusername .endpoint data-toc-label="/gql/user/by/username" }

!!! warning
    Get user object by username (one request required)

### <del><span class="http-method">GET</span> `/gql/user/followers`</del> { #get-gqluserfollowers .endpoint data-toc-label="/gql/user/followers" }

!!! warning
    Use [`/g2/user/followers`](#get-g2userfollowers). Get a user followers (one request is required for every 46 followers)

### <del><span class="http-method">GET</span> `/gql/user/following`</del> { #get-gqluserfollowing .endpoint data-toc-label="/gql/user/following" }

!!! warning
    Use [`/v2/user/following`](../v2/user.md#get-v2userfollowing). Get a user following (one request is required for every 46 following)

---

New to HikerAPI? [Get an API key](https://hikerapi.com/p/7it8oc2i?utm_source=docs&utm_medium=cta&utm_content=api-gql){ target=_blank } with 100 free requests.
