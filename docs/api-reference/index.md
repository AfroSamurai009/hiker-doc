---
title: API reference
description: Base URL, authentication and the groups of HikerAPI endpoints, with a table that maps common tasks to the endpoint to call.
search:
  boost: 2
---

# API reference

HikerAPI is a set of `GET` endpoints that return public Instagram data as JSON. You do not need an Instagram account or OAuth: every request is signed with your HikerAPI key.

- **Base URL:** `https://api.hikerapi.com`
- **Authentication:** the `x-access-key` header with your key, see [Authentication](../getting-started/authentication.md)
- **Method:** `GET` on every endpoint
- **Answer:** JSON. An error is an HTTP status and a JSON body, see [Response codes](response-codes.md)
- **OpenAPI spec:** [`https://api.hikerapi.com/openapi.json`](https://api.hikerapi.com/openapi.json){ target=_blank rel=noopener }
- **Try requests in the browser:** [API explorer](https://api.hikerapi.com/docs){ target=_blank rel=noopener } (Swagger UI) or [ReDoc](https://api.hikerapi.com/redoc){ target=_blank rel=noopener }

## Find an endpoint by task

| I need | Call | Notes |
|--------|------|-------|
| A profile by username | [`/v1/user/by/username`](v1/user.md#get-v1userbyusername) | Typed [`User`](objects.md#user) object. [`/v2/user/by/username`](v2/user.md#get-v2userbyusername) returns Instagram's full JSON |
| A profile by user ID | [`/v1/user/by/id`](v1/user.md#get-v1userbyid) | |
| Posts of a user | [`/g2/user/medias`](gql/index.md#get-g2usermedias) | One page per call |
| Reels of a user | [`/g2/user/clips`](gql/index.md#get-g2userclips) | |
| Followers, following | [`/g2/user/followers`](gql/index.md#get-g2userfollowers), [`/g2/user/following`](gql/index.md#get-g2userfollowing) | |
| A post or reel by URL or shortcode | [`/v1/media/by/url`](v1/media.md#get-v1mediabyurl), [`/v1/media/by/code`](v1/media.md#get-v1mediabycode) | Typed [`Media`](objects.md#media) object |
| Comments of a post | [`/v2/media/comments`](v2/media.md#get-v2mediacomments) | |
| Likers of a post | [`/v3/media/likers`](v2/media.md#get-v3medialikers) | |
| Active stories of a user | [`/v2/user/stories`](v2/user.md#get-v2userstories) | |
| Story highlights of a user | [`/v2/user/highlights`](v2/user.md#get-v2userhighlights) | |
| Posts with a hashtag | [`/g2/hashtag/medias`](gql/index.md#get-g2hashtagmedias) | Ranked by relevance, not by date |
| Places by name | [`/v2/location/search`](v2/locations.md#get-v2locationsearch) | |
| Accounts and posts by keyword | [`/gql/topsearch`](gql/index.md#get-gqltopsearch) | |
| An audio track | [`/v2/track/by/id`](v2/track.md#get-v2trackbyid) | |
| My balance and rate limit | [`/sys/balance`](system.md#get-sysbalance) | Free |

## How the endpoints are grouped

The first part of a path tells you where the data comes from and what the answer looks like.

| Prefix | Source | Answer |
|--------|--------|--------|
| `/v1/` | Instagram mobile API | Typed objects with a fixed set of fields, listed in [Objects](objects.md) |
| `/v2/`, `/v3/` | Instagram mobile API | Instagram's own JSON. Paged endpoints wrap it as `{"response": ..., "next_page_id": ...}` |
| `/gql/`, `/g2/` | Instagram GraphQL API | Instagram's own JSON. `/g2/` is the newer generation and uses the same `response` / `next_page_id` wrapper |
| `/a2/` | Instagram web API (legacy) | Instagram's own JSON |
| `/sys/` | HikerAPI | Your account: balance and rate limit |

The GraphQL endpoints are ordinary `GET` requests too: you never write a GraphQL query.

A higher number does not mean "newer and better". Pick by what you need: typed objects from `/v1/`, or the complete Instagram JSON from the others. When an endpoint is deprecated, its entry in the reference names the replacement.

## All reference pages

| API | Pages | Live endpoints |
|-----|-------|----------------|
| REST v1 | [User](v1/user.md), [Media](v1/media.md), [Stories](v1/stories.md), [Highlights](v1/highlights.md), [Hashtags](v1/hashtags.md), [Locations](v1/locations.md), [Shop](v1/shop.md), [Search](v1/search.md) | 50 |
| REST v2 | [User](v2/user.md), [Media](v2/media.md), [Stories](v2/stories.md), [Highlights](v2/highlights.md), [Hashtags](v2/hashtags.md), [Locations](v2/locations.md), [Search](v2/search.md), [Track](v2/track.md) | 36 |
| GraphQL | [GraphQL endpoints](gql/index.md) | 29 |
| System | [System endpoints](system.md) | 1 |

Endpoints that Instagram no longer supports are kept at the bottom of each page under "Deprecated endpoints". Retired ones answer `410 Gone` and are not charged. See the [deprecation policy](https://hikerapi.com/help/api-deprecation-policy){ target=_blank rel=noopener }.
