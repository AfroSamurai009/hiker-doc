---
title: "System endpoints"
description: "Check how many requests are left on your account and what your rate limit is. Free of charge."
---

# System endpoints

Check how many requests are left on your account and what your rate limit is. Free of charge.

Every endpoint is a `GET` request with your key in the `x-access-key` header ([Authentication](../getting-started/authentication.md)) and answers with JSON. Errors are listed in [Response codes](response-codes.md).

| Endpoint | What it does |
|----------|--------------|
| [`/sys/balance`](#get-sysbalance) | Requests and money left on your account, and your rate limit |

## <span class="http-method">GET</span> `/sys/balance` { #get-sysbalance .endpoint data-toc-label="/sys/balance" }

Requests and money left on your account, and your rate limit.

Requests left and money on the account (free, not billed)

Balance of your account: how many requests are left and how much money is on it.

**The two values refresh at different rates:**

* `requests` is **real time** — it goes down with every call you make.
* `amount` is **settled once per hour** — spending is charged in whole
  hours, a few minutes after the hour ends. Between charges `amount` looks
  frozen even though you are spending. Top-ups are the exception: they
  appear within seconds.

So use `requests` for quota checks and low-balance alerts, and `amount` for
accounting. Calling this endpoint is free — it does not consume a request.

**Returns** a [`Balance`](objects.md#balance) object.

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/sys/balance"
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/sys/balance",
        headers={"x-access-key": "YOUR_TOKEN"},
        timeout=30,
    )
    response.raise_for_status()
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/sys/balance",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/System/balance_sys_balance_get){ .explorer-link target=_blank rel=noopener }

<details data-search-exclude>
<summary>Example response</summary>

```json
{
  "requests": 1992006,
  "rate": 15,
  "currency": "USD",
  "amount": 916.3235
}
```

</details>

---

New to HikerAPI? [Get an API key](https://hikerapi.com/p/7it8oc2i?utm_source=docs&utm_medium=cta&utm_content=api-system){ target=_blank } with 100 free requests.
