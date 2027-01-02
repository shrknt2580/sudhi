#!/usr/bin/env python3
"""Fetch Chhattisgarh news from the 11 source RSS feeds.

For each feed this script downloads the RSS/Atom XML and extracts the
full article text (no images). Feeds that only carry headlines or short
descriptions are marked NEEDS_SCRAPE: for those, the corresponding
article pages are webscraped to obtain the full text before a summary
is written into seed_articles.py.

Rules implemented:
  * No capping on the number of articles.
  * Articles older than 24 hours are skipped.
  * Articles already fetched previously (same source URL) are skipped.
  * Articles about the same exact news (same normalized headline) are
    merged: headline/date of the newer article kept, texts merged.
  * Full text only, no images (HTML stripped).
  * Supports RSS 2.0, Atom, and HTML listing pages (Navpradesh).

Usage:
  python3 fetch_feeds.py [--dump] [--json out.json] [--scrape]
  --dump   print extracted items
  --json   write fetched records to a JSON file
  --scrape also webscrape article pages for feeds with short descriptions
"""

import html as html_lib
import json
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime
from html.parser import HTMLParser

FEEDS = [
    ("Haribhoomi", "https://www.haribhoomi.com/state-local/chhattishgarh/feed/", "full-text"),
    ("Dainik Bhaskar", "https://www.bhaskar.com/rss-v1--category-1741.xml", "scrape"),
    ("IBC24", "https://www.ibc24.in/state/chhattisgarh/feed", "full-text"),
    ("Patrika", "https://cms.patrika.com/googlefeed/blog/location/chhattisgarh-news", "scrape"),
    ("Nai Dunia", "https://rss.jagran.com/naidunia/chhattisgarh.xml", "scrape"),
    ("Navbharat Times", "https://navbharattimes.indiatimes.com/langapi/sitemap/gstandrssfeed/21236696.xml", "scrape"),
    ("Bansal News", "https://bansalnews.com/rss/categories/chhattisgarh", "full-text"),
    ("Lalluram", "https://lalluram.com/chhattisgarh-news/feed/", "scrape"),
    ("Vistaar News", "https://vistaarnews.com/category/chhattisgarh/feed/", "full-text"),
    ("Navpradesh", "https://navpradesh.com/chhattisgarh/", "full-text"),
    ("Amar Ujala", "https://www.amarujala.com/rss/chhattisgarh.xml", "scrape"),
]

HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; CG Sudhi/1.0)"}
IST = timezone(timedelta(hours=5, minutes=30))
MIN_TEXT_LEN = 200  # shorter than this -> needs webscrape
STORE_FILE = "data/articles.jsonl"


def load_previously_fetched():
    """Load source URLs already fetched (to skip duplicates)."""
    seen = set()
    try:
        with open(STORE_FILE, encoding="utf-8") as fh:
            for line in fh:
                line = line.strip()
                if not line:
                    continue
                try:
                    rec = json.loads(line)
                except json.JSONDecodeError:
                    continue
                for s in rec.get("sources", []):
                    if s.get("url"):
                        seen.add(s["url"])
    except FileNotFoundError:
        pass
    return seen


def normalize_headline(headline):
    """Normalize headline for same-exact-news detection."""
    text = re.sub(r"\s+", " ", (headline or "").strip().lower())
    return text.strip(" .!?।:;\"'()[]")


def merge_same_news(items):
    """Merge fetched items about the same exact news.

    Keeps the headline/date of the newer item, merges texts, and
    combines source links.
    """
    groups = {}
    order = []
    for it in items:
        key = normalize_headline(it.get("title", ""))
        if key not in groups:
            groups[key] = it
            order.append(key)
        else:
            base = groups[key]
            newer = base if (base.get("published_at") or "") >= (it.get("published_at") or "") else it
            older = it if newer is base else base
            merged = dict(newer)
            merged["title"] = newer["title"]
            merged["published_at"] = newer.get("published_at")
            merged["pubDate"] = newer.get("pubDate")
            desc_a = (newer.get("description") or "").strip()
            desc_b = (older.get("description") or "").strip()
            if desc_b and desc_b not in desc_a and desc_a not in desc_b:
                merged["description"] = f"{desc_a} {desc_b}".strip()
            else:
                merged["description"] = desc_a if len(desc_a) >= len(desc_b) else desc_b
            merged["sources"] = [newer.get("link"), older.get("link")]
            merged["source"] = newer.get("source")
            groups[key] = merged
    return [groups[k] for k in order]


def fetch(url):
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=30) as resp:
        return resp.read().decode("utf-8", errors="replace")


def strip_html(text):
    """Remove tags/images, unescape entities, collapse whitespace."""
    if not text:
        return ""
    text = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", text, flags=re.S | re.I)
    text = re.sub(r"<img[^>]*>", " ", text, flags=re.I)
    text = re.sub(r"<[^>]+>", " ", text)
    text = html_lib.unescape(text)
    return re.sub(r"\s+", " ", text).strip()


def parse_date(raw):
    """Parse RFC822 / ISO8601 / Atom dates to aware datetime (IST)."""
    if not raw:
        return None
    raw = raw.strip()
    for fmt in ("%Y-%m-%dT%H:%M:%S%z", "%Y-%m-%dT%H:%M:%SZ", "%Y-%m-%d %H:%M:%S"):
        try:
            dt = datetime.strptime(raw, fmt)
            if dt.tzinfo is None:
                dt = dt.replace(tzinfo=IST)
            return dt.astimezone(IST)
        except ValueError:
            continue
    try:
        dt = parsedate_to_datetime(raw)
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=IST)
        return dt.astimezone(IST)
    except Exception:
        return None


def _local(tag):
    return tag.rsplit("}", 1)[-1]


def parse_items(xml_text):
    """Parse RSS 2.0 <item> and Atom <entry> elements."""
    root = ET.fromstring(xml_text)
    items = []
    for elem in root.iter():
        if _local(elem.tag) not in ("item", "entry"):
            continue
        fields = {}
        for child in elem:
            name = _local(child.tag)
            if name == "link" and child.get("href"):
                fields.setdefault("link", child.get("href").strip())
                continue
            text = (child.text or "").strip()
            if text:
                fields.setdefault(name, text)
        title = fields.get("title", "")
        link = fields.get("link", "")
        pub = fields.get("pubDate") or fields.get("published") or fields.get("updated") or fields.get("date") or ""
        desc = fields.get("description") or fields.get("summary") or fields.get("content") or ""
        if title and link:
            items.append({
                "title": strip_html(title),
                "link": link,
                "pubDate": pub,
                "description": strip_html(desc),
            })
    return items


class _TextExtractor(HTMLParser):
    """Collect <p> text from an article page (no images)."""

    def __init__(self):
        super().__init__()
        self.paras = []
        self._buf = None

    def handle_starttag(self, tag, attrs):
        if tag == "p":
            self._buf = []

    def handle_endtag(self, tag):
        if tag == "p" and self._buf is not None:
            text = re.sub(r"\s+", " ", "".join(self._buf)).strip()
            if len(text) > 20:
                self.paras.append(text)
            self._buf = None

    def handle_data(self, data):
        if self._buf is not None:
            self._buf.append(data)


def scrape_article(url):
    """Webscrape an article page for full text (no images)."""
    try:
        page_html = fetch(url)
    except Exception as exc:  # noqa: BLE001
        return f"  SCRAPE ERROR {url}: {exc}"
    parser = _TextExtractor()
    try:
        parser.feed(page_html)
    except Exception:
        pass
    return "\n".join(parser.paras)


def parse_listing_page(page_html, base_url):
    """Extract article links from an HTML listing page (e.g. Navpradesh)."""
    links = []
    for m in re.finditer(r'href="([^"]+)"[^>]*>([^<]{10,})</a>', page_html):
        href, text = m.group(1), strip_html(m.group(2))
        if href.startswith("/"):
            href = base_url.rstrip("/") + href
        if href.startswith("http") and text:
            links.append({"title": text, "link": href, "pubDate": "", "description": ""})
    return links


def main():
    dump = "--dump" in sys.argv
    do_scrape = "--scrape" in sys.argv
    json_out = None
    if "--json" in sys.argv:
        json_out = sys.argv[sys.argv.index("--json") + 1]

    cutoff = datetime.now(IST) - timedelta(hours=24)
    previously_fetched = load_previously_fetched()
    print(f"Previously fetched URLs: {len(previously_fetched)} (will be skipped)")
    all_records = []
    total_skipped = 0

    for name, url, mode in FEEDS:
        print(f"\n=== {name} ({mode}) ===\n{url}")
        try:
            raw = fetch(url)
        except Exception as exc:  # noqa: BLE001 - report and continue
            print(f"  ERROR: {exc}")
            continue

        # HTML listing page vs XML feed
        if raw.lstrip().lower().startswith("<!doctype") or raw.lstrip().lower().startswith("<html"):
            items = parse_listing_page(raw, url)
        else:
            try:
                items = parse_items(raw)
            except ET.ParseError:
                items = parse_listing_page(raw, url)

        kept = []
        skipped = 0
        for it in items:
            dt = parse_date(it["pubDate"])
            if dt is not None and dt < cutoff:
                continue  # older than 24 hours
            if it["link"] in previously_fetched:
                skipped += 1  # already fetched previously
                continue
            it["published_at"] = dt.isoformat() if dt else None
            it["source"] = name
            it["needs_scrape"] = len(it["description"]) < MIN_TEXT_LEN or mode == "scrape"
            if do_scrape and it["needs_scrape"]:
                it["full_text"] = scrape_article(it["link"])
            kept.append(it)

        total_skipped += skipped
        print(f"  {len(items)} items, {len(kept)} within 24h ({skipped} skipped as already fetched)")
        all_records.extend(kept)
        if dump:
            for it in kept[:5]:
                print(f"  - {it['pubDate']} | {it['title']}\n    {it['link']}\n    {it['description'][:300]}")
                if it.get("needs_scrape"):
                    print("    [NEEDS_SCRAPE: short description, fetch full text from article page]")

    before_merge = len(all_records)
    all_records = merge_same_news(all_records)
    if len(all_records) != before_merge:
        print(f"Merged same exact news: {before_merge} -> {len(all_records)}")
    all_records.sort(key=lambda r: r.get("published_at") or "", reverse=True)
    print(f"\nTotal within 24h: {len(all_records)} (no cap applied, {total_skipped} skipped as previously fetched)")
    if json_out:
        with open(json_out, "w", encoding="utf-8") as fh:
            json.dump(all_records, fh, ensure_ascii=False, indent=2)
        print(f"Wrote {json_out}")


if __name__ == "__main__":
    main()
