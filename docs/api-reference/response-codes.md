---
title: Response codes
description: HTTP status codes of HikerAPI, the JSON body of each kind of error, which responses are charged and which requests are worth retrying.
---

# Response codes

The API answers with a standard HTTP status and a JSON body. A `2xx` status means the data is in the body. Anything else is an error, and the body says what went wrong.

| Code | Meaning | Charged | What to do |
|------|---------|---------|------------|
| `200` | Success | Yes | |
| `400` | The request could not be carried out, for example because of a bad value | Yes | Read `detail` and fix the request |
| `401` | The API key is missing or wrong | No | Send a valid key in the `x-access-key` header, see [Authentication](../getting-started/authentication.md) |
| `402` | No requests left on the account | No | [Top up the balance](https://hikerapi.com/billing){ target=_blank } |
| `403` | The account, post or comment is private | Yes | Nothing: the data is not public |
| `404` | The account, post or comment was not found. Also returned for a path that does not exist | Yes | Check the ID, the username and the path |
| `405`, `415` | A method other than `GET` | No | Use `GET` |
| `410` | The endpoint is retired | No | Use the replacement named in the endpoint's docs |
| `422` | A required parameter is missing or has the wrong type | No | Read `detail`: it names the parameter |
| `429` | Too many requests per second | No | Wait and repeat, see [Rate limits](../guides/rate-limits.md) |
| `500` | The request failed on our side or at Instagram | No | Repeat a few times with a pause |
| `503` | The service is overloaded | No | Repeat a few times with a pause |
| `504` | The request took too long | No | Repeat a few times with a pause |

Less common: `307` means the resource is temporarily at another URL, and `408` means the server waited too long and closed the connection.

!!! info "Billing note"
    Only `200`, `400`, `403` and `404` responses are charged — the API does the work even when the result is "not found" or "private". Everything else is free: deprecated endpoints respond with `410 Gone` and are never charged, and `50x` server errors are not charged either. An error is charged as 1 request, see [Request costs](../guides/request-costs.md).

## Error bodies

There are three shapes. All of them are JSON.

**An error from the API**, such as `400`, `403`, `404`, `410` or `500`, has a message in `detail` and a stable name in `exc_type`. The same name is in the `x-hiker-error` response header.

```json
{"detail": "We're sorry, we couldn't find that.", "exc_type": "UserNotFound"}
```

Use `exc_type` and the status code in your code. The text in `detail` can change.

**A validation error**, `422`, lists every parameter that is missing or malformed:

```json
{
  "detail": [
    {"type": "missing", "loc": ["query", "username"], "msg": "Field required", "input": null}
  ]
}
```

**An account or limit error**, `401`, `402`, `429` or `503`, has the message in `error`:

```json
{"state": false, "error": "Too many requests", "exc_type": "RateLimited"}
```

## What to retry

| Response | Retry? |
|----------|--------|
| `429` | Yes. Wait the number of seconds in the `Retry-After` header |
| `500`, `503`, `504` | Yes, up to a few times, with a growing pause. These answers are not charged |
| No answer: your timeout fired or the connection dropped | Yes, up to a few times. The call may have reached the API and been charged, and the retry is a new call |
| `400`, `401`, `402`, `403`, `404`, `410`, `422` | No. The same request gives the same answer |

Set a timeout on every request and a limit on the number of attempts. The [rate limits guide](../guides/rate-limits.md#example-async-with-rate-limiting) has a complete example.
