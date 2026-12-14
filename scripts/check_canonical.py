"""Check that canonical links and the sitemap follow the canonical base URL.

MkDocs builds ``<link rel="canonical">`` and ``sitemap.xml`` from ``site_url``.
On Read the Docs that value comes from ``READTHEDOCS_CANONICAL_URL``, so it
follows the project's canonical domain. This script builds the site for each
case below and fails if any page or sitemap entry points anywhere else.

Usage (from the repo root)::

    uvx --with mkdocs-material python scripts/check_canonical.py
"""

import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ENV_VAR = "READTHEDOCS_CANONICAL_URL"

# (value of READTHEDOCS_CANONICAL_URL, expected canonical base URL)
CASES = [
    # local build: the variable is unset, mkdocs.yml falls back to the RTD URL
    (None, "https://hiker-doc.readthedocs.io/en/latest/"),
    # Read the Docs build on the default subdomain
    (
        "https://hiker-doc.readthedocs.io/en/latest/",
        "https://hiker-doc.readthedocs.io/en/latest/",
    ),
    # Read the Docs build once a custom domain is the canonical one
    (
        "https://docs.hikerapi.com/en/latest/",
        "https://docs.hikerapi.com/en/latest/",
    ),
]

CANONICAL_RE = re.compile(r'<link rel="canonical" href="([^"]*)"')
LOC_RE = re.compile(r"<loc>([^<]*)</loc>")


def build(env_value, out_dir):
    env = dict(os.environ)
    env.pop(ENV_VAR, None)
    if env_value is not None:
        env[ENV_VAR] = env_value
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
        sys.exit(f"mkdocs build failed for {ENV_VAR}={env_value or '<unset>'}")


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
    for env_value, base in CASES:
        label = f"{ENV_VAR}={env_value or '<unset>'}"
        with tempfile.TemporaryDirectory() as tmp:
            out_dir = Path(tmp) / "site"
            build(env_value, out_dir)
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
