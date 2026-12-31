# sudhi — news from cg

An English-language digest of Chhattisgarh news, published at
<https://shrknt2580.github.io/sudhi/>.

## What is here

* `index.html` — the front page: the top 20 Chhattisgarh stories of the day, ranked by how many
  state newsrooms carried each one. Also documents the methodology and the five feeds used.
* `articles/` — one standalone page per ranked story, in English, with a photograph from the
  source report and a footer listing every source with a direct hyperlink.
* `style.css` — the single shared stylesheet, so every article page has exactly the same format.
* `data.json` — the story data (headline, standfirst, image, body blocks, sources) that the pages
  are built from.
* `build.py` — regenerates `index.html` and every page in `articles/` from `data.json`:
  `python3 build.py`.

## The five Chhattisgarh feeds

| Outlet | Feed |
| --- | --- |
| Dainik Bhaskar (Chhattisgarh) | `https://www.bhaskar.com/rss-v1--category-1741.xml` |
| News18 Hindi (Chhattisgarh) | `https://hindi.news18.com/commonfeeds/v1/hin/rss/chhattisgarh/chhattisgarh.xml` |
| Lalluram (Chhattisgarh) | `https://lalluram.com/chhattisgarh-news/feed/` |
| Live Hindustan (Chhattisgarh / Raipur) | `https://api.livehindustan.com/feeds/rss/chhattisgarh/raipur/rssfeed.xml` |
| Haribhoomi (छत्तीसगढ़) | `https://www.haribhoomi.com/state-local/chhattishgarh/news` (section page; no public RSS) |

Jagran publishes no Chhattisgarh-specific RSS endpoint, ETV Bharat has no public Chhattisgarh feed,
and Patrika's former RSS endpoints are retired — all three were read through their Chhattisgarh
section pages and used as corroborating sources.

## Method

Headlines published in the twelve hours to 31 December 2026, 10:44 UTC were collected from the
feeds above, matched across outlets by subject, place and actors, and ranked by the number of
independent newsrooms carrying them. The top twenty were then read in full — primarily the Dainik
Bhaskar and Haribhoomi reports — and enriched with reporting from News18 Hindi, Live Hindustan,
Lalluram, Patrika, The Hindu, The Indian Express, PTI, The Times of India and Navbharat Times.
