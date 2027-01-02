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
- Plain serially numbered, clickable headline list on the homepage, no images anywhere.
- The edition is ordered by how many Chhattisgarh feeds carry each story; neither
  the ranking nor its criterion is ever shown on the site.
- Each article page shows the original publication date and time directly below
  the headline, and ends with **Previous Article** / **Next Article** buttons that
  follow the homepage order (the first and last stories show the inactive side).
- Each article page presents exactly one Hindi summary paragraph first, one
  English summary paragraph next, and then the full report.
- Article footers contain only hyperlinked source articles.
- Stories older than 24 hours are removed on each rebuild.

## Chhattisgarh RSS feeds used

| No. | Source | Feed |
| --- | --- | --- |
| 1 | Dainik Bhaskar (Chhattisgarh) | https://www.bhaskar.com/rss-v1--category-1741.xml |
| 2 | News18 Hindi (Chhattisgarh) | https://hindi.news18.com/commonfeeds/v1/hin/rss/chhattisgarh/chhattisgarh.xml |
| 3 | Lalluram (Chhattisgarh) | https://lalluram.com/chhattisgarh-news/feed/ |
| 4 | Live Hindustan (Chhattisgarh / Raipur) | https://api.livehindustan.com/feeds/rss/chhattisgarh/raipur/rssfeed.xml |
| 5 | Haribhoomi (Hindi; CG items filtered from the full-text feed) | https://www.haribhoomi.com/feed/ |
| 6 | NaiDunia — Jagran (Chhattisgarh / Raipur) | http://rss.jagran.com/naidunia/chhattisgarh/raipur.xml |
| 7 | IBC24 (Chhattisgarh) | https://www.ibc24.in/chhattisgarh/feed/ |

Corroborating CG-specific feed also monitored: UNA MPCG
(<https://una.news/rss/category/chhattisgarh>). Full articles from Dainik
Bhaskar and Haribhoomi are pulled directly from their RSS-linked story pages.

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
