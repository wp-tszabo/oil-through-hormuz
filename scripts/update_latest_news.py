#!/usr/bin/env python3
"""
Fill the homepage's "Latest news" line from the newest post in site/news/.

Rule: GOVERNANCE.md -> "Homepage layout" (owner, 2026-12-12). One line under
the estimate: the newest post's own headline (unchanged, so it keeps the
post's attribution), its date, a link to the post, and a link to all news.
Never edited by hand. No posts -> the block is left empty, never broken.

Posts are site/news/YYYY-MM-DD-<slug>.html. Newest = latest byline time
("Month D, YYYY, HH:MM UTC"), falling back to the filename date.

Pure and idempotent: the same posts always produce byte-identical output,
so running it on an unchanged day changes nothing. Run it in every
news-post PR; the daily refresh workflow also runs it as a safety net.

    python3 scripts/update_latest_news.py
"""

import datetime
import glob
import html
import os
import re
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NEWS = os.path.join(REPO, "site", "news")
PAGE = os.path.join(REPO, "site", "index.html")
POST_RE = re.compile(r"^(\d{4}-\d{2}-\d{2})-.+\.html$")
BLOCK_RE = re.compile(r"<!-- GENERATED:latest_news -->.*?<!-- /GENERATED:latest_news -->", re.S)


def _post_info(path):
    name = os.path.basename(path)
    m = POST_RE.match(name)
    if not m:
        return None
    with open(path) as f:
        text = f.read()
    h1 = re.search(r"<h1>(.*?)</h1>", text, re.S)
    if not h1:
        return None
    headline = re.sub(r"\s+", " ", h1.group(1)).strip()
    when = datetime.datetime.strptime(m.group(1), "%Y-%m-%d")
    by = re.search(r'<p class="byline">\s*([^<]+?)\s*</p>', text)
    if by:
        try:
            when = datetime.datetime.strptime(by.group(1).replace(" UTC", ""), "%B %d, %Y, %H:%M")
        except ValueError:
            pass
    return {"name": name, "headline": headline, "when": when}


def newest_post():
    posts = [p for p in (_post_info(x) for x in glob.glob(os.path.join(NEWS, "*.html"))) if p]
    if not posts:
        return None
    return max(posts, key=lambda p: (p["when"], p["name"]))


def render(post):
    if post is None:
        return "<!-- GENERATED:latest_news -->\n  <!-- /GENERATED:latest_news -->"
    date = "%d %s" % (post["when"].day, post["when"].strftime("%b"))
    return (
        "<!-- GENERATED:latest_news -->\n"
        '  <p class="latest-news"><span class="latest-label">Latest news, %s:</span>\n'
        '    <a href="news/%s">%s</a>\n'
        '    <a class="all-news" href="news/index.html">All news &rarr;</a></p>\n'
        "  <!-- /GENERATED:latest_news -->"
        % (date, html.escape(post["name"], quote=True), post["headline"])
    )


def main():
    with open(PAGE) as f:
        text = f.read()
    new, n = BLOCK_RE.subn(lambda m: render(newest_post()), text)
    if n != 1:
        sys.exit("could not find exactly one GENERATED:latest_news block in index.html")
    if new != text:
        with open(PAGE, "w") as f:
            f.write(new)
        print("updated latest news line")
    else:
        print("latest news line unchanged")


if __name__ == "__main__":
    main()
