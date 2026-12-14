---
title: JavaScript SDK
description: Official Node.js client for HikerAPI. Installation, first request, pagination, error handling and plain fetch without the SDK.
---

# JavaScript SDK

Official Node.js client for HikerAPI. It needs Node.js 18 or newer and runs on the server: do not ship your API key to a browser.

## Installation

```bash
npm install hikerapi
```

## Quick start

```javascript
import { Client } from "hikerapi";

const client = new Client({ token: "YOUR_TOKEN" });

// Get user profile
const user = await client.userByUsernameV1("cristiano");
console.log(user.follower_count);

// Get the first page of followers
const [followers, endCursor] = await client.userFollowersChunkGql("173560420");
```

CommonJS works too: `const { Client } = require("hikerapi");`

`new Client()` without arguments reads the key from the `HIKERAPI_TOKEN` environment variable. Requests time out after 10 seconds, change it with `new Client({ timeout: 30000 })`.

## Pagination

Every call returns one page. Pass the cursor of the previous page to get the next one, and limit the number of pages: each one is a request.

```javascript
const comments = [];
let cursor = null;

for (let i = 0; i < 3; i++) { // at most 3 pages = 3 requests
  const page = await client.mediaCommentsV2("3776832898280228145", null, cursor);
  comments.push(...page.response.comments);
  cursor = page.next_page_id;
  if (!cursor) break;
}

console.log(comments.length, "comments");
```

The cursor parameter is named differently on some methods, see [Pagination](../guides/pagination.md).

## Errors

A response with an error status throws. The error carries the HTTP status and the body of the answer:

```javascript
try {
  await client.userByUsernameV1("this_user_does_not_exist_9f3k2q");
} catch (err) {
  console.log(err.status, err.detail);
  // 404 { detail: "We're sorry, we couldn't find that.", exc_type: 'UserNotFound' }
}
```

What each error means is in [Response codes](../api-reference/response-codes.md).

## Method naming

SDK methods map 1:1 to API endpoints:

| Endpoint | Method |
|----------|--------|
| `GET /v1/user/by/username` | `client.userByUsernameV1()` |
| `GET /v2/user/by/username` | `client.userByUsernameV2()` |
| `GET /gql/user/followers/chunk` | `client.userFollowersChunkGql()` |

Pattern: `endpointPathVersion()` in camelCase. Arguments are positional, in the order of the method signature. To set a later one, pass `null` for those before it, as `mediaCommentsV2(id, null, cursor)` does above.

## Without SDK

```javascript
const headers = { "x-access-key": "YOUR_TOKEN" };

const response = await fetch(
  "https://api.hikerapi.com/v1/user/by/username?username=cristiano",
  { headers }
);
if (!response.ok) throw new Error(`HTTP ${response.status}`);
const user = await response.json();
```

See [API reference](../api-reference/index.md) for all endpoints.
