# JavaScript SDK

Official Node.js client for HikerAPI.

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

## Pagination

```javascript
const allFollowers = [];
let cursor = null;

while (true) {
  const [chunk, nextCursor] = await client.userFollowersChunkGql(
    "173560420",
    null,
    cursor
  );
  allFollowers.push(...chunk);
  if (!nextCursor) break;
  cursor = nextCursor;
}
```

## Method naming

SDK methods map 1:1 to API endpoints:

| Endpoint | Method |
|----------|--------|
| `GET /v1/user/by/username` | `client.userByUsernameV1()` |
| `GET /v2/user/by/username` | `client.userByUsernameV2()` |
| `GET /gql/user/followers/chunk` | `client.userFollowersChunkGql()` |

Pattern: `endpointPathVersion()` in camelCase, arguments in the order of the endpoint parameters.

## Without SDK

```javascript
const headers = { "x-access-key": "YOUR_TOKEN" };

const response = await fetch(
  "https://api.hikerapi.com/v1/user/by/username?username=cristiano",
  { headers }
);
const user = await response.json();
```

See [API Reference](../api-reference/v1/index.md) for all endpoints.
