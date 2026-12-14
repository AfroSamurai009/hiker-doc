---
hide:
  - navigation
  - toc
---

# Instagram Data API for Developers

Access public Instagram profiles, posts, stories, reels, comments, followers, hashtags, and locations through one developer-friendly REST API.

<div class="grid cards" markdown>

-   :material-rocket-launch:{ .lg .middle } **Quick Start**

    ---

    Make your first API request in 5 minutes

    [:octicons-arrow-right-24: Get started](getting-started/quick-start.md)

-   :material-api:{ .lg .middle } **API Reference**

    ---

    {{ endpoint_count }} endpoints — REST v1, v2, and GraphQL

    [:octicons-arrow-right-24: Explore endpoints](api-reference/v1/index.md)

-   :material-language-python:{ .lg .middle } **SDKs**

    ---

    Official clients for Python and JavaScript, ready-made examples for Go and PHP

    [:octicons-arrow-right-24: View SDKs](sdk/python.md)

</div>

## Why HikerAPI?

<div class="grid cards stats" markdown>

-   **10,000+**{ .stat-number }

    developers worldwide

-   **{{ endpoint_count }}**{ .stat-number }

    API endpoints

-   **10M+**{ .stat-number }

    requests per day

-   **$0.0006**{ .stat-number }

    per request

</div>

## See it in action

```bash
curl -H "x-access-key: YOUR_TOKEN" \
  "https://api.hikerapi.com/v1/user/by/username?username=cristiano"
```

```json
{"pk": 173560420, "username": "cristiano", "full_name": "Cristiano Ronaldo",
 "is_verified": true, "follower_count": 679338327, ...}
```

<small>Don't have a token yet? [Get 100 free requests →](https://hikerapi.com/p/7it8oc2i?utm_source=docs&utm_medium=cta&utm_content=home-snippet){ target=_blank }</small>

---

<div class="cta-box" markdown>

**Ready to start?** Get 100 free requests after signup — no credit card required.

[Start Free Trial](https://hikerapi.com/p/7it8oc2i?utm_source=docs&utm_medium=cta&utm_content=home-cta){ .md-button .md-button--primary target=_blank }
[View API Reference](api-reference/v1/index.md){ .md-button }

</div>
