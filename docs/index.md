---
description: Documentation of HikerAPI, an HTTP API for public Instagram data. Profiles, posts, reels, stories, comments, followers, hashtags and places as JSON, one GET request each.
hide:
  - navigation
  - toc
---

<div class="hero" markdown>
<div markdown>

# Instagram data over one HTTP API

Public profiles, posts, reels, stories, comments, followers, hashtags and places as JSON. Every call is a `GET` request with your key. You need no Instagram account, no OAuth and no scrapers of your own.
{ .hero__lead }

<div class="hero__actions" markdown>
[Get an API key](https://hikerapi.com/p/7it8oc2i?utm_source=docs&utm_medium=cta&utm_content=home-cta){ .md-button .md-button--primary target=_blank }
[Quick start](getting-started/quick-start.md){ .md-button }
</div>

A new account has 100 free requests. No credit card is needed.
{ .hero__note }

</div>
<div class="hero__panel" id="see-it-in-action" markdown>

```bash title="Request"
curl -H "x-access-key: YOUR_TOKEN" \
  "https://api.hikerapi.com/v1/user/by/username?username=natgeo"
```

```json title="Response: 8 of its 30 fields"
{
  "pk": 787132,
  "username": "natgeo",
  "full_name": "National Geographic",
  "is_private": false,
  "is_verified": true,
  "media_count": 31529,
  "follower_count": 274988955,
  "following_count": 193
}
```

</div>
</div>

## What you can get

| Data | Endpoint |
|------|----------|
| A profile by username or ID | [`/v1/user/by/username`](api-reference/v1/user.md#get-v1userbyusername), [`/v1/user/by/id`](api-reference/v1/user.md#get-v1userbyid) |
| Posts and reels of a user | [`/g2/user/medias`](api-reference/gql/index.md#get-g2usermedias), [`/g2/user/clips`](api-reference/gql/index.md#get-g2userclips) |
| Followers and following | [`/g2/user/followers`](api-reference/gql/index.md#get-g2userfollowers), [`/g2/user/following`](api-reference/gql/index.md#get-g2userfollowing) |
| A post by URL, its comments and likers | [`/v1/media/by/url`](api-reference/v1/media.md#get-v1mediabyurl), [`/v2/media/comments`](api-reference/v2/media.md#get-v2mediacomments), [`/v3/media/likers`](api-reference/v2/media.md#get-v3medialikers) |
| Stories and highlights | [`/v2/user/stories`](api-reference/v2/user.md#get-v2userstories), [`/v2/user/highlights`](api-reference/v2/user.md#get-v2userhighlights) |
| Search by keyword | [`/gql/topsearch`](api-reference/gql/index.md#get-gqltopsearch) |
| Posts with a hashtag, places by name | [`/g2/hashtag/medias`](api-reference/gql/index.md#get-g2hashtagmedias), [`/v2/location/search`](api-reference/v2/locations.md#get-v2locationsearch) |

The [API reference](api-reference/index.md) has all {{ endpoint_count }} endpoints, each with its parameters, code in four languages and a real response.

## Start here

1. [Quick start](getting-started/quick-start.md): a key and the first request in five minutes.
2. [Instagram IDs](guides/instagram-ids.md): usernames, `pk`, shortcodes and how to convert them.
3. [Pagination](guides/pagination.md): how to read a list page by page.
4. [Request costs](guides/request-costs.md) and [rate limits](guides/rate-limits.md): what a call costs and how fast you can go.

## Use it from

| From | How |
|------|-----|
| Python | [`pip install hikerapi`](sdk/python.md), sync and async clients |
| JavaScript | [`npm install hikerapi`](sdk/javascript.md), for Node.js 18 and newer |
| Go, PHP | Ready-made code with the standard library: [Go](sdk/go.md), [PHP](sdk/php.md) |
| Claude, Cursor, Codex | [MCP server](guides/ai-agents.md): the assistant calls the API itself |
| Anything else | The [OpenAPI spec](https://api.hikerapi.com/openapi.json){ target=_blank rel=noopener } and the [API explorer](https://api.hikerapi.com/docs){ target=_blank rel=noopener } |

No key yet? [Get one with 100 free requests](https://hikerapi.com/p/7it8oc2i?utm_source=docs&utm_medium=cta&utm_content=home-snippet){ target=_blank }.
