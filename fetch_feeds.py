#!/usr/bin/env python3
"""Fetch Chhattisgarh news from the 11 source RSS feeds.

For each feed this script downloads the RSS XML and extracts the full
article text (no images). Feeds that only carry headlines or short
descriptions are marked NEEDS_SCRAPE: for those, the corresponding
article pages must be webscraped to obtain the full text before a
summary is written into seed_articles.py.

Usage: python3 fetch_feeds.py [--dump]   (--dump prints extracted text)
"""

import sys
import urllib.request
import xml.etree.ElementTree as ET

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


def fetch(url):
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=30) as resp:
        return resp.read().decode("utf-8", errors="replace")


def parse_items(xml_text):
    root = ET.fromstring(xml_text)
    items = []
    for item in root.iter("item"):
        title = item.findtext("title", "").strip()
        link = item.findtext("link", "").strip()
        pub = item.findtext("pubDate", "") or item.findtext("published", "")
        desc = item.findtext("description", "").strip()
        items.append({"title": title, "link": link, "pubDate": pub.strip(), "description": desc})
    return items


def main():
    dump = "--dump" in sys.argv
    for name, url, mode in FEEDS:
        print(f"\n=== {name} ({mode}) ===\n{url}")
        try:
            items = parse_items(fetch(url))
        except Exception as exc:  # noqa: BLE001 - report and continue
            print(f"  ERROR: {exc}")
            continue
        print(f"  {len(items)} items")
        if dump:
            for it in items[:5]:
                print(f"  - {it['pubDate']} | {it['title']}\n    {it['link']}\n    {it['description'][:300]}")


if __name__ == "__main__":
    main()
