# CG Sudhi

Chhattisgarh news, decluttered. The homepage lists every article's full Hindi
headline newest first with original publish date/time; each headline links to an
article page with a one-paragraph summary in Hindi followed by English, plus
previous/next navigation and links to the source pages.

Articles are sourced (full text, no images) from 11 Chhattisgarh news RSS
feeds, webscraping the article pages for feeds that only carry headlines.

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
- `about.html`, `contact.html`, `privacy-policy.html`, `disclaimer.html` —
  static pages at the site root, linked from the footer of every page.
  Maintained by hand; `build_site.py` does not regenerate them.

## Build

```sh
python3 fetch_feeds.py --dump   # inspect feed items (optional)
python3 build_site.py           # rebuild the whole site
```

The site is published at <https://cgsudhi.in/> via GitHub Pages
(also at <https://shrknt2580.github.io/sudhi/>). Domain setup details remain
in [GODADDY-SETUP.md](GODADDY-SETUP.md).
