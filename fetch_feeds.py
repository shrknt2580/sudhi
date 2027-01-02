#!/usr/bin/env python3
"""Fetch Chhattisgarh news from the 11 source RSS feeds.

For each feed this script downloads the RSS/Atom XML and extracts the
full article text together with ONE image per article. Feeds that only
carry headlines or short descriptions are marked NEEDS_SCRAPE: for
those, the corresponding article pages are webscraped to obtain the
full text and the lead image before a summary is written into
seed_articles.py.

Rules implemented:
  * No capping on the number of articles.
  * Articles older than 24 hours are skipped.
  * Articles already fetched previously (same source URL) are skipped.
  * Articles about the same exact news (same normalized headline) are
    merged: headline/date of the newer article kept, texts merged.
  * One image per article (RSS media:content / media:thumbnail /
    enclosure / JSON-LD / og:image / first in-content <img>), stored
    under images/ with the publisher credited as the image source.
  * Supports RSS 2.0, Atom, and HTML listing pages (Navpradesh).

Usage:
  python3 fetch_feeds.py [--dump] [--json out.json] [--scrape]
                         [--backfill-images] [--backfill-limit N]
  --dump             print extracted items
  --json             write fetched records to a JSON file
  --scrape           also webscrape article pages for full text
  --backfill-images  attach a lead image to every stored article in
                     data/articles.jsonl that does not have one yet
                     (run this on a machine with network access, e.g.
                     the GitHub Actions workflow)
  --backfill-limit   stop after N articles were given an image
"""

import html as html_lib
import json
import os
import re
import sys
import time
import hashlib
import urllib.error
import urllib.parse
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

# Feeds that hand back an empty channel are webscraped from their listing
# page instead, as the spec requires.
FALLBACK_LISTINGS = {
    "Patrika": "https://www.patrika.com/chhattisgarh-news",
}

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/122.0 Safari/537.36"
    ),
    "Accept-Language": "hi-IN,hi;q=0.9,en;q=0.8",
}

IMAGE_MAGIC = (b"\xff\xd8\xff", b"\x89PNG\r\n\x1a\n", b"GIF87a", b"GIF89a")
IST = timezone(timedelta(hours=5, minutes=30))
MIN_TEXT_LEN = 200  # shorter than this -> needs webscrape
STORE_FILE = "data/articles.jsonl"
IMAGE_DIR = "images"
MAX_IMAGE_BYTES = 3_000_000  # skip absurdly large files
POLITE_DELAY = 0.8  # seconds between article-page requests

# Images that are chrome, not news photography.
IMG_SKIP = re.compile(
    r"(?:^|[/_.-])("
    r"logo|logos|icon|icons|sprite|favicon|avatar|placeholder|blank|pixel|1x1|spacer"
    r"|share|shared|whatsapp|facebook|twitter|telegram|instagram|youtube"
    r"|ad|ads|advert|advertisement|banner|default|thumbnail-default"
    r")(?:[/_.-]|$)",
    re.I,
)


# --------------------------------------------------------------------------
# store helpers
# --------------------------------------------------------------------------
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


# --------------------------------------------------------------------------
# http
# --------------------------------------------------------------------------
# Feeds that hand back an empty channel are webscraped from their listing
# page instead, as the spec requires.
FALLBACK_LISTINGS = {
    "Patrika": "https://www.patrika.com/chhattisgarh-news",
}

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/122.0 Safari/537.36"
    ),
    "Accept-Language": "hi-IN,hi;q=0.9,en;q=0.8",
}

IMAGE_MAGIC = (b"\xff\xd8\xff", b"\x89PNG\r\n\x1a\n", b"GIF87a", b"GIF89a")

BROWSER_HEADERS = {
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "hi-IN,hi;q=0.9,en;q=0.8",
    "Upgrade-Insecure-Requests": "1",
    "Sec-Fetch-Dest": "document",
    "Sec-Fetch-Mode": "navigate",
    "Sec-Fetch-Site": "none",
    "Sec-Fetch-User": "?1",
    "Cache-Control": "no-cache",
}


def fetch(url, referer=None):
    headers = dict(HEADERS)
    if referer:
        headers["Referer"] = referer
    try:
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, timeout=30) as resp:
            return resp.read().decode("utf-8", errors="replace")
    except urllib.error.HTTPError as exc:
        if exc.code not in (403, 429):
            raise
        # Some publishers gate ridiculously on header shape; retry once as a
        # full browser navigation before giving up.
        retry = {**headers, **BROWSER_HEADERS}
        req = urllib.request.Request(url, headers=retry)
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


# --------------------------------------------------------------------------
# images
# --------------------------------------------------------------------------
def _clean_image_url(url, base_url):
    """Resolve, validate and de-cruft an image URL. '' when unusable."""
    if not url:
        return ""
    url = url.strip().strip("'\"")
    url = url.replace("\\/", "/").replace("\\u0026", "&")
    url = html_lib.unescape(url)
    if url.startswith("//"):
        url = "https:" + url
    elif url.startswith("/"):
        url = urllib.parse.urljoin(base_url, url)
    if not url.startswith("http"):
        return ""
    if url.startswith("data:") or url.lower().endswith(".svg"):
        return ""
    if IMG_SKIP.search(url):
        return ""
    return url


def image_from_xml(elem, base_url=""):
    """Pick one image from an RSS/Atom item element."""
    for el in elem.iter():
        name = el.tag.rsplit("}", 1)[-1]
        if name not in ("content", "thumbnail", "enclosure", "image", "link"):
            continue
        cand = el.get("url") or el.get("href") or ""
        etype = (el.get("type") or "").lower()
        medium = (el.get("medium") or "").lower()
        if not cand:
            continue
        if medium == "image" or etype.startswith("image") or name in ("thumbnail", "image"):
            url = _clean_image_url(cand, base_url)
            if url:
                return url
    return ""


def image_from_html(page_html, base_url):
    """Pick the lead image of an article page."""
    # 1. Open Graph / Twitter card — the publisher's own choice of lead image.
    for pattern in (
        r'<meta[^>]+property=["\']og:image(?::url)?["\'][^>]+content=["\']([^"\']+)',
        r'<meta[^>]+content=["\']([^"\']+)["\'][^>]+property=["\']og:image',
        r'<meta[^>]+name=["\']twitter:image["\'][^>]+content=["\']([^"\']+)',
        r'<link[^>]+rel=["\']image_src["\'][^>]+href=["\']([^"\']+)',
    ):
        m = re.search(pattern, page_html, re.I)
        if m:
            url = _clean_image_url(m.group(1), base_url)
            if url:
                return url
    # 2. JSON-LD image field.
    for block in re.findall(r'<script[^>]+application/ld\+json[^>]*>(.*?)</script>', page_html, re.S | re.I):
        m = re.search(r'"image"\s*:\s*(?:\{[^}]*"url"\s*:\s*)?"([^"]+)"', block)
        if m:
            url = _clean_image_url(m.group(1), base_url)
            if url:
                return url
    # 3. <source srcset> / <img srcset> inside picture or lazy-loading blocks.
    for m in re.finditer(r'(?:srcset|data-srcset)=["\']([^"\']+)["\']', page_html, re.I):
        for candidate in m.group(1).split(","):
            cand = candidate.strip().split(" ")[0]
            url = _clean_image_url(cand, base_url)
            if url:
                return url
    # 4. Any <img> on the page, in document order.
    for m in re.finditer(r'<img[^>]+(?:data-src|data-original|data-lazy-src|src)=["\']([^"\']+)["\']',
                         page_html, re.I):
        url = _clean_image_url(m.group(1), base_url)
        if url:
            return url
    return ""


def download_image(url, referer=""):
    """Download one image into images/ and return its site-relative path."""
    os.makedirs(IMAGE_DIR, exist_ok=True)
    ext = os.path.splitext(urllib.parse.urlparse(url).path)[1].lower()
    if ext not in (".jpg", ".jpeg", ".png", ".webp", ".gif"):
        ext = ".jpg"
    digest = hashlib.sha1(url.encode("utf-8")).hexdigest()[:16]
    name = f"{digest}{ext}"
    path = os.path.join(IMAGE_DIR, name)
    if os.path.exists(path) and os.path.getsize(path) > 1024:
        return f"{IMAGE_DIR}/{name}"
    headers = dict(HEADERS)
    headers["Accept"] = "image/avif,image/webp,image/png,image/jpeg,*/*"
    if referer:
        headers["Referer"] = referer
    try:
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, timeout=30) as resp:
            ctype = resp.headers.get("Content-Type", "").lower()
            data = resp.read(MAX_IMAGE_BYTES + 1)
            if not data or len(data) > MAX_IMAGE_BYTES:
                return ""
            looks_image = data.startswith(IMAGE_MAGIC) or data[:4] == b"RIFF"
            if "image" not in ctype and not looks_image:
                return ""
    except Exception as exc:  # noqa: BLE001
        print(f"  IMAGE ERROR {url}: {exc}")
        return ""
    with open(path, "wb") as fh:
        fh.write(data)
    return f"{IMAGE_DIR}/{name}"


def attach_image(item, portal, article_url, rss_image=""):
    """Store image fields on an item: local path, credit, credit link."""
    remote = rss_image
    if not remote:
        try:
            page_html = fetch(article_url, referer=portal_url(portal))
            remote = image_from_html(page_html, article_url)
        except Exception as exc:  # noqa: BLE001
            print(f"  SCRAPE IMAGE ERROR {article_url}: {exc}")
            remote = ""
    if not remote:
        return False
    local = download_image(remote, referer=article_url)
    item["image"] = local or remote
    item["image_url"] = remote
    item["image_credit"] = portal
    item["image_credit_url"] = article_url
    return True


def portal_url(portal):
    for name, url, _mode in FEEDS:
        if name == portal:
            return url
    return ""


# --------------------------------------------------------------------------
# feeds
# --------------------------------------------------------------------------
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
                "image_url_feed": image_from_xml(elem, link),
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


def scrape_article(url, portal=""):
    """Webscrape an article page for full text (no images)."""
    try:
        page_html = fetch(url, referer=portal_url(portal))
    except Exception as exc:  # noqa: BLE001
        return f"  SCRAPE ERROR {url}: {exc}"
    parser = _TextExtractor()
    try:
        parser.feed(page_html)
    except Exception:
        pass
    return "\n".join(parser.paras)


def channel_link(raw):
    """The <channel><link> of a feed — used when the feed has no items."""
    head = raw.split("<item")[0]
    m = re.search(r"<link>\s*(https?://[^<\s]+)\s*</link>", head)
    if not m:
        m = re.search(r'<link[^>]+href="([^"]+)"', head)
    return m.group(1).strip() if m else ""


def parse_json_feed(raw):
    """Parse a JSON feed / CMS endpoint into items (title, link, date)."""
    try:
        data = json.loads(raw)
    except Exception:
        return []
    found = []

    def walk(node):
        if isinstance(node, dict):
            link = node.get("url") or node.get("link") or node.get("permalink") or node.get("webUrl")
            title = node.get("title") or node.get("headline") or node.get("name")
            date = (node.get("published_at") or node.get("published") or node.get("pubDate")
                    or node.get("date") or node.get("created_at") or node.get("modified"))
            if isinstance(link, str) and isinstance(title, str) and link.startswith("http") and len(title) > 10:
                found.append({"title": strip_html(title), "link": link,
                              "pubDate": str(date or ""), "description": "",
                              "image_url_feed": ""})
            for value in node.values():
                walk(value)
        elif isinstance(node, list):
            for value in node:
                walk(value)

    walk(data)
    return found


def parse_listing_page(page_html, base_url):
    """Extract article links from an HTML listing page (e.g. Navpradesh)."""
    links = []
    for m in re.finditer(r'href="([^"]+)"[^>]*>([^<]{10,})</a>', page_html):
        href, text = m.group(1), strip_html(m.group(2))
        if href.startswith("/"):
            href = base_url.rstrip("/") + href
        if href.startswith("http") and text:
            links.append({"title": text, "link": href, "pubDate": "", "description": "",
                          "image_url_feed": ""})
    return links


# --------------------------------------------------------------------------
# image backfill for already published articles
# --------------------------------------------------------------------------
def backfill_images(limit=None):
    """Give every stored article one image, crediting the publisher."""
    if not os.path.exists(STORE_FILE):
        print(f"no {STORE_FILE} to backfill")
        return 0
    records = []
    with open(STORE_FILE, encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if line:
                records.append(json.loads(line))
    records.sort(key=lambda r: r.get("published_at") or "", reverse=True)

    filled = 0
    missing = 0
    for rec in records:
        current = rec.get("image") or ""
        if current.startswith("http"):
            # previously only hotlinked: repair the URL, then bring it in-house
            cleaned = _clean_image_url(current, rec.get("image_credit_url") or "")
            if cleaned and cleaned != current:
                rec["image"] = cleaned
                current = cleaned
                print(f"  image url repaired  {rec['id']} -> {cleaned}")
            local = download_image(current, referer=rec.get("image_credit_url") or "")
            if local:
                rec["image"] = local
                filled += 1
                print(f"  image ok  {rec['id']}  (downloaded from hotlink) -> {local}")
            continue
        if current and os.path.exists(current):
            continue
        if limit is not None and filled >= limit:
            break
        sources = rec.get("sources") or []
        if not sources:
            continue
        src = sources[0]
        item = {"image": ""}
        ok = False
        # Retry each source page until one yields an image.
        for src in sources:
            if attach_image(item, src.get("name", ""), src["url"]):
                rec["image"] = item["image"]
                rec["image_url"] = item.get("image_url", "")
                rec["image_credit"] = item.get("image_credit", src.get("name", ""))
                rec["image_credit_url"] = item.get("image_credit_url", src["url"])
                filled += 1
                ok = True
                print(f"  image ok  {rec['id']}  {src.get('name','')}  ->  {rec['image']}")
                break
            time.sleep(POLITE_DELAY)
        if not ok:
            missing += 1
            print(f"  no image  {rec['id']}  {sources[0].get('name','')}")

    with open(STORE_FILE, "w", encoding="utf-8") as fh:
        for rec in records:
            fh.write(json.dumps(rec, ensure_ascii=False) + "\n")
    print(f"\nbackfill: {filled} images attached, {missing} without an image, {len(records)} records")
    return filled


# --------------------------------------------------------------------------
# main
# --------------------------------------------------------------------------
def main():
    dump = "--dump" in sys.argv
    do_scrape = "--scrape" in sys.argv
    json_out = None
    if "--json" in sys.argv:
        json_out = sys.argv[sys.argv.index("--json") + 1]
    backfill_limit = None
    if "--backfill-limit" in sys.argv:
        backfill_limit = int(sys.argv[sys.argv.index("--backfill-limit") + 1])

    if "--backfill-images" in sys.argv:
        backfill_images(backfill_limit)
        if "--only-backfill" in sys.argv:
            return

    cutoff = datetime.now(IST) - timedelta(hours=24)
    previously_fetched = load_previously_fetched()
    print(f"Previously fetched URLs: {len(previously_fetched)} (will be skipped)")
    all_records = []
    total_skipped = 0
    feed_errors = []

    for name, url, mode in FEEDS:
        print(f"\n=== {name} ({mode}) ===\n{url}")
        try:
            raw = fetch(url)
        except Exception as exc:  # noqa: BLE001 - report and continue
            print(f"  ERROR: {exc}")
            feed_errors.append(f"{name}: {exc}")
            continue

        # HTML listing page vs XML feed
        head = raw.lstrip()[:200].lower()
        if head.startswith("<!doctype") or head.startswith("<html"):
            items = parse_listing_page(raw, url)
        elif head.startswith("[") or head.startswith("{"):
            items = parse_json_feed(raw)
        else:
            try:
                items = parse_items(raw)
            except ET.ParseError:
                items = []
            if not items:
                items = parse_json_feed(raw) or parse_listing_page(raw, url)

        if not items:
            # Feed reachable but empty (e.g. Patrika's CMS google-feed):
            # webscrape the corresponding listing page instead.
            listing = channel_link(raw) or FALLBACK_LISTINGS.get(name, "")
            if listing and listing != url:
                print(f"  feed carried no items -> webscraping the listing page {listing}")
                try:
                    items = parse_listing_page(fetch(listing, referer=url), listing)
                    print(f"  listing page yielded {len(items)} links")
                except Exception as exc:  # noqa: BLE001
                    print(f"  LISTING ERROR: {exc}")
                    items = []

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
                it["full_text"] = scrape_article(it["link"], name)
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
    if feed_errors:
        print(f"Feeds that could not be reached: {len(feed_errors)}")
        for err in feed_errors:
            print(f"  - {err}")
    if json_out:
        os.makedirs(os.path.dirname(json_out) or ".", exist_ok=True)
        with open(json_out, "w", encoding="utf-8") as fh:
            json.dump(all_records, fh, ensure_ascii=False, indent=2)
        print(f"Wrote {json_out}")


if __name__ == "__main__":
    main()
