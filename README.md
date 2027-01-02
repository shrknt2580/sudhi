# CG Sudhi

Daily Chhattisgarh news digest published at <https://cgsudhi.in/>
(GoDaddy domain on GitHub Pages; also at
<https://shrknt2580.github.io/sudhi/>).

## Edition

- Masthead centred at the top: **CG Sudhi**
- Typography: Times New Roman for English, Nirmala for Hindi.
- Warm white paper background (`#f8f3e6`) with a soft aged-edge vignette and a
  fine SVG-generated grain, fixed so text scrolls over the paper; every piece of
  text, including headlines and links, is newsprint black (`#1C1A17`).
- Device-responsive layout (mobile-first, with tablet and desktop breakpoints).
- Google AdSense loader (`ca-pub-9601105700237629`) inside `<head>` on the
  homepage and every article page.
- The masthead title is a link back to <https://shrknt2580.github.io/sudhi/>.
- Homepage-only sub-heading: "The most decluttered and unbaised news curation
  exclusive to Chhattisgarh State".
- Plain serially numbered, clickable **Hindi** headline list on the homepage,
  in full, ordered chronologically new to old, with the original publication
  date and time under each headline. No images anywhere.
- Similar reports across feeds are clubbed into one main article; its date/time
  is the earliest publication among the clubbed feeds, and every clubbed source
  is linked in the article footer.
- Each article page shows the headline as its header with the original
  publication date and time directly below it, and contains only a summary:
  exactly one Hindi summary paragraph first, then one English summary paragraph.
- Each article page ends with **Previous Article** / **Next Article** buttons
  that follow the homepage order (the first and last stories show the inactive
  side).
- Article footers contain only hyperlinked source articles.
- All previously posted articles are removed before a new edition is published,
  and stories older than 24 hours are also dropped on each rebuild.

## Chhattisgarh RSS feeds used

Only items published within the last 24 hours are taken; full text (no images)
of the clubbed reports is read to write each summary.

| No. | Source | Feed |
| --- | --- | --- |
| 1 | Haribhoomi (Chhattisgarh) | https://www.haribhoomi.com/state-local/chhattishgarh/feed/ |
| 2 | Dainik Bhaskar (Chhattisgarh) | https://www.bhaskar.com/rss-v1--category-1741.xml |
| 3 | IBC24 (Chhattisgarh) | https://www.ibc24.in/state/chhattisgarh/feed |
| 4 | Patrika (Chhattisgarh) | https://cms.patrika.com/googlefeed/blog/location/chhattisgarh-news |
| 5 | NaiDunia — Jagran (Chhattisgarh) | https://rss.jagran.com/naidunia/chhattisgarh.xml |
| 6 | Navbharat Times (Chhattisgarh) | https://navbharattimes.indiatimes.com/langapi/sitemap/gstandrssfeed/21236696.xml |
| 7 | Bansal News (Chhattisgarh) | https://bansalnews.com/rss/categories/chhattisgarh |
| 8 | Lalluram (Chhattisgarh) | https://lalluram.com/chhattisgarh-news/feed/ |
| 9 | Vistaar News (Chhattisgarh) | https://vistaarnews.com/category/chhattisgarh/feed/ |
| 10 | Navpradesh (Chhattisgarh) | https://navpradesh.com/chhattisgarh/ |
| 11 | Amar Ujala (Chhattisgarh) | https://www.amarujala.com/rss/chhattisgarh.xml |

Note for the 2 January 2027 edition: the Patrika RSS feed returned no items,
so its Chhattisgarh news page and the individual articles were scraped for
full text; Navpradesh's `/chhattisgarh/` page returned HTTP 500, so its main
`/feed/` was used instead.

## Build

`python3 build.py` reads `data.json`, purges `articles/`, drops entries older
than 24 hours, and regenerates `index.html` plus all article pages. Commit and
push to `main` to publish through GitHub Pages.

## Custom domain: cgsudhi.in on GoDaddy

The site is served from the GoDaddy domain `cgsudhi.in` while staying on
GitHub Pages: the repo-root `CNAME` file contains `cgsudhi.in`, and
GoDaddy DNS points `@` at GitHub Pages (`A`/`AAAA` records) with `www` as
a `CNAME` to `shrknt2580.github.io`. Full DNS table, GitHub Pages steps,
and troubleshooting are in [GODADDY-SETUP.md](GODADDY-SETUP.md).
`build.py` reads `CNAME` and adds matching `<link rel="canonical">` tags
(`https://cgsudhi.in/…`); without a `CNAME` file it builds unchanged for
`shrknt2580.github.io/sudhi/`.
