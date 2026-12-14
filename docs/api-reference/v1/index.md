---
title: REST v1
description: The v1 endpoints of HikerAPI - Instagram mobile API data as typed objects with a fixed set of fields. Users, media, stories, highlights, locations, shop and search.
---

# REST v1

Endpoints backed by Instagram's mobile API that answer with **typed objects**: the same fields with the same types on every call. Their fields are listed in [Objects](../objects.md).

Start here when you want predictable field names and do not need every detail Instagram returns.

Every endpoint is a `GET` request with your key in the `x-access-key` header, see [Authentication](../../getting-started/authentication.md). Lists come one page per call, as an `[items, cursor]` array on the `chunk` endpoints, see [Pagination](../../guides/pagination.md).

| Resource | Description | Endpoints |
|----------|-------------|-----------|
| [User](user.md) | Profiles, followers, following | 11 |
| [Media](media.md) | Posts, reels, likers, comments | 11 |
| [Stories](stories.md) | User stories | 7 |
| [Highlights](highlights.md) | Story highlights | 3 |
| [Hashtags](hashtags.md) | Hashtag info | 1 |
| [Locations](locations.md) | Location info and media | 7 |
| [Shop](shop.md) | Seller info, collections, products | 3 |
| [Search](search.md) | Search users, hashtags, music; resolve share links | 7 |
