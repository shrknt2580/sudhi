# CG Sudhi

Daily Chhattisgarh news digest published at <https://shrknt2580.github.io/sudhi/>.

## Edition

- Masthead centred at the top: **CG Sudhi**
- Typography: Times New Roman for English, Nirmala for Hindi.
- Newsprint-paper texture background; all text black and all clickable links grey.
- Device-responsive layout (mobile-first, with tablet and desktop breakpoints).
- Plain serially numbered, clickable headline list on the homepage, no images anywhere.
- Each article page presents one Hindi summary paragraph first, one English
  summary paragraph next, and then the full report.
- Article footers contain only hyperlinked source articles and the
  **flag the article** button. The button opens a popup with "Name",
  "E-Mail ID", and "Please explain the issue.", which composes an email to
  `shrknt2580@gmail.com` (sent from the connected Gmail account
  `217ramashray@gmail.com` when the visitor's mail client uses that account).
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
