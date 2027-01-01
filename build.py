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
CNAME_FILE = os.path.join(ROOT, "CNAME")

# The masthead title always links back here.
HOME = "https://shrknt2580.github.io/sudhi/"


def read_domain():
    """Custom domain from the CNAME file (GoDaddy → GitHub Pages), or ''.

    The CNAME file is committed to the repo root by Arena once the owner
    confirms their exact domain; see GODADDY-SETUP.md. It is never deleted
    by a rebuild. While it is absent (github.io hosting) pages build
    without a canonical link, exactly as before.
    """
    if not os.path.isfile(CNAME_FILE):
        return ""
    with open(CNAME_FILE, encoding="utf-8") as fh:
        domain = fh.read().strip().lower()
    domain = re.sub(r"^https?://", "", domain).strip("/")
    return domain if re.fullmatch(r"[a-z0-9.-]+\.[a-z]{2,}", domain) else ""


DOMAIN = read_domain()


def canonical(path):
    """<link rel="canonical"> for path ('/' or 'articles/<slug>.html')."""
    if not DOMAIN:
        return ""
    return f'<link rel="canonical" href="https://{esc(DOMAIN)}/{path.lstrip("/")}">\n'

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

# Drop anything published more than 24 hours ago.
stories = [s for s in stories if parse_published(s["published"]) >= OLD_CUTOFF]

# Rank the edition by coverage: the more Chhattisgarh feeds carry a story, the
# higher it sits. Recency breaks ties. The ranking is internal and is never
# rendered on the homepage or on any article page.
stories.sort(key=lambda s: (len(s["sources"]), parse_published(s["published"])), reverse=True)
stories = stories[:50]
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


def source_label(name):
    """Just the portal name for the footer: no descriptions, no feed notes."""
    label = str(name).split(" \u2014 ")[0]
    label = re.sub(r"\s*\([^)]*\)\s*$", "", label).strip()
    return label or str(name)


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
{canonical}{adsense}
<link rel="stylesheet" href="{css}">
</head>
<body>
"""

# Homepage: masthead and a serially numbered plain-text list of clickable headlines.
html_parts = [HEAD.format(title="CG Sudhi", canonical=canonical(""), adsense=ADSENSE, css="style.css")]
MASTHEAD = (
    '<header class="masthead">'
    f'<h1><a href="{HOME}">CG Sudhi</a></h1>'
    "</header>"
)
TAGLINE = (
    '<div class="tagline"><p lang="en">The most decluttered and unbaised news '
    "curation exclusive to Chhattisgarh State</p></div>"
)

html_parts.append(MASTHEAD + "\n" + TAGLINE + '\n<main class="front-page">\n<ol class="headlines">')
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
def pager(position, total):
    """Previous Article / Next Article buttons following the homepage order."""
    prev_href = stories[position - 1]["slug"] + ".html" if position > 0 else ""
    next_href = (
        stories[position + 1]["slug"] + ".html" if position + 1 < total else ""
    )
    if prev_href:
        prev = f'<a class="pager-button" href="{esc(prev_href)}" rel="prev">Previous Article</a>'
    else:
        prev = '<span class="pager-button is-disabled" aria-disabled="true">Previous Article</span>'
    if next_href:
        nxt = f'<a class="pager-button" href="{esc(next_href)}" rel="next">Next Article</a>'
    else:
        nxt = '<span class="pager-button is-disabled" aria-disabled="true">Next Article</span>'
    return f'<nav class="pager" aria-label="Article navigation">\n{prev}\n{nxt}\n</nav>'


for position, story in enumerate(stories):
    # The footer carries only the source names, each hyperlinked to the article.
    src_items = "\n".join(
        f'<li><a href="{esc(src["url"])}" rel="noopener noreferrer">{esc(source_label(src["name"]))}</a></li>'
        for src in story["sources"]
    )
    body = render_blocks(story["body"])
    page = HEAD.format(
        title=esc(story["title"]) + " — CG Sudhi",
        canonical=canonical("articles/" + story["slug"] + ".html"),
        adsense=ADSENSE,
        css="../style.css",
    )
    page += f"""{MASTHEAD}
<main class="story">
<h2{lang_attr(story["title"])}>{esc(story["title"])}</h2>
<p class="dateline">Published {esc(story["published"])}</p>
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
{pager(position, len(stories))}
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
if DOMAIN:
    print(f"Custom domain (CNAME): {DOMAIN}")
else:
    print("No CNAME file: building for shrknt2580.github.io/sudhi/ (see GODADDY-SETUP.md).")
