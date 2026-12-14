---
title: Pagination
description: How to page through HikerAPI results. Every list endpoint returns a cursor with each page and takes it back as a parameter, in one of three shapes.
search:
  boost: 2
---

# Pagination

List endpoints return one page per call. To get the next page you send the same request again with the cursor from the previous answer. Each page is a separate call and is charged like any other.

Three rules hold everywhere:

- **Pass the cursor back unchanged.** It is an opaque string: do not parse or build it.
- **Ask for the next page right away.** Cursors are short-lived: with a stale one you can get duplicates.
- **Stop when the cursor is empty.** `null` or `""` means the last page. Put your own limit on the number of pages too, so a loop cannot spend the whole balance.

## The three shapes

### `next_page_id` in an object

The `/v2/` and `/g2/` endpoints answer with an object. Instagram's data is in `response`, the cursor is next to it:

```json
{
  "response": {"items": []},
  "next_page_id": "QVFCbGVKc0Nkc2NkVE5r"
}
```

Send `next_page_id` back as `page_id`. One endpoint, [`/g2/user/medias`](../api-reference/gql/index.md#get-g2usermedias), takes it under the name `next_page_id`.

=== "Python requests"

    ```python
    import os

    import requests

    session = requests.Session()
    session.headers["x-access-key"] = os.environ["HIKERAPI_TOKEN"]

    params = {"user_id": "787132"}
    posts = []

    for _ in range(3):  # at most 3 pages = 3 requests
        response = session.get(
            "https://api.hikerapi.com/g2/user/medias", params=params, timeout=30
        )
        response.raise_for_status()
        page = response.json()
        posts.extend(page["response"]["items"])
        if not page["next_page_id"]:
            break
        params["next_page_id"] = page["next_page_id"]

    print(len(posts), "posts")
    ```

=== "Python SDK"

    ```python
    from hikerapi import Client

    cl = Client()  # reads HIKERAPI_TOKEN
    posts = []
    cursor = None

    for _ in range(3):  # at most 3 pages = 3 requests
        page = cl.user_medias_g2(user_id="787132", next_page_id=cursor)
        posts.extend(page["response"]["items"])
        cursor = page["next_page_id"]
        if not cursor:
            break

    print(len(posts), "posts")
    ```

=== "JavaScript"

    ```javascript
    const headers = { "x-access-key": process.env.HIKERAPI_TOKEN };
    const query = new URLSearchParams({ user_id: "787132" });
    const posts = [];

    for (let i = 0; i < 3; i++) { // at most 3 pages = 3 requests
      const response = await fetch(
        `https://api.hikerapi.com/g2/user/medias?${query}`,
        { headers }
      );
      if (!response.ok) throw new Error(`HTTP ${response.status}`);
      const page = await response.json();
      posts.push(...page.response.items);
      if (!page.next_page_id) break;
      query.set("next_page_id", page.next_page_id);
    }

    console.log(posts.length, "posts");
    ```

### `[items, cursor]` array

The `chunk` endpoints of `/v1/` and `/gql/` answer with an array of two items: the list, then the cursor.

```json
[
  [{"pk": "1", "username": "first"}, {"pk": "2", "username": "second"}],
  "QVFDVHduT05fM3B5SnIyNko4"
]
```

Send the second item back in the cursor parameter of the endpoint: `end_cursor` or `max_id`, see the table below.

```python
import os

import requests

session = requests.Session()
session.headers["x-access-key"] = os.environ["HIKERAPI_TOKEN"]

params = {"user_id": "787132"}
following = []

for _ in range(3):  # at most 3 pages = 3 requests
    response = session.get(
        "https://api.hikerapi.com/v1/user/following/chunk", params=params, timeout=30
    )
    response.raise_for_status()
    users, cursor = response.json()
    following.extend(users)
    if not cursor:
        break
    params["max_id"] = cursor

print(len(following), "accounts")
```

### A cursor inside Instagram's JSON

A few endpoints return Instagram's answer as is, and the cursor sits somewhere inside it. The table names the field for each of them.

## Cursor of every paginated endpoint

| Endpoint | Cursor parameter | Next cursor |
|----------|------------------|-------------|
| [`/g2/hashtag/medias`](../api-reference/gql/index.md#get-g2hashtagmedias) | `page_id` | `next_page_id` of the response |
| [`/g2/media/comments`](../api-reference/gql/index.md#get-g2mediacomments) | `page_id` | `next_page_id` of the response |
| [`/g2/user/clips`](../api-reference/gql/index.md#get-g2userclips) | `page_id` | `next_page_id` of the response |
| [`/g2/user/followers`](../api-reference/gql/index.md#get-g2userfollowers) | `page_id` | `next_page_id` of the response |
| [`/g2/user/followers/search`](../api-reference/gql/index.md#get-g2userfollowerssearch) | `page_id` | `next_page_id` of the response |
| [`/g2/user/following`](../api-reference/gql/index.md#get-g2userfollowing) | `page_id` | `next_page_id` of the response |
| [`/g2/user/following/search`](../api-reference/gql/index.md#get-g2userfollowingsearch) | `page_id` | `next_page_id` of the response |
| [`/g2/user/medias`](../api-reference/gql/index.md#get-g2usermedias) | `next_page_id` | `next_page_id` of the response |
| [`/g2/user/posts`](../api-reference/gql/index.md#get-g2userposts) | `page_id` | `next_page_id` of the response |
| [`/g2/user/reposts`](../api-reference/gql/index.md#get-g2userreposts) | `page_id` | `next_page_id` of the response |
| [`/g2/user/tagged`](../api-reference/gql/index.md#get-g2usertagged) | `page_id` | `next_page_id` of the response |
| [`/gql/comment/likers/chunk`](../api-reference/gql/index.md#get-gqlcommentlikerschunk) | `end_cursor` | the second item of the response array |
| [`/gql/topsearch`](../api-reference/gql/index.md#get-gqltopsearch) | `end_cursor` | `end_cursor` of the response when you pass `flat=true` |
| [`/gql/user/clips`](../api-reference/gql/index.md#get-gqluserclips) | `max_id` | `max_id` of the response when you pass `flat=true` |
| [`/gql/user/followers/chunk`](../api-reference/gql/index.md#get-gqluserfollowerschunk) | `end_cursor` | the second item of the response array |
| [`/gql/user/following/chunk`](../api-reference/gql/index.md#get-gqluserfollowingchunk) | `end_cursor` | the second item of the response array |
| [`/gql/user/highlights`](../api-reference/gql/index.md#get-gqluserhighlights) | `page_id` | `next_page_id` of the response |
| [`/gql/user/medias`](../api-reference/gql/index.md#get-gqlusermedias) | `profile_grid_items_cursor` | `profile_grid_items_cursor` of the response when you pass `flat=true` |
| [`/gql/user/reposts`](../api-reference/gql/index.md#get-gqluserreposts) | `repost_next_max_id` | `max_id` of the response when you pass `flat=true` |
| [`/v1/location/medias/recent/chunk`](../api-reference/v1/locations.md#get-v1locationmediasrecentchunk) | `max_id` | the second item of the response array |
| [`/v1/location/medias/top/chunk`](../api-reference/v1/locations.md#get-v1locationmediastopchunk) | `max_id` | the second item of the response array |
| [`/v1/media/comments/chunk`](../api-reference/v1/media.md#get-v1mediacommentschunk) | `min_id` | the second item of the response array |
| [`/v1/shop/products/by_collection/chunk`](../api-reference/v1/shop.md#get-v1shopproductsby_collectionchunk) | `cursor` | the second item of the response array |
| [`/v1/user/clips/chunk`](../api-reference/v1/user.md#get-v1userclipschunk) | `end_cursor` | the second item of the response array |
| [`/v1/user/followers/chunk`](../api-reference/v1/user.md#get-v1userfollowerschunk) | `max_id` | the second item of the response array |
| [`/v1/user/following/chunk`](../api-reference/v1/user.md#get-v1userfollowingchunk) | `max_id` | the second item of the response array |
| [`/v1/user/tag/medias/chunk`](../api-reference/v1/user.md#get-v1usertagmediaschunk) | `max_id` | the second item of the response array |
| [`/v2/fbsearch/accounts`](../api-reference/v2/search.md#get-v2fbsearchaccounts) | `page_token` | `page_token` of the response |
| [`/v2/media/comments`](../api-reference/v2/media.md#get-v2mediacomments) | `page_id` | `next_page_id` of the response |
| [`/v2/media/comments/replies`](../api-reference/v2/media.md#get-v2mediacommentsreplies) | `min_id` | `next_min_child_cursor` of the response |
| [`/v2/search/hashtags`](../api-reference/v2/search.md#get-v2searchhashtags) | `page_token` | `page_token` of the response |
| [`/v2/search/music`](../api-reference/v2/search.md#get-v2searchmusic) | `next_max_id` | `page_info.next_max_id` of the response |
| [`/v2/track/by/canonical/id`](../api-reference/v2/track.md#get-v2trackbycanonicalid) | `page_id` | `next_page_id` of the response |
| [`/v2/track/by/id`](../api-reference/v2/track.md#get-v2trackbyid) | `page_id` | `next_page_id` of the response |
| [`/v2/track/stream/by/id`](../api-reference/v2/track.md#get-v2trackstreambyid) | `page_id` | `next_page_id` of the response |
| [`/v2/user/clips`](../api-reference/v2/user.md#get-v2userclips) | `page_id` | `next_page_id` of the response |
| [`/v2/user/following`](../api-reference/v2/user.md#get-v2userfollowing) | `page_id` | `next_page_id` of the response |
| [`/v2/user/highlights`](../api-reference/v2/user.md#get-v2userhighlights) | `page_id` | `next_page_id` of the response |
| [`/v2/user/highlights/by/username`](../api-reference/v2/user.md#get-v2userhighlightsbyusername) | `page_id` | `next_page_id` of the response |
| [`/v2/user/tag/medias`](../api-reference/v2/user.md#get-v2usertagmedias) | `page_id` | `next_page_id` of the response |
| [`/v3/fbsearch/accounts`](../api-reference/v2/search.md#get-v3fbsearchaccounts) | `page_token` | `page_token` of the response |

## What to expect from the data

- **Page size is Instagram's choice.** It differs between endpoints and between pages of one endpoint.
- **Lists are not always complete.** Instagram limits how much of some lists it returns, so an empty cursor can arrive before you have collected the number shown on the profile.
- **Lists change while you read them.** People follow and unfollow, posts are deleted. Expect an occasional duplicate or a missing item, and deduplicate by `pk`.
