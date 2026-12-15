"""Check that canonical links and the sitemap follow the canonical base URL.

MkDocs builds ``<link rel="canonical">`` and ``sitemap.xml`` from ``site_url``.
``mkdocs.yml`` takes it from ``DOCS_SITE_URL`` (set by the hikerapi.com build), then
from ``READTHEDOCS_CANONICAL_URL`` (set by Read the Docs). This script builds
the site for each case below and fails if any page or sitemap entry points
anywhere else.

Usage (from the repo root)::

    uvx --with-requirements docs/requirements.txt python scripts/check_canonical.py
"""

import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEPLOY_VAR = "DOCS_SITE_URL"
RTD_VAR = "READTHEDOCS_CANONICAL_URL"
RTD_URL = "https://hiker-doc.readthedocs.io/en/latest/"
DEPLOY_URL = "https://hikerapi.com/docs/"

# (variables set for the build, expected canonical base URL)
CASES = [
    # local build: nothing is set, mkdocs.yml falls back to the RTD address
    ({}, RTD_URL),
    # Read the Docs build on its default address
    ({RTD_VAR: RTD_URL}, RTD_URL),
    # Read the Docs build once a custom domain is the canonical one
    (
        {RTD_VAR: "https://docs.hikerapi.com/en/latest/"},
        "https://docs.hikerapi.com/en/latest/",
    ),
    # the hikerapi.com build: the site is served at hikerapi.com/docs
    ({DEPLOY_VAR: DEPLOY_URL}, DEPLOY_URL),
    # both are set: the hikerapi.com address wins
    ({DEPLOY_VAR: DEPLOY_URL, RTD_VAR: RTD_URL}, DEPLOY_URL),
]

CANONICAL_RE = re.compile(r'<link rel="canonical" href="([^"]*)"')
LOC_RE = re.compile(r"<loc>([^<]*)</loc>")


def describe(variables):
    return ", ".join(f"{k}={v}" for k, v in variables.items()) or "<nothing set>"


def build(variables, out_dir):
    env = dict(os.environ)
    env.pop(DEPLOY_VAR, None)
    env.pop(RTD_VAR, None)
    env.update(variables)
    # No -q here: in quiet mode MkDocs drops warnings before --strict can
    # count them, and a build with a broken link would pass.
    result = subprocess.run(
        [sys.executable, "-m", "mkdocs", "build", "--strict"]
        + ["-f", str(ROOT / "mkdocs.yml"), "-d", str(out_dir)],
        capture_output=True,
        text=True,
        env=env,
    )
    if result.returncode:
        print(result.stdout + result.stderr)
        sys.exit(f"mkdocs build failed for {describe(variables)}")


def check(out_dir, base):
    """Return a list of human-readable problems found in a built site."""
    problems = []
    pages = sorted(out_dir.rglob("index.html"))
    if not pages:
        return ["no pages were built"]

    for page in pages:
        rel = page.parent.relative_to(out_dir).as_posix()
        expected = base if rel == "." else f"{base}{rel}/"
        found = CANONICAL_RE.findall(page.read_text(encoding="utf-8"))
        if found != [expected]:
            problems.append(f"{rel}: canonical {found}, expected {expected}")

    locs = LOC_RE.findall((out_dir / "sitemap.xml").read_text(encoding="utf-8"))
    if len(locs) != len(pages):
        problems.append(f"sitemap has {len(locs)} URLs, built {len(pages)} pages")
    for loc in locs:
        if not loc.startswith(base):
            problems.append(f"sitemap: {loc} is outside {base}")
    return problems


def main():
    failed = False
    for variables, base in CASES:
        label = describe(variables)
        with tempfile.TemporaryDirectory() as tmp:
            out_dir = Path(tmp) / "site"
            build(variables, out_dir)
            problems = check(out_dir, base)
        if problems:
            failed = True
            print(f"FAIL {label}: {len(problems)} problem(s)")
            for problem in problems[:10]:
                print(f"  {problem}")
        else:
            print(f"OK   {label} -> {base}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
