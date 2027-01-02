# CG Sudhi

Chhattisgarh news, decluttered. The homepage lists every article's full Hindi
headline newest first with original publish date/time; each headline links to an
article page with a one-paragraph summary in Hindi followed by English, plus
previous/next navigation and links to the source pages.

Articles are sourced (full text) from 11 Chhattisgarh news RSS feeds,
webscraping the article pages for feeds that only carry headlines. Every
article carries ONE image — the lead image the publisher itself designates
(`og:image`, JSON-LD or RSS `media:content`/`enclosure`) — shown next to the
Hindi headline on the homepage and at the top of the article page with full
credit and a link back to the publishing outlet.

## Files

- `seed_articles.py` — curated article records (headline, publish time,
  Hindi + English summaries, source URLs).
- `fetch_feeds.py` — downloads and parses the 11 RSS feeds.
- `build_site.py` — append-only build: merges records into
  `data/articles.jsonl` (never deletes previously published articles) and
  regenerates `index.html`, `page-*.html` and `articles/*.html`.
- `data/articles.jsonl` — append-only article store, one JSON object per line,
  newest first.
- `articles/` — one HTML page per article.
- `images/` — the lead image downloaded for each article, plus
  `pending.svg` (used only until an image has been retrieved).
- `.github/workflows/update-site.yml` — hourly job that attaches a lead image
  to any article without one, pulls the last 24 hours of all 11 feeds into a
  review artifact, rebuilds the site and commits the result.
- `about.html`, `contact.html`, `privacy-policy.html`, `disclaimer.html` —
  static pages at the site root, linked from the footer of every page.
  Maintained by hand; `build_site.py` does not regenerate them.

## Build

```sh
python3 fetch_feeds.py --dump              # inspect feed items (optional)
python3 fetch_feeds.py --backfill-images   # attach one lead image per article
python3 build_site.py                      # rebuild the whole site
```

Image retrieval needs outbound access to the publishers' servers. If the
machine running the build cannot reach them, the site still builds and shows
a neutral `images/pending.svg` card until the hourly GitHub Action (which does
have network access) attaches the real lead image.

The site is published at <https://cgsudhi.in/> via GitHub Pages
(also at <https://shrknt2580.github.io/sudhi/>). Domain setup details remain
in [GODADDY-SETUP.md](GODADDY-SETUP.md).
