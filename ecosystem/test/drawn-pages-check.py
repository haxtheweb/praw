"""Check which of hax.cloud's built pages carry the theme drawn on the server (haxtheweb/issues#3550).

    python3 -I ecosystem/test/drawn-pages-check.py _site

The home page and every other top-level page must have it, so they paint before any JavaScript runs. No page
below them may: a drawn page is hundreds of KB, and there are thousands of them.
"""
import json
import os
import sys

MARK = "data-haxcms-ssr="
MAX_BYTES = 1024 * 1024  # what agent scanners read of a page at most


def main(out):
    with open(os.path.join(out, "site.json"), encoding="utf-8") as f:
        items = json.load(f)["items"]
    pages = [("index.html", True)]
    pages += [(os.path.join(i["slug"], "index.html"), not i.get("parent")) for i in items]
    problems = []
    drawn = 0
    for rel, top in pages:
        path = os.path.join(out, rel)
        if not os.path.isfile(path):
            problems.append("%s is missing" % rel)
            continue
        with open(path, encoding="utf-8") as f:
            has = MARK in f.read()
        if has != top:
            problems.append("%s: the theme is %sdrawn" % (rel, "" if has else "not "))
        if has:
            drawn += 1
            if os.path.getsize(path) > MAX_BYTES:
                problems.append("%s is over %d bytes" % (rel, MAX_BYTES))
    if problems:
        sys.exit("\n".join(problems[:20] + ["%d problem(s)" % len(problems)]))
    print("%d pages with the theme drawn in, of %d" % (drawn, len(pages)))


if __name__ == "__main__":
    main(sys.argv[1])
