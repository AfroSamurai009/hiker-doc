#!/usr/bin/env python3
"""Generate the API reference from docs/openapi.json.

Reads the OpenAPI spec as the API publishes it, the SDK signatures from the
installed ``hikerapi`` package, example parameters from ``test_data.py`` and
cached real responses from ``docs/examples/``. Writes

* one page per resource under ``docs/api-reference/`` (``RESOURCES``),
* ``docs/api-reference/objects.md`` with the typed response objects,
* the generated tables of the overview pages and guides (``_update_tables``).

Every generated file is committed; ReadTheDocs only runs ``mkdocs build``.

Usage:
    uvx --with hikerapi python scripts/generate_docs.py
"""

import inspect
import json
import re
import sys
from pathlib import Path
from urllib.parse import quote

# Add scripts dir to path so we can import test_data
SCRIPTS_DIR = Path(__file__).parent
sys.path.insert(0, str(SCRIPTS_DIR))

from summaries import SUMMARIES  # noqa: E402
from test_data import ENDPOINT_PARAMS, SDK_METHODS  # noqa: E402

DOCS_DIR = Path(__file__).resolve().parent.parent / "docs"
SPEC_FILE = DOCS_DIR / "openapi.json"
EXAMPLES_DIR = DOCS_DIR / "examples"
API_REF_DIR = DOCS_DIR / "api-reference"
OBJECTS_FILE = API_REF_DIR / "objects.md"

API_BASE = "https://api.hikerapi.com"
EXPLORER = f"{API_BASE}/docs"
SIGNUP = "https://hikerapi.com/p/7it8oc2i?utm_source=docs&utm_medium=cta"

# ── Pages ────────────────────────────────────────────────────────
# One entry per reference page. A path belongs to the first page whose
# prefixes match it (and whose excludes do not), so the order matters where
# prefixes overlap. File names are public URLs: do not rename them.

FAMILY_LABELS = {
    "v1": "REST v1",
    "v2": "REST v2",
    "gql": "GraphQL",
    "system": "System",
}

RESOURCES = {
    "v1/user": {
        "name": "User",
        "prefixes": ["/v1/user/"],
        "excludes": ["/v1/user/stories", "/v1/user/highlights"],
        "summary": "Profiles, followers, following",
        "description": (
            "Look up an Instagram profile by username, ID or URL, page "
            "through followers and following, get pinned and tagged posts."
        ),
    },
    "v1/media": {
        "name": "Media",
        "prefixes": ["/v1/media/"],
        "summary": "Posts, reels, likers, comments",
        "description": (
            "Get a post or reel by ID, shortcode or URL, its likers, comments "
            "and author, and convert between media IDs and shortcodes."
        ),
    },
    "v1/stories": {
        "name": "Stories",
        "prefixes": ["/v1/story/", "/v1/user/stories"],
        "summary": "User stories",
        "description": (
            "Get the active stories of a user, a single story by ID or URL, "
            "and direct download links for story files."
        ),
    },
    "v1/highlights": {
        "name": "Highlights",
        "prefixes": ["/v1/highlight/", "/v1/user/highlights"],
        "summary": "Story highlights",
        "description": (
            "List the story highlights of a user and get one highlight by URL."
        ),
    },
    "v1/hashtags": {
        "name": "Hashtags",
        "prefixes": ["/v1/hashtag/"],
        "summary": "Hashtag info",
        "description": "Get a hashtag by name: its ID and media count.",
    },
    "v1/locations": {
        "name": "Locations",
        "prefixes": ["/v1/location/"],
        "summary": "Location info and media",
        "description": (
            "Find places by coordinates, get a place by ID and page through "
            "its top and recent posts."
        ),
    },
    "v1/shop": {
        "name": "Shop",
        "prefixes": ["/v1/shop/"],
        "summary": "Seller info, collections, products",
        "description": (
            "Instagram Shop data: seller details, storefront collections and "
            "the products of a collection."
        ),
    },
    "v1/search": {
        "name": "Search",
        "prefixes": ["/v1/search/", "/v1/fbsearch/", "/v1/share/"],
        "summary": "Search users, hashtags, music; resolve share links",
        "description": (
            "Search users, hashtags and music, and resolve Instagram share "
            "links to the story, highlight or reel behind them."
        ),
    },
    "v2/user": {
        "name": "User",
        "prefixes": ["/v2/user/", "/a2/user", "/v2/userstream/"],
        "summary": "Profiles, following, stories, highlights",
        "description": (
            "Profiles by username or ID as Instagram returns them, following "
            "lists, reels, tagged posts, stories and highlights of a user."
        ),
    },
    "v2/media": {
        "name": "Media",
        "prefixes": ["/v2/media/", "/v3/media/"],
        "summary": "Posts, reels, likers, comments",
        "description": (
            "Get a post or reel by ID, shortcode or URL, its comments, "
            "replies and likers in Instagram's own JSON."
        ),
    },
    "v2/stories": {
        "name": "Stories",
        "prefixes": ["/v2/story/"],
        "summary": "Single stories",
        "description": "Get a single story by ID or URL.",
    },
    "v2/highlights": {
        "name": "Highlights",
        "prefixes": ["/v2/highlight/"],
        "summary": "Story highlights",
        "description": "Get a story highlight with its items by ID.",
    },
    "v2/hashtags": {
        "name": "Hashtags",
        "prefixes": ["/v2/hashtag/"],
        "summary": "Hashtag info",
        "description": "Get a hashtag by name as Instagram returns it.",
    },
    "v2/locations": {
        "name": "Locations",
        "prefixes": ["/v2/location/"],
        "summary": "Place search by text",
        "description": "Search map places by text, optionally near a point.",
    },
    "v2/search": {
        "name": "Search",
        "prefixes": ["/v2/search/", "/v2/fbsearch/", "/v3/fbsearch/"],
        "summary": "Search accounts, hashtags, music",
        "description": "Search accounts, hashtags and music.",
    },
    "v2/track": {
        "name": "Track",
        "title": "Audio track endpoints",
        "prefixes": ["/v2/track/"],
        "summary": "Audio tracks and music",
        "description": (
            "Get an audio track by ID or canonical ID and the reels that use it."
        ),
        # /v3/ endpoints used to live on this page: keep their anchors alive
        "moved": {"/v3/media/": "v2/media", "/v3/fbsearch/": "v2/search"},
    },
    "gql": {
        "name": "GraphQL",
        "title": "GraphQL endpoints",
        "file": "gql/index.md",
        "prefixes": ["/gql/", "/g1/", "/g2/"],
        "summary": "Instagram's GraphQL data over plain GET requests",
        "description": (
            "Endpoints backed by Instagram's GraphQL API: profiles, posts, "
            "reels, followers, comments, stories, hashtags and locations. "
            "You call them with plain GET requests, not GraphQL queries."
        ),
    },
    "system": {
        "name": "System",
        "title": "System endpoints",
        "file": "system.md",
        "prefixes": ["/sys/"],
        "summary": "Account balance and rate limit",
        "description": (
            "Check how many requests are left on your account and what your "
            "rate limit is. Free of charge."
        ),
    },
}

# ── Generated tables in hand-written pages ──────────────────────
# Each is the Markdown table that starts with the given header line.

OVERVIEW_HEADER = "| Resource | Description | Endpoints |"
FAMILY_HEADER = "| API | Pages | Live endpoints |"
PAGINATION_HEADER = "| Endpoint | Cursor parameter | Next cursor |"
COSTS_HEADER = "| Endpoint | Requests per call | With `force=true` |"

OVERVIEW_FILES = {
    "v1": API_REF_DIR / "v1" / "index.md",
    "v2": API_REF_DIR / "v2" / "index.md",
}
REFERENCE_INDEX = API_REF_DIR / "index.md"
PAGINATION_GUIDE = DOCS_DIR / "guides" / "pagination.md"
COSTS_GUIDE = DOCS_DIR / "guides" / "request-costs.md"

# Costs the spec does not carry in x-reqs-cost yet. Each was read from the
# x-hiker-info response header of a live call on 2026-12-14.
EXTRA_COSTS = {
    "/v1/user/search/followers": 2,
    "/v1/user/search/following": 2,
    "/a2/user": 2,
    "/v2/user/explore/businesses/by/id": 2,
    "/g2/user/followers/search": 2,
    "/g2/user/following/search": 2,
}

# Where the next cursor is, for endpoints whose answer is Instagram's own
# JSON and gives no hint in the schema. Each was checked on a live response
# on 2026-12-14, except the replies cursor, which comes from the API tests.
FLAT = "of the response when you pass `flat=true`"
NEXT_CURSOR = {
    "/gql/topsearch": f"`end_cursor` {FLAT}",
    "/gql/user/medias": f"`profile_grid_items_cursor` {FLAT}",
    "/gql/user/clips": f"`max_id` {FLAT}",
    "/gql/user/reposts": f"`max_id` {FLAT}",
    "/v2/media/comments/replies": "`next_min_child_cursor` of the response",
    "/v1/media/comments/chunk": "the second item of the response array",
}

# ── Parameters ───────────────────────────────────────────────────

CURSOR_PARAMS = {
    "end_cursor",
    "max_id",
    "min_id",
    "page_id",
    "page_token",
    "next_page_id",
    "next_max_id",
    "reels_max_id",
    "repost_next_max_id",
    "profile_grid_items_cursor",
    "cursor",
}

# What an `id` or `url` parameter refers to, by the first matching path part.
ID_SUBJECTS = [
    ("/media/", "Media ID (`pk`), for example `3776832898280228145`"),
    ("/story/", "Story ID (`pk`)"),
    ("/highlight/", "Highlight ID (`pk`), digits only"),
    ("/location/", "Location ID (`pk`), for example `213131048`"),
    ("/user", "User ID (`pk`), for example `787132`"),
]
URL_SUBJECTS = [
    (
        "/story/download/by/url",
        "Direct link to the file: `video_url` or `thumbnail_url` of a story "
        "object. A link to the story page is refused",
    ),
    ("/share/", "Instagram share link"),
    ("/media/", "URL of the post or reel"),
    ("/story/", "URL of the story"),
    ("/highlight/", "URL of the highlight"),
    ("/user/", "URL of the profile"),
]

# Fallbacks for parameters the spec leaves with a bare title ("Id", "Url").
# Only meanings that hold on every endpoint using the name are listed.
PARAM_HINTS = {
    "user_id": "User ID (`pk`), for example `787132`",
    "username": "Username without the `@`",
    "media_id": "Media ID (`pk`), for example `3776832898280228145`",
    "media_ids": "Media IDs (`pk`). Repeat the parameter to pass several",
    "pk": "Media ID (`pk`), for example `3776832898280228145`",
    "comment_id": "Comment ID (`pk`)",
    "location_pk": "Location ID (`pk`), for example `213131048`",
    "location_id": "Location ID (`pk`), for example `213131048`",
    "track_id": "Audio track ID",
    "name": "Hashtag without the `#`",
    "query": "Text to search for",
    "amount": "Maximum number of items to return",
    "lat": "Latitude in decimal degrees",
    "lng": "Longitude in decimal degrees",
    "flat": "Return the items as one flat list",
    "sort_by_views": "`true` to get the most viewed reels first",
    "can_support_threading": (
        "Instagram's comment threading flag, passed on as is. Usually left out"
    ),
    "comment": "Comment text to check",
    "canonical_id": "Canonical ID of the audio track",
    "expand_suggestion": "`true` for a more detailed response",
    "encoded_collection_id": (
        "Collection ID from `collections[]` of `/v1/shop/storefront`"
    ),
}
CURSOR_HINT = "Cursor from the previous answer. Leave it out for the first page"

# Endpoints that answer with the file itself instead of JSON. Checked on live
# calls 15.12.2026: a photo story comes as image/jpeg, each call is 1 request.
FILE_ENDPOINTS = {
    "/v1/story/download",
    "/v1/story/download/by/story/url",
    "/v1/story/download/by/url",
}
FILE_RETURNS = (
    "the file itself, not JSON: `image/jpeg` for a photo story, a video "
    "file for a video story. The `Content-Type` header says which."
)
FILE_NAME = "story_file"

MAX_EXAMPLE_LINES = 120
MAX_STRING = 120


# ── Helpers ──────────────────────────────────────────────────────


def _load_sdk_signatures():
    """Load SDK method signatures from the installed hikerapi package."""
    from hikerapi import Client

    sigs = {}
    for endpoint_path, method_name in SDK_METHODS.items():
        method = getattr(Client, method_name, None)
        if method is None:
            continue
        sig = inspect.signature(method)
        # Collect param names, skipping 'self'
        params = []
        for name, param in sig.parameters.items():
            if name == "self":
                continue
            params.append((name, param.default is inspect.Parameter.empty))
        sigs[endpoint_path] = {
            "method_name": method_name,
            "params": params,
        }
    return sigs


def _path_to_anchor(path):
    """Convert /v1/user/by/username -> get-v1userbyusername."""
    slug = path.lstrip("/").replace("/", "")
    return f"get-{slug}"


def _path_to_example_file(path):
    """Convert /v1/user/by/id -> v1-user-by-id.json."""
    return path.lstrip("/").replace("/", "-") + ".json"


def _page_file(resource_key):
    """Path of a reference page relative to docs/api-reference/."""
    return RESOURCES[resource_key].get("file", f"{resource_key}.md")


def _family(resource_key):
    return resource_key.split("/")[0]


def _page_title(resource_key):
    res = RESOURCES[resource_key]
    if "title" in res:
        title = res["title"]
    else:
        title = f"{res['name']} endpoints"
    if _family(resource_key) in ("v1", "v2"):
        title += f" ({FAMILY_LABELS[_family(resource_key)]})"
    return title


def _rel_link(from_file, to_file):
    """Relative link between two files under docs/api-reference/."""
    from_parts = from_file.split("/")[:-1]
    to_parts = to_file.split("/")
    while from_parts and to_parts and from_parts[0] == to_parts[0]:
        from_parts.pop(0)
        to_parts.pop(0)
    return "/".join([".."] * len(from_parts) + to_parts)


def _docs_link(from_file, target):
    """Relative link from a reference page to a file under docs/."""
    depth = len(from_file.split("/"))
    return "../" * depth + target


def _operation(spec, path):
    return spec["paths"][path].get("get", {})


def _is_deprecated(spec, path):
    return bool(_operation(spec, path).get("deprecated"))


def _resource_of(path):
    """Key of the page that documents a path, or None."""
    for resource_key, res in RESOURCES.items():
        if not any(path.startswith(p) for p in res["prefixes"]):
            continue
        if any(path.startswith(e) for e in res.get("excludes", [])):
            continue
        return resource_key
    return None


def _get_endpoints_for_resource(spec, resource_key):
    """Paths of a page in the order of the spec (the API explorer's order)."""
    return [p for p in spec.get("paths", {}) if _resource_of(p) == resource_key]


def _live_endpoints(spec, resource_key):
    return [
        p
        for p in _get_endpoints_for_resource(spec, resource_key)
        if not _is_deprecated(spec, p)
    ]


def _endpoint_link(path, from_file, label=None):
    """Markdown link to the section of an endpoint, from any reference page."""
    target = _page_file(_resource_of(path))
    href = f"#{_path_to_anchor(path)}"
    if target != from_file:
        href = _rel_link(from_file, target) + href
    return f"[`{label or path}`]({href})"


ENDPOINT_PATH = r"/(?:v[123]|a2|g[12]|gql|sys)/[\w/]*\w"


def _linkify_paths(text, spec, from_file, skip=None):
    """Turn endpoint paths mentioned in prose into links to their sections."""

    def replace(match):
        path = match.group(1)
        if path == skip or path not in spec["paths"] or not _resource_of(path):
            return match.group(0)
        return _endpoint_link(path, from_file)

    # `/path` or `GET /path` in backticks, then bare paths that are not part
    # of a URL, a word or a link made by the first pass.
    text = re.sub(rf"`(?:GET )?({ENDPOINT_PATH})`", replace, text)
    return re.sub(rf"(?<![\w./`\[(-])({ENDPOINT_PATH})(?![\w/`\]])", replace, text)


def _get_example_params(path):
    """Get example parameter values from ENDPOINT_PARAMS."""
    return ENDPOINT_PARAMS.get(path, {})


def _load_example(path):
    """Cached real response of an endpoint, or None."""
    example_file = EXAMPLES_DIR / _path_to_example_file(path)
    if not example_file.exists():
        return None
    try:
        return json.loads(example_file.read_text())
    except (json.JSONDecodeError, OSError):
        return None


def _indent(text, prefix="    "):
    """Indent text, but keep empty lines empty (no trailing spaces)."""
    result = []
    for line in text.split("\n"):
        if line.strip():
            result.append(prefix + line)
        else:
            result.append("")
    return result


def _cell(text):
    """Make text safe for a Markdown table cell."""
    return " ".join(str(text).split()).replace("|", "\\|")


def _first_sentence(text):
    """First sentence of a description, without Markdown noise."""
    text = " ".join(text.replace("⚠️", "").split())
    match = re.match(r"(.+?[.!?])(\s|$)", text)
    sentence = match.group(1) if match else text
    return sentence.rstrip(".").strip()


# ── Schemas ──────────────────────────────────────────────────────


def _ref_name(schema):
    ref = schema.get("$ref", "")
    return ref.rsplit("/", 1)[-1] if ref else None


def _schema_type(schema, objects_link=None):
    """Human-readable type of a schema. Objects link to the Objects page."""
    if not schema:
        return "any"
    name = _ref_name(schema)
    if name:
        if objects_link is None:
            return name
        return f"[`{name}`]({objects_link}#{name.lower()})"
    if "anyOf" in schema:
        parts = []
        for option in schema["anyOf"]:
            label = _schema_type(option, objects_link)
            if label not in parts:
                parts.append(label)
        if "null" in parts:
            parts.remove("null")
            parts.append("null")
        return " or ".join(parts)
    kind = schema.get("type")
    if kind == "array":
        if "prefixItems" in schema:
            inner = ", ".join(
                _schema_type(item, objects_link) for item in schema["prefixItems"]
            )
            return f"array [{inner}]"
        items = schema.get("items")
        if items:
            return f"array of {_schema_type(items, objects_link)}"
        return "array"
    if kind == "string" and schema.get("format"):
        return f"string ({schema['format']})"
    return kind or "any"


def _response_schema(operation):
    return (
        operation.get("responses", {})
        .get("200", {})
        .get("content", {})
        .get("application/json", {})
        .get("schema", {})
    )


def _is_item_cursor_pair(schema):
    """A `[items, cursor]` response of the chunk endpoints."""
    items = schema.get("prefixItems") or []
    return (
        schema.get("type") == "array"
        and len(items) == 2
        and items[0].get("type") == "array"
    )


def _returns(operation, objects_link):
    """One sentence about the 200 response, from its schema."""
    schema = _response_schema(operation)
    if not schema:
        return None
    name = _ref_name(schema)
    if name == "PageResponse":
        return (
            "an object with Instagram's JSON in `response` and the cursor "
            f"for the next page in `next_page_id` "
            f"([`PageResponse`]({objects_link}#pageresponse))."
        )
    if name:
        return f"a [`{name}`]({objects_link}#{name.lower()}) object."
    if _is_item_cursor_pair(schema):
        first, second = schema["prefixItems"]
        inner = _schema_type(first.get("items") or {}, objects_link)
        what = "items" if inner == "any" else f"{inner} objects"
        cursor = _schema_type(second, objects_link)
        return (
            f"an array of two items: the list of {what}, then the cursor "
            f"for the next page ({cursor})."
        )
    kind = schema.get("type")
    if kind == "array":
        items = schema.get("items") or {}
        if _ref_name(items):
            return f"an array of {_schema_type(items, objects_link)} objects."
        return "a JSON array. Its items have no fixed schema, see the example."
    if kind == "object":
        return (
            "a JSON object as Instagram returns it. "
            "It has no fixed schema, see the example."
        )
    if kind in ("string", "integer", "number", "boolean"):
        article = "an" if kind == "integer" else "a"
        return f"{article} {kind}."
    return None


# ── Parameters ───────────────────────────────────────────────────


def _query_params(operation):
    return [p for p in operation.get("parameters", []) if p.get("in") == "query"]


def _cursor_params(operation):
    """Optional parameters that carry a pagination cursor."""
    return [
        p["name"]
        for p in _query_params(operation)
        if p["name"] in CURSOR_PARAMS and not p.get("required")
    ]


def _param_hint(name, path):
    """Description for a parameter the spec only gives a title for."""
    if name == "id":
        subjects = ID_SUBJECTS
    elif name == "url":
        subjects = URL_SUBJECTS
    elif name == "code":
        if "/share/" in path:
            return "Code of the share link: the part after `/s/`"
        return "Shortcode: the part of a post URL after `/p/` or `/reel/`"
    elif name in PARAM_HINTS:
        return PARAM_HINTS[name]
    else:
        return CURSOR_HINT if name in CURSOR_PARAMS else None
    for part, hint in subjects:
        if part in path:
            return hint
    return None


def _param_description(param, path):
    schema = param.get("schema", {})
    name = param.get("name", "")
    text = param.get("description") or schema.get("description") or ""
    if not text:
        text = _param_hint(name, path) or schema.get("title", "")
    text = " ".join(text.split())
    default = schema.get("default")
    if default not in (None, "", [], {}) and "default" not in text.lower():
        shown = json.dumps(default)
        sep = "" if not text or text.endswith(".") else "."
        text = f"{text}{sep} Default: `{shown}`".strip()
    return text


def _params_table(operation, path):
    params = _query_params(operation)
    if not params:
        return []
    lines = [
        "| Parameter | Type | Required | Description |",
        "|-----------|------|----------|-------------|",
    ]
    for param in params:
        name = param.get("name", "")
        kind = _schema_type(param.get("schema", {})).replace(" or null", "")
        required = "Yes" if param.get("required") else "No"
        description = _cell(_param_description(param, path))
        lines.append(f"| `{name}` | {kind} | {required} | {description} |")
    lines.append("")
    return lines


# ── Pagination ───────────────────────────────────────────────────


def _find_key(data, names, depth=0, trail=""):
    """JSON path of the first key from `names` found in an example."""
    if depth > 3 or not isinstance(data, dict):
        return None
    for key in data:
        if key in names:
            return f"{trail}{key}"
    for key, value in data.items():
        found = _find_key(value, names, depth + 1, f"{trail}{key}.")
        if found:
            return found
    return None


def _next_cursor(operation, example, path=None):
    """Where the cursor for the next page is, as (cursor_param, source)."""
    cursors = _cursor_params(operation)
    if not cursors:
        return None
    if path in NEXT_CURSOR:
        return cursors[0], NEXT_CURSOR[path]
    schema = _response_schema(operation)
    if isinstance(example, dict) and "next_page_id" in example:
        for name in ("page_id", "next_page_id"):
            if name in cursors:
                return name, "`next_page_id` of the response"
    if _ref_name(schema) == "PageResponse":
        for name in ("page_id", "next_page_id"):
            if name in cursors:
                return name, "`next_page_id` of the response"
    pair = isinstance(example, list) and len(example) == 2
    if _is_item_cursor_pair(schema) or (pair and isinstance(example[0], list)):
        return cursors[0], "the second item of the response array"
    for name in cursors:
        found = _find_key(example, {name, f"next_{name}"})
        if found:
            return name, f"`{found}` of the response"
    return cursors[0], None


def _pagination_note(operation, example, path):
    found = _next_cursor(operation, example, path)
    if not found:
        return None
    param, source = found
    if source:
        return (
            f"**Pagination:** the cursor of the next page is {source}. "
            f"Pass it as `{param}`. An empty value means it was the last page."
        )
    return (
        f"**Pagination:** `{param}` takes the cursor returned by the "
        "previous call, see the example response."
    )


# ── Code examples ────────────────────────────────────────────────


def _query_value(value):
    """A parameter value the way it goes into a URL."""
    if isinstance(value, bool):
        return "true" if value else "false"
    return str(value)


def _needs_encoding(params):
    values = [_query_value(v) for v in params.values()]
    return any(quote(v, safe="-") != v for v in values)


def _query_string(params):
    pairs = [(k, quote(_query_value(v), safe="-")) for k, v in params.items()]
    return "&".join(f"{k}={v}" for k, v in pairs)


def _build_curl_example(path, params, cursor_param=None):
    """Build a curl code example."""
    url = f"{API_BASE}{path}"
    save = f"-o {FILE_NAME} " if path in FILE_ENDPOINTS else ""
    if params and _needs_encoding(params):
        lines = [f'curl -G {save}-H "x-access-key: YOUR_TOKEN" \\']
        for key, value in params.items():
            lines.append(f'  --data-urlencode "{key}={_query_value(value)}" \\')
        lines.append(f'  "{url}"')
        line = "\n".join(lines)
    else:
        full_url = f"{url}?{_query_string(params)}" if params else url
        line = f'curl {save}-H "x-access-key: YOUR_TOKEN" \\\n  "{full_url}"'
    if cursor_param:
        line += f"\n# Next page: add {cursor_param}=... from the previous response"
    return line


def _build_python_sdk_example(sdk_info, params, cursor_param=None, to_file=False):
    """Build a Python SDK code example."""
    method_name = sdk_info["method_name"]
    sdk_params = sdk_info["params"]

    # Build kwargs using only required params (matching test_data)
    kwargs_parts = []
    for param_name, is_required in sdk_params:
        if param_name in params:
            val = params[param_name]
            if isinstance(val, str):
                kwargs_parts.append(f'{param_name}="{val}"')
            else:
                kwargs_parts.append(f"{param_name}={val}")

    kwargs_str = ", ".join(kwargs_parts)

    lines = [
        "from hikerapi import Client",
        "",
        'cl = Client(token="YOUR_TOKEN")',
        f"result = cl.{method_name}({kwargs_str})",
    ]
    if to_file:
        lines += [
            "# bytes of the file, or a dict with the error",
            "if isinstance(result, bytes):",
            f'    with open("{FILE_NAME}", "wb") as f:',
            "        f.write(result)",
        ]
    sdk_names = {name for name, _ in sdk_params}
    if cursor_param and cursor_param in sdk_names:
        lines.append(
            f"# Next page: cl.{method_name}(" f'{kwargs_str}, {cursor_param}="...")'
        )
    return "\n".join(lines)


def _python_literal(value):
    return json.dumps(value) if isinstance(value, str) else repr(value)


def _build_requests_example(path, params, cursor_param=None):
    """Build a Python requests code example."""
    url = f"{API_BASE}{path}"

    lines = [
        "import requests",
        "",
        "response = requests.get(",
        f'    "{url}",',
        '    headers={"x-access-key": "YOUR_TOKEN"},',
    ]

    if params:
        parts = [f'"{k}": {_python_literal(v)}' for k, v in params.items()]
        lines.append("    params={" + ", ".join(parts) + "},")

    lines.append("    timeout=30,")
    lines.append(")")
    if cursor_param:
        lines.append(f'# Next page: add "{cursor_param}": "..." to params')
    lines.append("response.raise_for_status()")
    if path in FILE_ENDPOINTS:
        lines.append(f'with open("{FILE_NAME}", "wb") as f:')
        lines.append("    f.write(response.content)")
    else:
        lines.append("print(response.json())")
    return "\n".join(lines)


def _build_js_example(path, params, cursor_param=None):
    """Build a JavaScript fetch code example."""
    url = f"{API_BASE}{path}"
    lines = []
    if params and _needs_encoding(params):
        parts = [f"{k}: {json.dumps(_query_value(v))}" for k, v in params.items()]
        lines.append("const query = new URLSearchParams({ " + ", ".join(parts) + " });")
        target = f"`{url}?${{query}}`"
    else:
        full_url = f"{url}?{_query_string(params)}" if params else url
        target = f'"{full_url}"'

    lines += [
        "const response = await fetch(",
        f"  {target},",
        '  { headers: { "x-access-key": "YOUR_TOKEN" } }',
        ");",
        "if (!response.ok) throw new Error(`HTTP ${response.status}`);",
    ]
    if path in FILE_ENDPOINTS:
        lines.append("const bytes = await response.arrayBuffer(); // the file")
    else:
        lines.append("const data = await response.json();")
    if cursor_param:
        lines.append(f"// Next page: add {cursor_param}=... to the query")
    return "\n".join(lines)


def _code_tabs(path, sdk_info, cursor_param):
    params = _get_example_params(path)
    tabs = [("curl", "bash", _build_curl_example(path, params, cursor_param))]
    if sdk_info:
        tabs.append(
            (
                "Python SDK",
                "python",
                _build_python_sdk_example(
                    sdk_info, params, cursor_param, path in FILE_ENDPOINTS
                ),
            )
        )
    tabs.append(
        (
            "Python requests",
            "python",
            _build_requests_example(path, params, cursor_param),
        )
    )
    tabs.append(
        ("JavaScript", "javascript", _build_js_example(path, params, cursor_param))
    )
    lines = []
    for label, language, code in tabs:
        lines.append(f'=== "{label}"')
        lines.append("")
        lines.append(f"    ```{language}")
        lines.extend(_indent(code))
        lines.append("    ```")
        lines.append("")
    return lines


# ── Example responses ────────────────────────────────────────────


def _abridge(value, max_items):
    """Shorten an example and keep it valid JSON.

    Lists of objects are cut to `max_items`, lists of plain values to five,
    long strings are cut. A short list of mixed values (the `[items, cursor]`
    answer of the chunk endpoints) is kept whole.
    """
    if isinstance(value, dict):
        return {k: _abridge(v, max_items) for k, v in value.items()}
    if isinstance(value, list):
        nested = [isinstance(v, (dict, list)) for v in value]
        if value and all(nested) and all(isinstance(v, dict) for v in value):
            value = value[:max_items]
        elif value and not any(nested):
            value = value[:5]
        return [_abridge(v, max_items) for v in value]
    if isinstance(value, str) and len(value) > MAX_STRING + 20:
        return value[:MAX_STRING] + "…"
    return value


def _example_block(example):
    """Collapsed example response, short enough to read and to load."""
    full = json.dumps(example, indent=2, ensure_ascii=False)
    shown = full
    abridged = False
    for max_items in (2, 1):
        if len(shown.split("\n")) <= MAX_EXAMPLE_LINES:
            break
        shown = json.dumps(_abridge(example, max_items), indent=2, ensure_ascii=False)
        abridged = shown != full
    summary = "Example response"
    if abridged:
        summary += " (abridged: long lists and strings are cut)"
    return [
        "<details data-search-exclude>",
        f"<summary>{summary}</summary>",
        "",
        "```json",
        shown,
        "```",
        "",
        "</details>",
        "",
    ]


# ── Endpoint sections ────────────────────────────────────────────


def _is_auto_summary(operation):
    """FastAPI makes a summary out of the function name when none is given."""
    summary = (operation.get("summary") or "").strip()
    slug = re.sub(r"[^a-z0-9]+", "_", summary.lower()).strip("_")
    return bool(slug) and operation.get("operationId", "").startswith(slug)


def _clean_description(text):
    """Description without the billing line (shown separately as the cost)."""
    lines = [line.rstrip() for line in text.split("\n")]
    lines = [line for line in lines if "Billing:" not in line]
    return "\n".join(lines).strip()


def _prose(operation):
    """Paragraphs of an endpoint: its summary and description, no repeats."""
    description = _clean_description(operation.get("description") or "")
    summary = (operation.get("summary") or "").strip()
    if _is_auto_summary(operation):
        return [description or summary]
    if not description:
        return [summary]

    def norm(text):
        return re.sub(r"\W+", " ", text).strip().lower()

    if norm(description) in norm(summary):
        return [summary]
    if norm(summary) in norm(description):
        return [description]
    return [summary, description]


# Spec texts that only name the endpoint again ("User Stories", "Get media
# object") are dropped where we have our own one-liner. The rule is about
# titles, not about length: a short text that states a fact is kept.
TITLE_VERB = re.compile(r"(?i)^(get|search|returns?|fetch|download|whether)\b")
FACT_WORD = re.compile(
    r"(?i)\b(only|not|omits?|without|exclud\w+|except|includes?)\b|https?://|="
)
# The spec masks instagram.com in its examples: "https://ins...ram.com/p/..."
MASKED_URL = re.compile(r"\w\.\.\.ram\.com")


def _is_bare(paragraph, operation, lead):
    """A spec text that adds nothing to our one-liner."""
    short = len(paragraph.split()) < 10
    if short and MASKED_URL.search(paragraph):
        return True  # an example that cannot be used; the parameters have a real one
    if not short or re.search(ENDPOINT_PATH, paragraph) or "`" in paragraph:
        return False
    if FACT_WORD.search(paragraph):
        return False
    if set(re.findall(r"\d+", paragraph)) - set(re.findall(r"\d+", lead)):
        return False  # a number our one-liner does not carry
    summary = (operation.get("summary") or "").strip()
    is_auto_title = paragraph == summary and _is_auto_summary(operation)
    return is_auto_title or bool(TITLE_VERB.match(paragraph))


def _description(operation, path):
    """Paragraphs of an endpoint: our one-liner, then what the spec adds."""
    lead = SUMMARIES.get(path)
    prose = [p for p in _prose(operation) if p]
    if not lead:
        return prose
    paragraphs = [p.strip() for text in prose for p in re.split(r"\n\s*\n", text)]
    kept = [p for p in paragraphs if p and not _is_bare(p, operation, lead)]
    return [f"{lead}."] + kept


def _cost(operation, path):
    return operation.get("x-reqs-cost") or EXTRA_COSTS.get(path) or 1


def _has_force(operation):
    return any(p["name"] == "force" for p in _query_params(operation))


def _explorer_url(operation):
    """Link that opens the endpoint in the interactive API explorer."""
    tags = [t for t in operation.get("tags", []) if not t.startswith("/")]
    named = [t for t in tags if t != "Top 5"] or tags
    operation_id = operation.get("operationId")
    if not named or not operation_id:
        return EXPLORER
    return f"{EXPLORER}#/{quote(named[0])}/{operation_id}"


def _heading(path, level, deprecated=False):
    anchor = _path_to_anchor(path)
    marks = "#" * level
    label = f'<span class="http-method">GET</span> `{path}`'
    if deprecated:
        label = f"<del>{label}</del>"
    return f'{marks} {label} {{ #{anchor} .endpoint data-toc-label="{path}" }}'


def _generate_endpoint_section(path, spec, sdk_sigs, resource_key):
    """Generate markdown for a single live endpoint."""
    operation = _operation(spec, path)
    page = _page_file(resource_key)
    objects_link = _rel_link(page, "objects.md")
    costs_link = _docs_link(page, "guides/request-costs.md")
    example = _load_example(path)
    lines = [_heading(path, 2), ""]

    for paragraph in _description(operation, path):
        lines.append(_linkify_paths(paragraph, spec, page, skip=path))
        lines.append("")

    cost = _cost(operation, path)
    if cost > 1:
        note = f"**Cost:** {cost} requests per call"
        if _has_force(operation):
            note += f", {cost - 1} with `force=true`"
        lines.append(f"{note}. See [Request costs]({costs_link}).")
        lines.append("")

    lines.extend(_params_table(operation, path))

    pagination = _pagination_note(operation, example, path)
    if pagination:
        lines.append(pagination)
        lines.append("")

    if path in FILE_ENDPOINTS:
        returns = FILE_RETURNS
    else:
        returns = _returns(operation, objects_link)
    if returns:
        lines.append(f"**Returns** {returns}")
        lines.append("")

    cursors = _cursor_params(operation)
    cursor_param = cursors[0] if cursors else None
    lines.extend(_code_tabs(path, sdk_sigs.get(path), cursor_param))

    lines.append(
        f"[Try it in the API explorer]({_explorer_url(operation)})"
        "{ .explorer-link target=_blank rel=noopener }"
    )
    lines.append("")

    if example is not None:
        lines.extend(_example_block(example))

    return "\n".join(lines)


def _index_table(spec, resource_key, live):
    """Compact list of the page's endpoints with what each one does."""
    lines = ["| Endpoint | What it does |", "|----------|--------------|"]
    for path in live:
        text = SUMMARIES.get(path)
        if not text:
            prose = [p for p in _prose(_operation(spec, path)) if p]
            text = _first_sentence(prose[0]) if prose else ""
        link = f"[`{path}`](#{_path_to_anchor(path)})"
        lines.append(f"| {link} | {_cell(text)} |")
    lines.append("")
    return lines


def _front_matter(title, description):
    return [
        "---",
        f"title: {json.dumps(title, ensure_ascii=False)}",
        f"description: {json.dumps(description, ensure_ascii=False)}",
        "---",
        "",
    ]


def _generate_page(resource_key, spec, sdk_sigs):
    """Generate complete markdown for a resource page."""
    res = RESOURCES[resource_key]
    page = _page_file(resource_key)
    title = _page_title(resource_key)
    auth_link = _docs_link(page, "getting-started/authentication.md")
    codes_link = _rel_link(page, "response-codes.md")
    utm_content = "api-" + resource_key.replace("/", "-")

    all_endpoints = _get_endpoints_for_resource(spec, resource_key)
    active = [p for p in all_endpoints if not _is_deprecated(spec, p)]
    deprecated = [p for p in all_endpoints if _is_deprecated(spec, p)]

    lines = _front_matter(title, res["description"])
    lines.append(f"# {title}")
    lines.append("")
    lines.append(res["description"])
    lines.append("")
    answers = "answers with JSON"
    if any(path in FILE_ENDPOINTS for path in active):
        answers += ", except the download endpoints: they answer with the file"
    lines.append(
        "Every endpoint is a `GET` request with your key in the "
        f"`x-access-key` header ([Authentication]({auth_link})) and {answers}. "
        f"Errors are listed in [Response codes]({codes_link})."
    )
    lines.append("")

    if active:
        lines.extend(_index_table(spec, resource_key, active))

    for path in active:
        lines.append(_generate_endpoint_section(path, spec, sdk_sigs, resource_key))

    if deprecated:
        lines.append("## Deprecated endpoints")
        lines.append("")
        lines.append(
            "Use the alternative named for each endpoint. Retired endpoints "
            "answer **410 Gone** and are never charged, see "
            f"[Response codes]({codes_link}). The rest still work and will "
            "be removed in a future version."
        )
        lines.append("")
        for path in deprecated:
            operation = _operation(spec, path)
            # summary has the WARNING text, description is generic
            warn = operation.get("summary", "") or operation.get("description", "")
            # the block is already titled "Warning"
            warn = re.sub(r"^warning[:!]\s*", "", warn, flags=re.IGNORECASE)
            lines.append(_heading(path, 3, deprecated=True))
            lines.append("")
            if warn:
                lines.append("!!! warning")
                lines.append(f"    {_linkify_paths(warn, spec, page, skip=path)}")
                lines.append("")

    moved = [
        (path, target)
        for prefix, target in res.get("moved", {}).items()
        for path in spec["paths"]
        if path.startswith(prefix)
    ]
    if moved:
        lines.append("## Moved endpoints")
        lines.append("")
        lines.append("These endpoints are documented on other pages now.")
        lines.append("")
        for path, target in moved:
            anchor = _path_to_anchor(path)
            lines.append(
                f'- <span id="{anchor}"></span>{_endpoint_link(path, page)} '
                f"is on the {_page_title(target)} page."
            )
        lines.append("")

    lines.append("---")
    lines.append("")
    lines.append(
        "New to HikerAPI? "
        f"[Get an API key]({SIGNUP}&utm_content={utm_content})"
        "{ target=_blank } with 100 free requests."
    )
    lines.append("")

    return "\n".join(lines)


# ── Objects page ─────────────────────────────────────────────────

# FastAPI's own validation error models are described in Response codes.
HIDDEN_OBJECTS = {"HTTPValidationError", "ValidationError"}


def _schema_users(spec):
    """Live endpoints by the object their 200 response is made of."""
    users = {}
    for path in spec["paths"]:
        if _is_deprecated(spec, path) or not _resource_of(path):
            continue
        schema = _response_schema(_operation(spec, path))
        candidates = [schema, schema.get("items") or {}]
        for item in schema.get("prefixItems") or []:
            candidates += [item, item.get("items") or {}]
        for candidate in candidates:
            name = _ref_name(candidate)
            if name:
                users.setdefault(name, []).append(path)
    return users


def _generate_objects_page(spec):
    schemas = spec.get("components", {}).get("schemas", {})
    names = [n for n in schemas if n not in HIDDEN_OBJECTS]
    users = _schema_users(spec)
    page = "objects.md"
    title = "Objects"
    description = (
        "Fields and types of the objects the HikerAPI endpoints return: User, "
        "Media, Story, Highlight, Comment, Location, Track and more."
    )

    lines = _front_matter(title, description)
    lines.append(f"# {title}")
    lines.append("")
    lines.append(
        "The typed objects of the API, taken from its OpenAPI spec. The v1 "
        "endpoints return them as they are listed here. The v2, GraphQL and "
        "a2 endpoints return Instagram's own JSON, which has no fixed schema: "
        "use the example response of the endpoint as the guide."
    )
    lines.append("")
    lines.append(
        "A field that is not marked *always* can be missing, and a type "
        "ending in *or null* can be empty: check before you use it."
    )
    lines.append("")
    lines.append("| Object | Fields | Returned by |")
    lines.append("|--------|--------|-------------|")
    for name in names:
        count = len(schemas[name].get("properties", {}))
        used = len(users.get(name, []))
        used_text = f"{used} endpoints" if used != 1 else "1 endpoint"
        if not used:
            used_text = "inside other objects"
        lines.append(f"| [`{name}`](#{name.lower()}) | {count} | {used_text} |")
    lines.append("")

    for name in names:
        schema = schemas[name]
        required = set(schema.get("required", []))
        lines.append(f"## {name} {{ #{name.lower()} }}")
        lines.append("")
        if schema.get("description"):
            lines.append(" ".join(schema["description"].split()))
            lines.append("")
        if users.get(name):
            links = ", ".join(_endpoint_link(p, page) for p in users[name])
            lines.append(f"Returned by {links}.")
            lines.append("")
        lines.append("| Field | Type | Description |")
        lines.append("|-------|------|-------------|")
        for field, prop in schema.get("properties", {}).items():
            kind = _schema_type(prop, "")
            notes = []
            if field in required:
                notes.append("*Always present.*")
            if prop.get("description"):
                notes.append(" ".join(prop["description"].split()))
            lines.append(f"| `{field}` | {kind} | {_cell(' '.join(notes))} |")
        lines.append("")

    return "\n".join(lines)


# ── Generated tables ─────────────────────────────────────────────


def _overview_table(family, spec):
    """Resource table of an overview page: one row per page, live endpoints."""
    lines = [OVERVIEW_HEADER, "|----------|-------------|-----------|"]
    for resource_key, res in RESOURCES.items():
        if _family(resource_key) != family:
            continue
        live = _live_endpoints(spec, resource_key)
        page = Path(_page_file(resource_key)).name
        lines.append(f"| [{res['name']}]({page}) | {res['summary']} | {len(live)} |")
    return lines


def _family_table(spec):
    """Table of the reference index: one row per API family."""
    lines = [FAMILY_HEADER, "|-----|-------|----------------|"]
    for family, label in FAMILY_LABELS.items():
        keys = [k for k in RESOURCES if _family(k) == family]
        count = sum(len(_live_endpoints(spec, k)) for k in keys)
        if len(keys) == 1:
            pages = f"[{_page_title(keys[0])}]({_page_file(keys[0])})"
        else:
            links = [f"[{RESOURCES[k]['name']}]({_page_file(k)})" for k in keys]
            pages = ", ".join(links)
        lines.append(f"| {label} | {pages} | {count} |")
    return lines


UNKNOWN_CURSOR = "inside the response, see the example of the endpoint"


def _pagination_table(spec):
    """Every live endpoint that takes a cursor, for the pagination guide."""
    lines = [PAGINATION_HEADER, "|----------|------------------|-------------|"]
    for path in sorted(spec["paths"]):
        if _is_deprecated(spec, path) or not _resource_of(path):
            continue
        found = _next_cursor(_operation(spec, path), _load_example(path), path)
        if not found:
            continue
        param, source = found
        page = "../api-reference/" + _page_file(_resource_of(path))
        link = f"[`{path}`]({page}#{_path_to_anchor(path)})"
        lines.append(f"| {link} | `{param}` | {source or UNKNOWN_CURSOR} |")
    return lines


def _costs_table(spec):
    """Endpoints that cost more than one request, for the costs guide."""
    lines = [COSTS_HEADER, "|----------|-------------------|-------------------|"]
    for path in sorted(spec["paths"]):
        if _is_deprecated(spec, path) or not _resource_of(path):
            continue
        operation = _operation(spec, path)
        cost = _cost(operation, path)
        if cost < 2:
            continue
        forced = str(cost - 1) if _has_force(operation) else "—"
        page = "../api-reference/" + _page_file(_resource_of(path))
        link = f"[`{path}`]({page}#{_path_to_anchor(path)})"
        lines.append(f"| {link} | {cost} | {forced} |")
    return lines


def _replace_table(target, header, table):
    """Replace the Markdown table that starts with `header` in a file."""
    lines = target.read_text().split("\n")
    start = lines.index(header)
    end = start
    while end < len(lines) and lines[end].startswith("|"):
        end += 1
    lines[start:end] = table
    target.write_text("\n".join(lines))


def _update_tables(spec):
    for family, target in OVERVIEW_FILES.items():
        _replace_table(target, OVERVIEW_HEADER, _overview_table(family, spec))
    _replace_table(REFERENCE_INDEX, FAMILY_HEADER, _family_table(spec))
    _replace_table(PAGINATION_GUIDE, PAGINATION_HEADER, _pagination_table(spec))
    _replace_table(COSTS_GUIDE, COSTS_HEADER, _costs_table(spec))


# ── Main ─────────────────────────────────────────────────────────


def _load_spec():
    """Load the full openapi.json spec."""
    with open(SPEC_FILE) as f:
        return json.load(f)


def _uncovered_paths(spec):
    """Paths of the spec that no reference page would render."""
    return sorted(p for p in spec.get("paths", {}) if not _resource_of(p))


def _missing_examples(spec):
    """Live endpoints that have no cached response in docs/examples/."""
    return [
        path
        for path in spec["paths"]
        if not _is_deprecated(spec, path) and _load_example(path) is None
    ]


def _undescribed_params(spec):
    """Parameters of live endpoints that have a bare title and no hint."""
    found = []
    for path in spec["paths"]:
        if _is_deprecated(spec, path):
            continue
        for param in _query_params(_operation(spec, path)):
            schema = param.get("schema", {})
            described = param.get("description") or schema.get("description")
            if not described and not _param_hint(param["name"], path):
                found.append(f"{path}: {param['name']}")
    return found


# Endpoints nobody could fetch a stable example for: stories expire in a
# day, downloads answer with a file. The page shows no example for them.
NO_EXAMPLE = {
    "/gql/comment/likers/chunk",
    "/v1/location/guides",
    "/v1/shop/about",
    "/v1/share/by/url",
    "/v1/share/reel/by/url",
    "/v1/story/by/id",
    "/v1/story/by/url",
    "/v1/story/download",
    "/v1/story/download/by/story/url",
    "/v1/story/download/by/url",
    "/v2/story/by/id",
    "/v2/story/by/url",
}


def main():
    spec = _load_spec()

    # A path outside every RESOURCES prefix used to be dropped silently:
    # /v2/location/search went live and never reached the docs. Fail instead.
    uncovered = _uncovered_paths(spec)
    if uncovered:
        print("ERROR: endpoints without a docs page (add them to RESOURCES):")
        for path in uncovered:
            print(f"  {path}")
        sys.exit(1)

    # docs/examples/ is not committed. Generating without it would quietly
    # wipe every example response from the pages.
    missing = sorted(set(_missing_examples(spec)) - NO_EXAMPLE)
    if missing:
        print("ERROR: no cached response in docs/examples/ for:")
        for path in missing:
            print(f"  {path}")
        print("Run scripts/fetch_responses.py --missing, or add the path to")
        print("NO_EXAMPLE in scripts/generate_docs.py if it cannot have one.")
        sys.exit(1)

    unnamed = [
        path
        for path in spec["paths"]
        if not _is_deprecated(spec, path) and path not in SUMMARIES
    ]
    if unnamed:
        print("ERROR: no one-line description in scripts/summaries.py for:")
        for path in unnamed:
            print(f"  {path}")
        sys.exit(1)

    print("Loading SDK signatures...")
    sdk_sigs = _load_sdk_signatures()
    print(f"  Found {len(sdk_sigs)} SDK methods")

    total_endpoints = 0

    for resource_key in RESOURCES:
        endpoints = _get_endpoints_for_resource(spec, resource_key)
        total_endpoints += len(endpoints)

        markdown = _generate_page(resource_key, spec, sdk_sigs)

        output_file = API_REF_DIR / _page_file(resource_key)
        output_file.parent.mkdir(parents=True, exist_ok=True)
        output_file.write_text(markdown)
        print(f"{resource_key}: {len(endpoints)} endpoints -> {output_file.name}")

    OBJECTS_FILE.write_text(_generate_objects_page(spec))
    print(f"objects -> {OBJECTS_FILE.name}")

    _update_tables(spec)
    print("tables -> overview pages, pagination and costs guides")

    undescribed = _undescribed_params(spec)
    if undescribed:
        print("\nNOTE: parameters without a description (see PARAM_HINTS):")
        for item in undescribed:
            print(f"  {item}")

    print(f"\nDone: {total_endpoints} endpoints across {len(RESOURCES)} pages")


if __name__ == "__main__":
    main()
