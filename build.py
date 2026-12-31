#!/usr/bin/env python3
"""Builds the CG Sudhi Chhattisgarh news site from data.json.

The front page places every article one below the other, beginning with
the first article directly under the masthead. On the homepage each
article shows its photograph first, the headline directly below the
photograph, and the Hindi summary directly below the headline; the
headline links to the article's own page.

Each article page, under articles/, keeps exactly the same format as
the previous articles: headline, standfirst, byline, hero image with
caption, a Hindi summary followed by an English summary paragraph, a
key-facts box, sectioned body, and a sources footer with hyperlinks to
the original reports. The homepage carries no sources footer.

Running the build clears the articles folder first, so pages from an
earlier edition do not remain published.
"""
import html
import json
import os
import re
from glob import glob

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = "https://shrknt2580.github.io/sudhi/"
EDIT_DATE = "31 December 2026, 11:55 UTC (17:25 IST)"
EDITION_LINE = "Raipur &middot; Thursday, 31 December 2026"

with open(os.path.join(ROOT, "data.json"), encoding="utf-8") as fh:
    STORIES = json.load(fh)


def esc(text):
    """Escape for HTML text nodes, keeping quotes readable."""
    return (text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))


def attr(text):
    """Escape for use inside a double-quoted attribute."""
    return esc(text).replace('"', "&quot;")


def page_head(title, description, canonical, css_href):
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{attr(description)}">
<link rel="canonical" href="{attr(canonical)}">
<link rel="stylesheet" href="{css_href}">
</head>
<body>
<header class="site">
  <div class="wrap">
    <div class="edition-line"><span>{EDITION_LINE}</span><span>Chhattisgarh Edition</span></div>
    <div class="brand"><a href="{'../index.html' if css_href.startswith('..') else 'index.html'}">CG Sudhi</a></div>
    <div class="tag">Chhattisgarh news &mdash; compiled from the state&rsquo;s leading Hindi newsrooms</div>
  </div>
</header>
<main class="wrap">
"""


def page_foot():
    return f"""</main>
<footer class="site">
  <div class="wrap">
    <p><strong>CG Sudhi</strong> &mdash; a digest of Chhattisgarh news. Each article begins with a summary in Hindi,
    followed by a summary in English. Summaries are prepared from the reporting of the outlets listed in
    each article; follow the links there to read the original Hindi reports in full.</p>
    <p>Compiled {EDIT_DATE}. Published on <a href="{SITE}">{SITE}</a>.</p>
  </div>
</footer>
</body>
</html>
"""


def render_body(blocks):
    out = []
    for kind, value in blocks:
        if kind == "h":
            out.append(f"<h2>{esc(value)}</h2>")
        elif kind == "p":
            out.append(f"<p>{esc(value)}</p>")
        elif kind == "key":
            chunks = []
            for item in value:
                chunks.append(f"<strong>{esc(item)}</strong>" if re.match(r"^[₹0-9]", item) else esc(item))
            out.append(
                '<div class="box"><h2>Key facts</h2><p>'
                + " ".join(chunks)
                + "</p></div>"
            )
    return "\n".join(out)


def render_article_block(story):
    sources = "\n".join(
        f'<li><a href="{attr(s["url"])}" rel="nofollow noopener">{esc(s["name"])}</a></li>'
        for s in story["sources"]
    )
    return f"""<article class="front-article" id="{attr(story['slug'])}">
  <h1 class="headline">{esc(story['title'])}</h1>
  <p class="dek">{esc(story['dek'])}</p>
  <div class="byline">
    <strong>CG Sudhi newsdesk</strong> &nbsp;|&nbsp; Published {esc(story['published'])} &nbsp;|&nbsp;
    Translated and summarised from Hindi-language reporting
  </div>
  <figure class="hero">
    <img src="{attr(story['image'])}" alt="{attr(story['title'])}" loading="lazy">
    <figcaption>{esc(story['caption'])}</figcaption>
  </figure>
  <p class="summary-label" lang="hi">सारांश</p>
  <p class="summary-hi" lang="hi">{esc(story['hindi_summary'])}</p>
  <p class="summary-label">Summary</p>
  <p class="summary-en">{esc(story['english_summary'])}</p>
  {render_body(story['body'])}
  <section class="sources">
    <h2>Sources</h2>
    <ul>
{sources}
    </ul>
  </section>
</article>"""


def render_front_block(story):
    """Homepage item: photograph, clickable headline below it, Hindi
    summary directly below the headline. One article below the other."""
    slug = story["slug"]
    return f"""<article class="front-article front-item" id="{attr(slug)}">
  <figure class="hero">
    <img src="{attr(story['image'])}" alt="{attr(story['title'])}" loading="lazy">
  </figure>
  <h2 class="headline"><a href="articles/{attr(slug)}.html">{esc(story['title'])}</a></h2>
  <p class="summary-hi" lang="hi">{esc(story['hindi_summary'])}</p>
</article>"""


def render_article_page(story, index):
    slug = story["slug"]
    canonical = f"{SITE}articles/{slug}.html"
    nav = []
    if index > 0:
        prv = STORIES[index - 1]
        nav.append(
            f'<p class="note">Previous article: '
            f'<a href="{prv["slug"]}.html">{esc(prv["title"])}</a></p>'
        )
    if index < len(STORIES) - 1:
        nxt = STORIES[index + 1]
        nav.append(
            f'<p class="note">Next article: '
            f'<a href="{nxt["slug"]}.html">{esc(nxt["title"])}</a></p>'
        )
    nav_html = ""
    if nav:
        nav_html = '<div style="margin-top:22px">\n    ' + "\n    ".join(nav) + "\n  </div>"
    return page_head(
        f"{story['title']} - CG Sudhi",
        story["dek"],
        canonical,
        "../style.css",
    ) + render_article_block(story) + "\n" + nav_html + "\n" + page_foot()


def render_index():
    articles = "\n".join(render_front_block(story) for story in STORIES)
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>CG Sudhi &mdash; Chhattisgarh News</title>
<meta name="description" content="CG Sudhi: Chhattisgarh news of 31 December 2026. On the front page each article shows its photograph, its headline and a detailed summary in Hindi; the headline leads to the full article with a summary in English, key facts and sources.">
<link rel="canonical" href="{SITE}">
<link rel="stylesheet" href="style.css">
</head>
<body>
<header class="site">
  <div class="wrap">
    <div class="edition-line"><span>{EDITION_LINE}</span><span>Chhattisgarh Edition</span></div>
    <div class="brand"><a href="index.html">CG Sudhi</a></div>
    <div class="tag">Chhattisgarh news &mdash; compiled from the state&rsquo;s leading Hindi newsrooms</div>
  </div>
</header>
<main class="wrap">
{articles}
</main>
<footer class="site">
  <div class="wrap">
    <p><strong>CG Sudhi</strong> &mdash; a digest of Chhattisgarh news. Each headline above leads to its full
    article, with a summary in English, key facts and other details following the Hindi summary.</p>
    <p>Compiled {EDIT_DATE}. Published on <a href="{SITE}">{SITE}</a>.</p>
  </div>
</footer>
</body>
</html>
"""


def main():
    articles_dir = os.path.join(ROOT, "articles")
    os.makedirs(articles_dir, exist_ok=True)
    # Clear pages from earlier editions so stale articles are not published.
    for path in glob(os.path.join(articles_dir, "*.html")):
        os.remove(path)
    for index, story in enumerate(STORIES):
        path = os.path.join(articles_dir, story["slug"] + ".html")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(render_article_page(story, index))
    with open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8") as fh:
        fh.write(render_index())
    print(f"wrote {len(STORIES)} articles + index.html")


if __name__ == "__main__":
    main()
