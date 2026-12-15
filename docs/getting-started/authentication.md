---
title: Authentication
description: Send your HikerAPI key in the x-access-key header. How to get a key, keep it secret, replace it and check your balance.
---

# Authentication

Every request needs your API key in the `x-access-key` header.

```bash
curl -H "x-access-key: YOUR_TOKEN" \
  "https://api.hikerapi.com/v1/user/by/username?username=cristiano"
```

## Get your API key

1. [Sign up at hikerapi.com](https://hikerapi.com/p/7it8oc2i?utm_source=docs&utm_medium=cta&utm_content=auth-signup){ target=_blank }
2. Complete the Telegram verification step shown during signup
3. Copy your key from the [Tokens page](https://hikerapi.com/tokens){ target=_blank }

A new account has **100 free requests**. No credit card is needed.
{ #free-trial }

## Send the key { #usage }

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/sys/balance"
    ```

=== "Python SDK"

    ```python
    from hikerapi import Client

    cl = Client(token="YOUR_TOKEN")
    # or set HIKERAPI_TOKEN and call Client()
    ```

=== "Python requests"

    ```python
    import requests

    session = requests.Session()
    session.headers["x-access-key"] = "YOUR_TOKEN"
    ```

=== "JavaScript"

    ```javascript
    const headers = { "x-access-key": "YOUR_TOKEN" };
    ```

The API also accepts the key as an `access_key` query parameter. Prefer the header: a key in the URL ends up in logs and browser history.

Without a valid key the API answers `401`:

```json
{"state": false, "error": "Unauthorized request: pass access_key or login via https://hikerapi.com/login"}
```

## Keep the key secret

The key spends your balance, so treat it like a password.

- Call the API from your server. A key inside a web page or a mobile app can be read by anyone who opens it.
- Keep it in an environment variable or a secret store, not in the code. Both SDKs read `HIKERAPI_TOKEN` when you create the client without arguments.
- Do not print it in logs or paste it into tickets and chats.
- If a key leaks, create a new one on the [Tokens page](https://hikerapi.com/tokens){ target=_blank } and delete the old one. A deleted key stops working within a minute.

You can create several keys, for example one per application, and delete them independently.

## Check your balance

[`/sys/balance`](../api-reference/system.md#get-sysbalance) is free and shows what is left on the account:

```bash
curl -H "x-access-key: YOUR_TOKEN" \
  "https://api.hikerapi.com/sys/balance"
```

```json
{
  "requests": 100000,
  "rate": 15,
  "currency": "USD",
  "amount": 100.0
}
```

| Field | Meaning |
|-------|---------|
| `requests` | Requests left. Updated with every call: use it for quota checks and low-balance alerts |
| `rate` | Your rate limit in requests per second, see [Rate limits](../guides/rate-limits.md) |
| `amount` | Money left. Updated once per hour, so it stands still between two charges while `requests` goes down. Top-ups appear within seconds |
| `currency` | Currency of `amount` |
