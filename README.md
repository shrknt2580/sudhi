# CG Sudhi — news from Chhattisgarh

A digest of Chhattisgarh news, published at <https://shrknt2580.github.io/sudhi/>.
The masthead is set in the serif manner of an Indian national newspaper.

## What is here

* `index.html` — the front page. Articles follow one below the other,
  beginning with the first article directly under the masthead. There is
  no contents list. Each article on the front page shows its photograph
  first, its headline directly below the photograph — the headline is a
  link to the article's own page — and its Hindi summary directly below
  the headline.
* `articles/` — one standalone page per article, in exactly the same
  format: headline, standfirst, byline, photograph with caption, a detailed
  summary in Hindi followed immediately by a detailed summary paragraph in
  English, a key-facts box, the sectioned body, and a sources footer with a
  hyperlink to every original report.
* `style.css` — the single shared stylesheet, so every article page has
  exactly the same format.
* `data.json` — the story data (headline, standfirst, image, Hindi and
  English summaries, body blocks, sources) that the pages are built from.
* `build.py` — regenerates `index.html` and every page in `articles/` from
  `data.json`: `python3 build.py`. The build clears `articles/` first, so
  article pages from an earlier edition are removed from publication.

## The seven Chhattisgarh feeds

| Outlet | Feed |
| --- | --- |
| Dainik Bhaskar (Chhattisgarh) | `https://www.bhaskar.com/rss-v1--category-1741.xml` |
| News18 Hindi (Chhattisgarh) | `https://hindi.news18.com/commonfeeds/v1/hin/rss/chhattisgarh/chhattisgarh.xml` |
| Lalluram (Chhattisgarh) | `https://lalluram.com/chhattisgarh-news/feed/` |
| Live Hindustan (Chhattisgarh / Raipur) | `https://api.livehindustan.com/feeds/rss/chhattisgarh/raipur/rssfeed.xml` |
| Haribhoomi (छत्तीसगढ़) | `https://www.haribhoomi.com/state-local/chhattishgarh/news` (section page; no public RSS endpoint was found, so the Chhattisgarh section page is used as the feed) |
| NaiDunia — Jagran (Chhattisgarh / Raipur) | `http://rss.jagran.com/naidunia/chhattisgarh/raipur.xml` |
| IBC24 (Chhattisgarh) | `https://www.ibc24.in/chhattisgarh/feed/` |

Patrika's Chhattisgarh desk was also read as a corroborating source.
Jagran publishes no separate Chhattisgarh-specific RSS endpoint beyond
NaiDunia's, and ETV Bharat has no public Chhattisgarh feed.

## Method

Headlines published in the twelve hours to 31 December 2026, 11:55 UTC were
collected from the seven feeds above. Headlines reporting the same story
were matched across outlets by subject, place and actors. Fifty articles
are published, one below the other on the front page. Full reports were
read for each article — primarily the Dainik Bhaskar and Haribhoomi
reports reached through the feeds above — and enriched, where they added
verified detail, with News18 Hindi, Live Hindustan, Lalluram, NaiDunia,
Patrika, IBC24 and national reporting. Every article carries one
photograph from its source report. On each article page — the homepage
carries no source list — the footer prints its source list with direct
links to the original reports.
