---
title: "Locations endpoints (REST v2)"
description: "Search map places by text, optionally near a point."
---

# Locations endpoints (REST v2)

Search map places by text, optionally near a point.

Every endpoint is a `GET` request with your key in the `x-access-key` header ([Authentication](../../getting-started/authentication.md)) and answers with JSON. Errors are listed in [Response codes](../response-codes.md).

| Endpoint | What it does |
|----------|--------------|
| [`/v2/location/search`](#get-v2locationsearch) | Search places by name |

## <span class="http-method">GET</span> `/v2/location/search` { #get-v2locationsearch .endpoint data-toc-label="/v2/location/search" }

Search places by name.

Return one response of map place suggestions, excluding hashtags.

Instagram may recommend places even when the query has no exact match.
No coordinates are supplied unless explicitly provided. Missing location
fields are not filled. Serving-account saved-place state is excluded.
has_more is upstream metadata (null if absent); continuation is not yet
supported. This response is not a complete or exhaustive list of places.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `query` | string | Yes | Text to search; suggestions may not match exactly |
| `lat` | number | No | Optional device latitude; supply with lng |
| `lng` | number | No | Optional device longitude; supply with lat |
| `map_center_lat` | number | No | Optional map center latitude; supply with map_center_lng |
| `map_center_lng` | number | No | Optional map center longitude; supply with map_center_lat |
| `safe_int` | boolean | No | Convert all big integers to strings |

**Returns** a JSON object as Instagram returns it. It has no fixed schema, see the example.

=== "curl"

    ```bash
    curl -H "x-access-key: YOUR_TOKEN" \
      "https://api.hikerapi.com/v2/location/search?query=Louvre"
    ```

=== "Python requests"

    ```python
    import requests

    response = requests.get(
        "https://api.hikerapi.com/v2/location/search",
        headers={"x-access-key": "YOUR_TOKEN"},
        params={"query": "Louvre"},
        timeout=30,
    )
    response.raise_for_status()
    print(response.json())
    ```

=== "JavaScript"

    ```javascript
    const response = await fetch(
      "https://api.hikerapi.com/v2/location/search?query=Louvre",
      { headers: { "x-access-key": "YOUR_TOKEN" } }
    );
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    ```

[Try it in the API explorer](https://api.hikerapi.com/docs#/Location/location_search_map_v2_location_search_get){ .explorer-link target=_blank rel=noopener }

<details data-search-exclude>
<summary>Example response</summary>

```json
{
  "places": [
    {
      "title": "Louvre Abu Dhabi",
      "subtitle": "Saadiyat Cultural District, Saadiyat Island - Abu Dhabi - United Arab Emirates",
      "location": {
        "name": "Louvre Abu Dhabi",
        "address": "Saadiyat Cultural District, Saadiyat Island - Abu Dhabi - United Arab Emirates",
        "city": "",
        "pk": 384454378305606,
        "short_name": "Louvre Abu Dhabi",
        "facebook_places_id": 384454378305606,
        "external_source": "facebook_places",
        "lng": 54.398267269135,
        "lat": 24.533479128424
      }
    },
    {
      "title": "Musée du Louvre",
      "subtitle": "Musée du Louvre",
      "location": {
        "name": "Musée du Louvre",
        "address": "Musée du Louvre",
        "city": "",
        "pk": 23680604925,
        "short_name": "Musée du Louvre",
        "facebook_places_id": 23680604925,
        "external_source": "facebook_places",
        "lng": 2.34106,
        "lat": 48.86104
      }
    },
    {
      "title": "Carrousel Du Louvre",
      "subtitle": "99 Rue De Rivoli",
      "location": {
        "name": "Carrousel Du Louvre",
        "address": "99 Rue De Rivoli",
        "city": "",
        "pk": 213738477,
        "short_name": "Carrousel Du Louvre",
        "facebook_places_id": 116420388453953,
        "external_source": "facebook_places",
        "lng": 2.3347154888324,
        "lat": 48.86265518535
      }
    }
  ],
  "has_more": false
}
```

</details>

---

New to HikerAPI? [Get an API key](https://hikerapi.com/p/7it8oc2i?utm_source=docs&utm_medium=cta&utm_content=api-v2-locations){ target=_blank } with 100 free requests.
