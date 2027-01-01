#!/usr/bin/env python3
"""Build the CG Sudhi homepage and article pages from data.json."""
import html
import json
import os
import re
import shutil
from datetime import datetime, timedelta, timezone

ROOT = os.path.dirname(os.path.abspath(__file__))
ARTICLES = os.path.join(ROOT, "articles")
DATA = os.path.join(ROOT, "data.json")

ADSENSE = """<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-9601105700237629"
     crossorigin="anonymous"></script>

<meta name="google-adsense-account" content="ca-pub-9601105700237629">"""


def parse_published(value):
    first = value.split(" (")[0]
    return datetime.strptime(first, "%d %B %Y, %H:%M UTC").replace(tzinfo=timezone.utc)


NOW = datetime.now(timezone.utc)
OLD_CUTOFF = NOW - timedelta(hours=24)

with open(DATA, encoding="utf-8") as fh:
    stories = json.load(fh)

# Drop anything published more than 24 hours ago; preserve the edition's order.
stories = [s for s in stories if parse_published(s["published"]) >= OLD_CUTOFF]
with open(DATA, "w", encoding="utf-8") as fh:
    json.dump(stories, fh, ensure_ascii=False, indent=2)

if os.path.isdir(ARTICLES):
    shutil.rmtree(ARTICLES)
os.makedirs(ARTICLES)


def esc(text):
    return html.escape(str(text), quote=True)


def devanagari(text):
    return bool(re.search(r"[\u0900-\u097F]", text))


def lang_attr(text):
    return ' lang="hi" class="hi"' if devanagari(text) else ' lang="en"'


def render_blocks(blocks):
    out = []
    for item in blocks:
        kind, value = item[0], item[1]
        if kind == "h":
            out.append(f"<h2{lang_attr(value)}>{esc(value)}</h2>")
        elif kind == "key":
            for point in value:
                out.append(f"<p{lang_attr(point)}>{esc(point)}</p>")
        elif kind == "ul":
            out.append("<ul>" + "".join(f"<li{lang_attr(x)}>{esc(x)}</li>" for x in value) + "</ul>")
        else:
            out.append(f"<p{lang_attr(value)}>{esc(value)}</p>")
    return "\n".join(out)


HEAD = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
{adsense}
<link rel="stylesheet" href="{css}">
</head>
<body>
"""

# Homepage: masthead and a serially numbered plain-text list of clickable headlines.
html_parts = [HEAD.format(title="CG Sudhi", adsense=ADSENSE, css="style.css")]
html_parts.append('<header class="masthead"><h1>CG Sudhi</h1></header>\n<main class="front-page">\n<ol class="headlines">')
for story in stories:
    href = "articles/" + story["slug"] + ".html"
    html_parts.append(
        f'<li><a href="{esc(href)}"{lang_attr(story["title"])}>{esc(story["title"])}</a></li>'
    )
html_parts.append("</ol>\n</main>\n</body>\n</html>\n")
with open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8") as fh:
    fh.write("\n".join(html_parts))

# Article pages: one Hindi summary paragraph first, one English summary
# paragraph next, then the full report. The footer lists only source links.
for story in stories:
    src_items = "\n".join(
        f'<li><a href="{esc(src["url"])}" rel="noopener noreferrer">{esc(src["name"])}</a></li>'
        for src in story["sources"]
    )
    body = render_blocks(story["body"])
    page = HEAD.format(title=esc(story["title"]) + " — CG Sudhi", adsense=ADSENSE, css="../style.css")
    page += f"""<header class="masthead"><h1>CG Sudhi</h1></header>
<main class="story">
<h2{lang_attr(story["title"])}>{esc(story["title"])}</h2>
<section class="summary" aria-label="Hindi summary">
<h3 lang="hi" class="hi">हिंदी सारांश</h3>
<p{lang_attr(story["hindi_summary"])}>{esc(story["hindi_summary"])}</p>
</section>
<section class="summary" aria-label="English summary">
<h3 lang="en">English Summary</h3>
<p{lang_attr(story["english_summary"])}>{esc(story["english_summary"])}</p>
</section>
<section class="article-body">
{body}
</section>
</main>
<footer class="site-footer">
<ul>
{src_items}
</ul>
</footer>
</body>
</html>
"""
    with open(os.path.join(ARTICLES, story["slug"] + ".html"), "w", encoding="utf-8") as fh:
        fh.write(page)

print(f"Built index.html and {len(stories)} article pages.")
