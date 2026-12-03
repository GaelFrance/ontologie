#!/usr/bin/env python3
"""Check that every link between Markdown pages works on GitHub and on Bitbucket Server.

Bitbucket Server makes no anchors for headings and drops <a id>; only <a name> anchors
work there (tested 2026-12-03). GitHub works with both. So a link to a place in a page,
such as concepts.md#give-up-registration, needs <a name="give-up-registration"></a> in
the target page. The generated pages get it from tools/build_domain_views.py; a
hand-written page needs it written on the line before the heading.

The check fails on:
- a relative link to a file or folder that does not exist;
- a link with #anchor when the target page has no <a name="anchor">;
- a link that starts with "/" (it would leave the repository on Bitbucket);
- a Bitbucket-style "#markdown-header-..." anchor or an <a id="..."> anchor.

Usage: python3 tools/check_links.py        (exit code 1 if a link is broken)
Standard library only.
"""
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent
LINK = re.compile(r"\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
NAME = re.compile(r'<a name="([^"]+)"></a>')
SKIP = re.compile(r"^(https?:|mailto:)")


def pages():
    try:
        out = subprocess.run(["git", "ls-files", "*.md"], cwd=ROOT, capture_output=True,
                             text=True, check=True).stdout.splitlines()
        files = [ROOT / f for f in out]
    except (OSError, subprocess.CalledProcessError):
        files = list(ROOT.rglob("*.md"))
    return sorted(f for f in files if f.is_file() and ".review-notes" not in f.parts)


def text_lines(path):
    """Lines outside fenced code blocks, with inline code removed."""
    fence = False
    for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if line.lstrip().startswith("```"):
            fence = not fence
            continue
        if not fence:
            yield n, re.sub(r"`[^`]*`", "", line)


def anchors(path, cache={}):
    if path not in cache:
        cache[path] = set(NAME.findall(path.read_text(encoding="utf-8")))
    return cache[path]


def check():
    errors = []
    for page in pages():
        rel = page.relative_to(ROOT).as_posix()
        for n, line in text_lines(page):
            where = f"{rel}:{n}"
            if re.search(r"<a id=", line):
                errors.append(f"{where}: <a id> does not work on Bitbucket; use <a name>")
            for m in LINK.finditer(line):
                target = m.group(1)
                if SKIP.match(target):
                    continue
                path, _, anchor = target.partition("#")
                path = unquote(path)
                if path.startswith("/"):
                    errors.append(f"{where}: {target}: use a relative path, not one starting with /")
                    continue
                dest = (page.parent / path).resolve() if path else page
                if not dest.exists():
                    errors.append(f"{where}: {target}: no such file or folder")
                    continue
                if not anchor:
                    continue
                if anchor.startswith("markdown-header-"):
                    errors.append(f"{where}: {target}: use the GitHub anchor without markdown-header-")
                elif dest.is_dir() or dest.suffix != ".md":
                    errors.append(f"{where}: {target}: an anchor needs a Markdown page")
                elif anchor not in anchors(dest):
                    errors.append(f'{where}: {target}: no <a name="{anchor}"></a> in '
                                  f"{dest.relative_to(ROOT).as_posix()}")
    return errors


def main():
    errors = check()
    for e in errors:
        print("ERROR", e)
    print(f"{len(errors)} broken link(s)" if errors else "All links work on GitHub and Bitbucket.")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
