---
title: "Stories endpoints (REST v2)"
description: "Get a single story by ID or URL."
---

# Stories endpoints (REST v2)

Get a single story by ID or URL.

Every endpoint is a `GET` request with your key in the `x-access-key` header ([Authentication](../../getting-started/authentication.md)) and answers with JSON. Errors are listed in [Response codes](../response-codes.md).

| Endpoint | What it does |
|----------|--------------|
| [`/v2/story/by/url`](#get-v2storybyurl) | Story by URL, as Instagram's full JSON |
| [`/v2/story/by/id`](#get-v2storybyid) | Story by ID, as Instagram's full JSON |

## <span class="http-method">GET</span> `/v2/story/by/url` { #get-v2storybyurl .endpoint data-toc-label="/v2/story/by/url" }

Story by URL, as Instagram's full JSON.

Attention! To work with /s/ links, call [`/v1/share/by/url`](../v1/search.md#get-v1sharebyurl) first

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `url` | string | Yes | URL of the story |
| `safe_int` | boolean | No | Convert all big integers to strings |

**Returns** a JSON object as Instagram returns it. It has no fixed schema, see the example.

=== "curl"

    ```bash
    curl -G -H "x-access-key: YOUR_TOKEN" \
      --data-urlencode "url=https://www.instagram.com/stories/natgeo/3776832898280228145/" \
      "https://api.hikerapi.com/v2/story/by/url"
    ```

=== "Python SDK"

    ```python
    from hikerapi import Client

    cl = Client(token="YOUR_TOKEN")
    result = cl.story_by_url_v2(url="https://www.instagram.com/stories/natgeo/3776832898280228145/")
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/v2/story/by/url",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"url": "https://www.instagram.com/stories/natgeo/3776832898280228145/"},
        timeout=30,
    )
    response.raise_for_status()
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const query = new URLSearchParams({ url: "https://www.instagram.com/stories/natgeo/3776832898280228145/" });
    const response = await fetch(
      `https://api.hikerapi.com/v2/story/by/url?${query}`,
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/Stories/story_by_url_v2_story_by_url_get){ .explorer-link target=_blank rel=noopener }

## <span class="http-method">GET</span> `/v2/story/by/id` { #get-v2storybyid .endpoint data-toc-label="/v2/story/by/id" }

Story by ID, as Instagram's full JSON.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `id` | string | Yes | Story ID (`pk`) |
| `safe_int` | boolean | No | Convert all big integers to strings |

**Returns** a JSON object as Instagram returns it. It has no fixed schema, see the example.

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/v2/story/by/id?id=3776832898280228145"
    ```

=== "Python SDK"

    ```python
    from hikerapi import Client

    cl = Client(token="YOUR_TOKEN")
    result = cl.story_by_id_v2(id="3776832898280228145")
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/v2/story/by/id",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"id": "3776832898280228145"},
        timeout=30,
    )
    response.raise_for_status()
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/v2/story/by/id?id=3776832898280228145",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/Stories/story_by_id_v2_story_by_id_get){ .explorer-link target=_blank rel=noopener }

---

New to HikerAPI? [Get an API key](https://hikerapi.com/p/7it8oc2i?utm_source=docs&utm_medium=cta&utm_content=api-v2-stories){ target=_blank } with 100 free requests.
