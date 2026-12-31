#!/usr/bin/env python3
"""Builds the Sudhi Chhattisgarh news site from data.json.

Every article page is generated from the same template so that the format is
identical across all 20 stories: header, breadcrumb, headline, standfirst,
byline, hero image with caption, key-facts box, sectioned body, coverage note,
and a sources footer with hyperlinks to the original reports.
"""
import html
import json
import os
import re
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = "https://shrknt2580.github.io/sudhi/"
EDIT_DATE = "31 December 2026, 16:30 UTC"

with open(os.path.join(ROOT, "data.json"), encoding="utf-8") as fh:
    STORIES = json.load(fh)


def esc(text):
    """Escape for HTML text nodes, keeping quotes readable."""
    return (text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))


def attr(text):
    """Escape for use inside a double-quoted attribute."""
    return esc(text).replace('"', "&quot;")


def slug_for(story):
    return f"{story['rank']:02d}-{story['slug']}"


def page_head(title, description, canonical):
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{attr(description)}">
<link rel="canonical" href="{attr(canonical)}">
<link rel="stylesheet" href="../style.css">
</head>
<body>
<header class="site">
  <div class="wrap">
    <div class="brand"><a href="../index.html">SUDHI</a></div>
    <div class="tag">Chhattisgarh news, in English &mdash; compiled from the state&rsquo;s leading Hindi newsrooms</div>
    <nav class="top">
      <a href="../index.html">Top 20 stories</a>
      <a href="../index.html#method">How we ranked</a>
      <a href="../index.html#feeds">Feeds used</a>
    </nav>
  </div>
</header>
<main class="wrap">
"""


def page_foot():
    return f"""</main>
<footer class="site">
  <div class="wrap">
    <p><strong>Sudhi</strong> &mdash; an English-language digest of Chhattisgarh news. Summaries are prepared from the
    reporting of the outlets listed in each article; follow the links to read the original Hindi reports in full.</p>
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


def render_article(story, total):
    slug = slug_for(story)
    canonical = f"{SITE}articles/{slug}.html"
    deeper = ""
    if story["rank"] < total:
        nxt = STORIES[story["rank"]]
        deeper = (
            f'<p class="note">Next in the ranking: '
            f'<a href="{slug_for(nxt)}.html">#{nxt["rank"]} {esc(nxt["title"])}</a></p>'
        )
    prev = ""
    if story["rank"] > 1:
        prv = STORIES[story["rank"] - 2]
        prev = (
            f'<p class="note">Previous: '
            f'<a href="{slug_for(prv)}.html">#{prv["rank"]} {esc(prv["title"])}</a></p>'
        )

    sources = "\n".join(
        f'<li><a href="{attr(s["url"])}" rel="nofollow noopener">{esc(s["name"])}</a></li>'
        for s in story["sources"]
    )

    return page_head(
        f"{story['title']} - Sudhi",
        story["dek"],
        canonical,
    ) + f"""<p class="breadcrumb"><a href="../index.html">Home</a> &rsaquo; <a href="../index.html#stories">Chhattisgarh</a> &rsaquo; Story #{story['rank']}</p>
<article>
  <p class="breadcrumb" style="margin:0 0 4px">Coverage rank #{story['rank']} of {total}</p>
  <h1 class="headline">{esc(story['title'])}</h1>
  <p class="dek">{esc(story['dek'])}</p>
  <div class="byline">
    <strong>Sudhi newsdesk</strong> &nbsp;|&nbsp; Published {esc(story['published'])} &nbsp;|&nbsp;
    Translated and summarised from Hindi-language reporting
  </div>
  <figure class="hero">
    <img src="{attr(story['image'])}" alt="{attr(story['title'])}" loading="eager">
    <figcaption>{esc(story['caption'])}</figcaption>
  </figure>
  {render_body(story['body'])}
  <div class="coverage">
    <strong>Coverage:</strong> {esc(story['coverage'])}<br>
    <strong>Ranked #{story['rank']} of {total}:</strong> these are the Chhattisgarh feeds that carried this story inside the
    twelve-hour window to 31 December 2026, 10:44 UTC. The more feeds a headline appeared in, the higher it sits on
    the <a href="../index.html#method">coverage chart</a>.
  </div>
  <section class="sources">
    <h2>Sources</h2>
    <ul>
{sources}
    </ul>
  </section>
  <div style="margin-top:22px">
    {prev}
    {deeper}
  </div>
</article>
""" + page_foot()


FEEDS = [
    ("Dainik Bhaskar &mdash; Chhattisgarh", "https://www.bhaskar.com/rss-v1--category-1741.xml",
     "National Chhattisgarh feed; last build 31 Dec 2026, 10:44 UTC"),
    ("News18 Hindi &mdash; Chhattisgarh", "https://hindi.news18.com/commonfeeds/v1/hin/rss/chhattisgarh/chhattisgarh.xml",
     "State-wide feed; last build 31 Dec 2026, 16:18 IST"),
    ("Lalluram &mdash; Chhattisgarh", "https://lalluram.com/chhattisgarh-news/feed/",
     "Chhattisgarh-only WordPress feed"),
    ("Live Hindustan &mdash; Chhattisgarh / Raipur", "https://api.livehindustan.com/feeds/rss/chhattisgarh/raipur/rssfeed.xml",
     "State capital and Chhattisgarh feed"),
    ("Haribhoomi &mdash; छत्तीसगढ़ (section feed)", "https://www.haribhoomi.com/state-local/chhattishgarh/news",
     "No public RSS endpoint found; the Chhattisgarh section page is used as the feed"),
]


def render_index():
    items = "\n".join(
        f"""      <li>
        <div class="rank-num">{s['rank']}</div>
        <div>
          <h3><a href="articles/{slug_for(s)}.html">{esc(s['title'])}</a></h3>
          <p style="margin:0 0 4px">{esc(s['dek'])}</p>
          <div class="rank-meta">{esc(s['coverage'])}</div>
        </div>
      </li>"""
        for s in STORIES
    )
    feed_rows = "\n".join(
        f'      <tr><td>{name}</td><td><a href="{attr(url)}">{esc(url)}</a></td><td>{note}</td></tr>'
        for name, url, note in FEEDS
    )
    canonical = SITE
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Sudhi &mdash; Chhattisgarh News in English: Top 20 Stories</title>
<meta name="description" content="The 20 most widely covered Chhattisgarh news stories from the twelve hours to 31 December 2026, ranked by how many state outlets carried them.">
<link rel="canonical" href="{canonical}">
<link rel="stylesheet" href="style.css">
</head>
<body>
<header class="site">
  <div class="wrap">
    <div class="brand"><a href="index.html">SUDHI</a></div>
    <div class="tag">Chhattisgarh news, in English &mdash; compiled from the state&rsquo;s leading Hindi newsrooms</div>
    <nav class="top">
      <a href="#stories">Top 20 stories</a>
      <a href="#method">How we ranked</a>
      <a href="#feeds">Feeds used</a>
    </nav>
  </div>
</header>
<main class="wrap">
  <p class="breadcrumb">Chhattisgarh &middot; Edition of 31 December 2026</p>
  <h1 class="headline">Chhattisgarh&rsquo;s most-covered stories of the day</h1>
  <p class="dek">Twenty stories, ranked by confluence: the more Chhattisgarh newsrooms ran a headline in the
  twelve hours to 10:44 UTC on 31 December 2026, the higher it appears. Each entry is published as a full
  article in English with the original source links in its footer.</p>
  <div class="byline"><strong>Sudhi newsdesk</strong> &nbsp;|&nbsp; Compiled {EDIT_DATE} &nbsp;|&nbsp;
  20 articles from 5 Chhattisgarh feeds plus corroborating national outlets</div>

  <section id="stories">
    <h2>Ranked by coverage</h2>
    <ul class="rank-list">
{items}
    </ul>
  </section>

  <section id="method">
    <h2>How the ranking was built</h2>
    <p>Headlines published in the twelve hours to 31 December 2026, 10:44 UTC were collected from five
    Chhattisgarh-only feeds. Each headline was matched across outlets by subject, place and actors, and the
    number of independent newsrooms carrying the story became its coverage score. Where two outlets carried
    different developments of the same running story &mdash; the Assembly vandalism arrests, for example &mdash;
    they were grouped as one event. Ties were broken by the recency and specificity of the reporting.</p>
    <p>Full reports were then read for the top twenty: primarily the Dainik Bhaskar and Haribhoomi articles,
    supplemented with News18 Hindi, Live Hindustan, Lalluram and Patrika copy, and with national reporting
    from The Hindu, The Indian Express, PTI, The Times of India and Navbharat Times where it added verified
    detail. Every article prints its own source list with direct links.</p>
  </section>

  <section id="feeds">
    <h2>The five Chhattisgarh feeds</h2>
    <table class="feeds">
      <thead><tr><th>Outlet</th><th>Feed</th><th>Notes</th></tr></thead>
      <tbody>
{feed_rows}
      </tbody>
    </table>
    <p class="note">Jagran, ETV Bharat and Patrika were checked as well. Jagran publishes no
    Chhattisgarh-specific RSS endpoint, ETV Bharat&rsquo;s Chhattisgarh coverage has no public feed, and Patrika&rsquo;s
    former RSS endpoints are retired, so those three were read through their Chhattisgarh section pages and used
    as corroborating sources.</p>
  </section>
</main>
<footer class="site">
  <div class="wrap">
    <p><strong>Sudhi</strong> &mdash; an English-language digest of Chhattisgarh news. Summaries are prepared from the
    reporting of the outlets credited in each article; follow the links to read the original Hindi reports in full.</p>
    <p>Compiled {EDIT_DATE}. Published on <a href="{SITE}">{SITE}</a>.</p>
  </div>
</footer>
</body>
</html>
"""


def main():
    os.makedirs(os.path.join(ROOT, "articles"), exist_ok=True)
    for story in STORIES:
        path = os.path.join(ROOT, "articles", slug_for(story) + ".html")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(render_article(story, len(STORIES)))
    with open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8") as fh:
        fh.write(render_index())
    print(f"wrote {len(STORIES)} articles + index.html")


if __name__ == "__main__":
    main()
