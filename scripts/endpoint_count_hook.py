"""MkDocs build hook: keep the advertised endpoint count in sync with the spec.

Replaces every ``{{ endpoint_count }}`` placeholder with the number of live
endpoints in ``docs/openapi.json``, computed once at build time. No manual
edits, no drift — the count updates automatically on every build (including
ReadTheDocs).

Deprecated endpoints are not counted: retired ones answer 410 Gone, and
hikerapi.com counts the same way, so both sites advertise one number.
"""

import json
from pathlib import Path

PLACEHOLDER = "{{ endpoint_count }}"
_count = None


def _is_live(methods) -> bool:
    """A path is live while at least one of its operations is not deprecated."""
    operations = [op for op in methods.values() if isinstance(op, dict)]
    return any(not op.get("deprecated") for op in operations)


def _endpoint_count(config) -> int:
    global _count
    if _count is None:
        spec = Path(config["docs_dir"]) / "openapi.json"
        paths = json.loads(spec.read_text()).get("paths", {})
        _count = sum(1 for methods in paths.values() if _is_live(methods))
    return _count


def on_page_markdown(markdown, page, config, files):
    if PLACEHOLDER not in markdown:
        return markdown
    return markdown.replace(PLACEHOLDER, str(_endpoint_count(config)))
