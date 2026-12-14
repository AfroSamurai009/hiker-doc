"""MkDocs build hook: publish llms.txt and llms-full.txt for AI assistants.

``llms.txt`` is an index of the documentation in the llmstxt.org format:
every page with its one-line description. ``llms-full.txt`` is the pages
themselves in one Markdown file, without the long example responses, so a
coding agent can read the whole documentation in one request.

Both are written at build time from the pages MkDocs has just rendered, so
they cannot drift from the site, and their links use the canonical base URL
of the build. The standard library is enough: nothing is installed for it.
"""

import posixpath
import re
from pathlib import Path

from mkdocs.structure.files import File

INDEX = "llms.txt"
FULL = "llms-full.txt"

API_NOTES = """\
HikerAPI returns public Instagram data as JSON over plain HTTPS.

- Base URL: https://api.hikerapi.com
- Every endpoint is a GET request.
- Authentication: the `x-access-key` header with your API key.
- Errors: an HTTP status and a JSON body.
- List endpoints return one page per call and a cursor for the next one.
- OpenAPI spec: https://api.hikerapi.com/openapi.json
"""

_markdown = {}  # src_uri -> Markdown of the page, placeholders filled in
_nav = None

FENCE = re.compile(r"^\s*(```|~~~)")
ATTR_LIST = re.compile(r"\s*\{:? ?(?:[#.][\w-]+|target=|rel=|data-)[^{}\n]*\}")
EXAMPLES = re.compile(r"<details data-search-exclude>.*?</details>\n*", re.DOTALL)
TAGS = re.compile(r"</?(?:span|del|small|div)[^>]*>")
LINK = re.compile(r"\]\((?!https?:|mailto:|#)([^)\s#]*)(#[^)\s]*)?\)")
# A link to a heading of the same page: "](#get-sysbalance)"
FRAGMENT = re.compile(r"\]\((#[^)\s]*)\)")


def on_files(files, config):
    # Registered up front so that links to the two files pass validation.
    # The real content replaces these placeholders in on_post_build.
    for name in (INDEX, FULL):
        files.append(File.generated(config, name, content=""))
    return files


def on_nav(nav, config, files):
    global _nav
    _nav = nav
    return nav


def on_page_markdown(markdown, page, config, files):
    _markdown[page.file.src_uri] = markdown
    return markdown


def _title(page):
    return page.meta.get("title") or page.title


def _sections(nav):
    """(section title, pages) for every top-level entry of the navigation."""
    result = []
    for item in nav.items:
        if item.is_page:
            result.append((item.title, [item]))
        elif item.is_section:
            result.append((item.title, _pages_of(item)))
    return result


def _pages_of(section):
    pages = []
    for child in section.children:
        if child.is_page:
            pages.append(child)
        elif child.is_section:
            pages.extend(_pages_of(child))
    return pages


def _index(config, nav):
    lines = [f"# {config['site_name']}", "", f"> {config['site_description']}", ""]
    lines += [API_NOTES]
    for title, pages in _sections(nav):
        pages = [p for p in pages if not p.is_homepage]
        if not pages:
            continue
        lines += [f"## {title}", ""]
        for page in pages:
            description = page.meta.get("description", "")
            suffix = f": {description}" if description else ""
            lines.append(f"- [{_title(page)}]({page.canonical_url}){suffix}")
        lines.append("")
    lines += [
        "## Optional",
        "",
        f"- [Everything in one file]({config['site_url']}{FULL}): the pages "
        "above as one Markdown file, without the example responses",
        "- [OpenAPI spec](https://api.hikerapi.com/openapi.json): every "
        "endpoint, parameter and response schema, machine-readable",
        "- [MCP server](https://hikerapi.com/mcp): call the API from Claude, "
        "Cursor and other MCP clients",
        "",
    ]
    return "\n".join(lines)


def _clean(markdown, page, urls):
    """Page Markdown as plain reading text: no site-only markup."""
    markdown = EXAMPLES.sub("", markdown)

    def absolute(match):
        target, anchor = match.group(1), match.group(2) or ""
        if not target:
            return match.group(0)
        src = posixpath.normpath(
            posixpath.join(posixpath.dirname(page.file.src_uri), target)
        )
        url = urls.get(src)
        return f"]({url}{anchor})" if url else match.group(0)

    lines = []
    in_code = False
    seen_title = False
    for line in markdown.split("\n"):
        if FENCE.match(line):
            in_code = not in_code
        if not in_code:
            if not seen_title and line.startswith("# "):
                seen_title = True
                continue
            line = TAGS.sub("", ATTR_LIST.sub("", line))
            line = LINK.sub(absolute, line)
            # Heading ids are stripped above, so a bare "#anchor" would point
            # nowhere in this file: send it to the page on the site instead.
            line = FRAGMENT.sub(rf"]({page.canonical_url}\1)", line)
        lines.append(line.rstrip())
    return re.sub(r"\n{3,}", "\n\n", "\n".join(lines)).strip()


def _full(config, nav):
    base = config["site_url"]
    pages = [p for _, group in _sections(nav) for p in group if not p.is_homepage]
    urls = {p.file.src_uri: p.canonical_url for p in nav.pages}
    urls[INDEX] = base + INDEX
    urls[FULL] = base + FULL
    parts = [f"# {config['site_name']}", "", f"> {config['site_description']}", ""]
    parts += [API_NOTES]
    for page in pages:
        body = _clean(_markdown.get(page.file.src_uri, ""), page, urls)
        parts += ["---", "", f"# {_title(page)}", "", f"Source: {page.canonical_url}"]
        parts += ["", body, ""]
    return "\n".join(parts)


def on_post_build(config):
    if _nav is None:
        return
    site = Path(config["site_dir"])
    (site / INDEX).write_text(_index(config, _nav), encoding="utf-8")
    (site / FULL).write_text(_full(config, _nav), encoding="utf-8")
