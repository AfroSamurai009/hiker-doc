---
title: REST v2
description: The v2 and v3 endpoints of HikerAPI - Instagram mobile API data as Instagram returns it, with next_page_id pagination. Users, media, stories, search and audio tracks.
---

# REST v2

Endpoints backed by Instagram's mobile API that answer with **Instagram's own JSON**: every field Instagram returns, under Instagram's names. Response shapes differ between endpoints, so use the example response of each one as the guide.

These pages also hold the two `/v3/` endpoints and the legacy `/a2/user`.

Every endpoint is a `GET` request with your key in the `x-access-key` header, see [Authentication](../../getting-started/authentication.md). On paged endpoints the answer is `{"response": ..., "next_page_id": ...}`: pass `next_page_id` back unchanged as `page_id` to get the next page, see [Pagination](../../guides/pagination.md).

Big IDs come as numbers here. In JavaScript add `safe_int=true` to get them as strings, see [Instagram IDs](../../guides/instagram-ids.md#big-numbers-in-javascript).

| Resource | Description | Endpoints |
|----------|-------------|-----------|
| [User](user.md) | Profiles, following, stories, highlights | 14 |
| [Media](media.md) | Posts, reels, likers, comments | 10 |
| [Stories](stories.md) | Single stories | 2 |
| [Highlights](highlights.md) | Story highlights | 1 |
| [Hashtags](hashtags.md) | Hashtag info | 1 |
| [Locations](locations.md) | Place search by text | 1 |
| [Search](search.md) | Search accounts, hashtags, music | 4 |
| [Track](track.md) | Audio tracks and music | 3 |
