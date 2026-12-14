# Contributing to HikerAPI Documentation

## Local Development

```bash
# Install dependencies
uv pip install mkdocs-material neoteroi-mkdocs

# Start dev server
.venv/bin/mkdocs serve -a localhost:8002

# Build (check for errors)
.venv/bin/mkdocs build --strict

# Check canonical links and sitemap (run after touching site_url or RTD domains)
uvx --with mkdocs-material python scripts/check_canonical.py
```

`site_url` in `mkdocs.yml` comes from `READTHEDOCS_CANONICAL_URL`, which Read the Docs
sets on every build. Locally it falls back to `https://hiker-doc.readthedocs.io/en/latest/`,
so the dev server serves the site under `/en/latest/` (the same path as on RTD).

## Updating API endpoints (OpenAPI spec changed)

When new endpoints are added or existing ones change:

```bash
# 1. Download fresh spec (2-space indent, as in the repo — keeps the diff readable)
curl -s https://api.hikerapi.com/openapi.json | python3 -m json.tool --indent 2 > docs/openapi.json

# 2. Regenerate per-resource spec files
python3 scripts/split_openapi.py

# 3. New endpoint? Add its example params to scripts/test_data.py,
#    then cache a real response for it (docs/examples/ is not committed)
uvx --with httpx python scripts/fetch_responses.py --token YOUR_TOKEN --missing

# 4. Regenerate the reference pages and the v1/v2 overview tables.
#    Stops with an error when an endpoint has no page: add its prefix to
#    RESOURCES in scripts/generate_docs.py and the new page to nav in mkdocs.yml
uvx --with hikerapi python scripts/generate_docs.py

# 5. Verify: examples call real SDK methods and live endpoints, build is clean
uvx --with hikerapi python scripts/check_examples.py
.venv/bin/mkdocs build --strict

# 6. Commit + push
git add docs/openapi.json docs/openapi/ docs/api-reference/
git commit -m "docs: update API spec"
git push
```

RTD rebuilds automatically on push to master.

## Updating content (text, examples, CTA)

Edit the `.md` file directly, commit, push. RTD rebuilds automatically.

Pages under `docs/api-reference/` (except `response-codes.md`) are generated —
change `scripts/generate_docs.py` instead. After touching code examples run
`uvx --with hikerapi python scripts/check_examples.py`: it fails when an example
calls an SDK method that does not exist or an endpoint that has been retired.

## File structure

```
mkdocs.yml                    # MkDocs config (theme, nav, plugins)
.readthedocs.yaml             # RTD build config
docs/
  index.md                    # Home page
  openapi.json                # Full OpenAPI spec (source of truth)
  openapi/                    # Split specs per resource (auto-generated)
    v1-user.json
    v1-media.json
    ...
  api-reference/
    v1/                       # REST v1 pages per resource
    v2/                       # REST v2 pages per resource
    gql/                      # GraphQL pages
    response-codes.md
  getting-started/
  sdk/
  guides/
  support/
  overrides/                  # Material theme overrides (announcement bar, CSS)
scripts/
  split_openapi.py            # Splits openapi.json into per-resource files
  fetch_responses.py          # Caches real API responses for the examples
  generate_docs.py            # Generates the reference pages and overview tables
  check_examples.py           # Checks SDK methods and endpoints used in examples
  endpoint_count_hook.py      # Build hook: {{ endpoint_count }} = live endpoints
```

## Promo links

All links to hikerapi.com use promo code `7it8oc2i` with UTM tracking:

```
https://hikerapi.com/p/7it8oc2i?utm_source=docs&utm_medium=cta&utm_content=<placement>
```

See `pm-sync.md` Task 23 for the full UTM content mapping.

## Dependencies (for RTD)

Listed in `docs/requirements.txt`:
- `mkdocs-material` — theme
- `neoteroi-mkdocs` — OpenAPI renderer (replaces Swagger UI)
