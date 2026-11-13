# Hashtag Endpoints

Get hashtag info and media.

!!! info "Authentication & errors"
    All endpoints require `x-access-key` header. See [Authentication](../../getting-started/authentication.md). Error responses: [Response Codes](../response-codes.md).

**Endpoints:** [`/v2/hashtag/by/name`](#get-v2hashtagbyname)

---

### GET /v2/hashtag/by/name

Get hashtag object by name. Returns a Hashtag object.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `name` | string | Yes | Name |
| `safe_int` | boolean | No | Convert all big integers to strings |

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/v2/hashtag/by/name?name=love"
    ```

=== "Python"

    ```python
    from hikerapi import Client

    cl = Client(token="YOUR_TOKEN")
    result = cl.hashtag_by_name_v2(name="love")
    ```

=== "Python (requests)"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/v2/hashtag/by/name",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"name": "love"},
    )
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/v2/hashtag/by/name?name=love",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    const data = await response.json();
    ```

<details>
<summary>Example response</summary>

```json
{
  "id": "17843826142012701",
  "name": "love",
  "media_count": 2147483647,
  "allow_muting_story": true,
  "subtitle": null,
  "follow_button_text": null,
  "show_follow_drop_down": false,
  "formatted_media_count": "2.1B",
  "is_trending": false,
  "hide_use_hashtag_button": false,
  "status": "ok",
  "allow_following": false,
  "profile_pic_url": null
}
```

</details>

---

## Deprecated endpoints

These endpoints are deprecated — use the recommended alternatives. Retired ones respond with **410 Gone** and are never charged (see [Response Codes](../response-codes.md)); the rest still work but will be removed in a future version.

### ~~GET /v2/hashtag/medias/clips~~

!!! warning
    Gone: use /g2/hashtag/medias (reels and posts)

### ~~GET /v2/hashtag/medias/recent~~

!!! warning
    Gone: Instagram closed the recent tab, no replacement

### ~~GET /v2/hashtag/medias/top~~

!!! warning
    Gone: use /g2/hashtag/medias

---

**Ready to integrate?** First 100 requests free — [Get your API key →](https://hikerapi.com/p/7it8oc2i?utm_source=docs&utm_medium=cta&utm_content=api-v2-hashtags){ target=_blank }
