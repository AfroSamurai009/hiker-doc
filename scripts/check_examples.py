#!/usr/bin/env python3
"""Check that the hand-written examples in the docs can actually run.

The API reference pages are generated from the spec, the rest is typed by
hand and rots quietly: a renamed SDK method or a retired endpoint keeps
looking fine on the page. This script fails when

1. a Python example calls ``cl.<method>()`` that the ``hikerapi`` package on
   PyPI does not have;
2. a JavaScript example calls ``client.<method>()`` that the ``hikerapi``
   package on npm does not have;
3. an example URL points at an endpoint that is missing from
   ``docs/openapi.json`` or is deprecated there (retired ones answer 410);
4. a page under ``docs/`` is not listed in the ``nav`` of ``mkdocs.yml``;
5. a page has no ``description`` in its front matter (it becomes the search
   snippet, the link preview and the line in ``llms.txt``), or two pages
   share a title;
6. a hand-written page names an endpoint that is deprecated or unknown;
7. a ``json`` example on a hand-written page is not valid JSON.

Usage:
    uvx --with hikerapi python scripts/check_examples.py
"""

import io
import json
import re
import sys
import tarfile
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS_DIR = ROOT / "docs"
NPM_LATEST = "https://registry.npmjs.org/hikerapi/latest"

# api.hikerapi.com pages that are not endpoints of the spec
NON_ENDPOINT_PATHS = {"/docs", "/redoc", "/openapi.json"}

FENCE = re.compile(r"^\s*(```+|~~~+)\s*([A-Za-z0-9_+-]*)")
PY_CALL = re.compile(r"\bcl\.([A-Za-z_][A-Za-z0-9_]*)\(")
JS_CALL = re.compile(r"\bclient\.([A-Za-z_][A-Za-z0-9_.]*)\(")
API_URL = re.compile(r"api\.hikerapi\.com(/[A-Za-z0-9_/.-]*)")
INLINE_CODE = re.compile(r"`([^`]+)`")
ENDPOINT = re.compile(r"^/(?:v[123]|a2|g[12]|gql|sys)/[A-Za-z0-9_/]*[A-Za-z0-9_]$")
FRONT_MATTER = re.compile(r"\A---\n(.*?)\n---\n", re.DOTALL)
META_LINE = re.compile(r"^(title|description):\s*(.+)$", re.MULTILINE)
H1 = re.compile(r"^# (.+)$", re.MULTILINE)

# Written by scripts/generate_docs.py: they list deprecated endpoints on
# purpose and are checked by the generator itself.
GENERATED = re.compile(
    r"^api-reference/(?!index\.md|response-codes\.md|v[12]/index\.md)"
)
JS_METHOD = re.compile(r"^\s+async\s+([A-Za-z0-9_]+)\(", re.MULTILINE)


def iter_code_lines(text):
    """Yield (line_number, language, code) for every piece of code on a page.

    Inside a fence the language is the fence language and the code is the
    whole line. Outside of fences (prose, tables) every `inline code` span is
    yielded with the language "inline".
    """
    lang = None
    marker = None
    for number, line in enumerate(text.splitlines(), start=1):
        match = FENCE.match(line)
        if match and lang is None:
            marker, lang = match.group(1)[:3], match.group(2).lower()
            continue
        if match and lang is not None and match.group(1).startswith(marker):
            lang = None
            continue
        if lang is not None:
            yield number, lang, line
        else:
            for span in INLINE_CODE.findall(line):
                yield number, "inline", span


def python_sdk_methods():
    from hikerapi import AsyncClient, Client

    return set(dir(Client)) & set(dir(AsyncClient))


def javascript_sdk_methods():
    with urllib.request.urlopen(NPM_LATEST, timeout=30) as response:
        tarball_url = json.load(response)["dist"]["tarball"]
    with urllib.request.urlopen(tarball_url, timeout=60) as response:
        archive = tarfile.open(fileobj=io.BytesIO(response.read()), mode="r:gz")
    source = archive.extractfile("package/client.js").read().decode("utf-8")
    return set(JS_METHOD.findall(source))


def live_and_deprecated_paths():
    spec = json.loads((DOCS_DIR / "openapi.json").read_text())
    live, deprecated = set(), set()
    for path, methods in spec.get("paths", {}).items():
        operations = [op for op in methods.values() if isinstance(op, dict)]
        if operations and all(op.get("deprecated") for op in operations):
            deprecated.add(path)
        else:
            live.add(path)
    return live, deprecated


def page_meta(text):
    """(title, description) of a page: front matter first, then the H1."""
    meta = {}
    front = FRONT_MATTER.match(text)
    if front:
        for key, value in META_LINE.findall(front.group(1)):
            meta[key] = value.strip().strip('"')
    if "title" not in meta:
        heading = H1.search(text)
        meta["title"] = heading.group(1).strip() if heading else ""
    return meta.get("title", ""), meta.get("description", "")


def json_blocks(text):
    """(first line number, source) of every ```json block on a page."""
    block, start = None, 0
    for number, lang, line in iter_code_lines(text):
        if lang != "json":
            continue
        if block is None or number != start + len(block):
            if block:
                yield start, "\n".join(block)
            block, start = [], number
        block.append(line)
    if block:
        yield start, "\n".join(block)


def main():
    py_methods = python_sdk_methods()
    js_methods = javascript_sdk_methods()
    live, deprecated = live_and_deprecated_paths()
    nav = (ROOT / "mkdocs.yml").read_text()

    problems = []
    titles = {}
    pages = sorted(DOCS_DIR.rglob("*.md"))
    for page in pages:
        rel = page.relative_to(DOCS_DIR).as_posix()
        text = page.read_text()
        handwritten = not GENERATED.match(rel)
        if rel not in nav:
            problems.append(f"{rel}: page is not in the nav of mkdocs.yml")

        title, description = page_meta(text)
        if not description:
            problems.append(f"{rel}: no description in the front matter")
        if title in titles:
            problems.append(f"{rel}: same title as {titles[title]}: {title!r}")
        titles[title] = rel

        if handwritten:
            for number, source in json_blocks(text):
                try:
                    json.loads(source)
                except ValueError as error:
                    problems.append(f"{rel}:{number}: json example: {error}")

        for number, lang, line in iter_code_lines(text):
            where = f"{rel}:{number}"
            if handwritten and lang == "inline" and ENDPOINT.match(line):
                if line in deprecated:
                    problems.append(f"{where}: {line} is deprecated")
                elif line not in live:
                    problems.append(f"{where}: {line} is not in openapi.json")
            if lang in ("python", "py", "inline"):
                for name in PY_CALL.findall(line):
                    if name not in py_methods:
                        problems.append(
                            f"{where}: cl.{name}() is not in the Python SDK"
                        )
            if lang in ("javascript", "js", "inline"):
                for name in JS_CALL.findall(line):
                    if name not in js_methods:
                        problems.append(
                            f"{where}: client.{name}() is not in the JavaScript SDK"
                        )
            for path in API_URL.findall(line):
                path = path.rstrip("/.")
                if not path or path in NON_ENDPOINT_PATHS:
                    continue
                if path in deprecated:
                    problems.append(f"{where}: {path} is deprecated")
                elif path not in live:
                    problems.append(f"{where}: {path} is not in openapi.json")

    for problem in problems:
        print(problem)
    if problems:
        print(f"\nFAIL: {len(problems)} problem(s) in {len(pages)} pages")
        return 1
    print(
        f"OK: {len(pages)} pages, {len(py_methods)} Python and "
        f"{len(js_methods)} JavaScript SDK methods, {len(live)} live endpoints"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
