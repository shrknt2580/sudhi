#!/usr/bin/env python3
"""Build the CG Sudhi front page and article pages from data.json."""
import html
import json
import os
import re
import shutil
from datetime import datetime, timedelta, timezone

ROOT = os.path.dirname(os.path.abspath(__file__))
ARTICLES = os.path.join(ROOT, "articles")
DATA = os.path.join(ROOT, "data.json")

# Cutoff for removing stories older than 24 hours at edition build time.
def parse_published(value):
    first = value.split(" (")[0]
    return datetime.strptime(first, "%d %B %Y, %H:%M UTC").replace(tzinfo=timezone.utc)

NOW = datetime.now(timezone.utc)
OLD_CUTOFF = NOW - timedelta(hours=24)
WINDOW_START = NOW - timedelta(hours=12)

with open(DATA, encoding="utf-8") as fh:
    stories = json.load(fh)

stories = [s for s in stories if parse_published(s["published"]) >= OLD_CUTOFF]
stories = sorted(stories, key=lambda s: parse_published(s["published"]), reverse=True)

with open(DATA, "w", encoding="utf-8") as fh:
    json.dump(stories, fh, ensure_ascii=False, indent=2)

if os.path.isdir(ARTICLES):
    shutil.rmtree(ARTICLES)
os.makedirs(ARTICLES)


def esc(text):
    return html.escape(str(text), quote=True)


def devanagari(text):
    return bool(re.search(r"[\u0900-\u097F]", text))


def lang_attr(text):
    return ' lang="hi" class="hi"' if devanagari(text) else ' lang="en"'


def render_blocks(blocks):
    out = []
    for item in blocks:
        kind, value = item[0], item[1]
        if kind == "h":
            out.append(f"<h2{lang_attr(value)}>{esc(value)}</h2>")
        elif kind == "key":
            for point in value:
                out.append(f"<p{lang_attr(point)}>{esc(point)}</p>")
        elif kind == "ul":
            out.append("<ul>" + "".join(f"<li{lang_attr(x)}>{esc(x)}</li>" for x in value) + "</ul>")
        else:
            out.append(f"<p{lang_attr(value)}>{esc(value)}</p>")
    return "\n".join(out)


HEAD = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<link rel="stylesheet" href="{css}">
</head>
<body>
"""

FLAG_HTML = """
<div id="flag-window" class="flag-window" hidden role="dialog" aria-modal="true" aria-labelledby="flag-heading">
  <div class="flag-box">
    <h2 id="flag-heading">flag the article</h2>
    <form id="flag-form">
      <label for="flag-name">Name</label>
      <input id="flag-name" name="name" type="text" required>
      <label for="flag-email">E-Mail ID</label>
      <input id="flag-email" name="email" type="email" required>
      <label for="flag-issue">Please explain the issue.</label>
      <textarea id="flag-issue" name="issue" rows="5" required></textarea>
      <div class="flag-actions">
        <button type="submit">Send</button>
        <button type="button" id="flag-cancel">Cancel</button>
      </div>
      <p id="flag-status" class="flag-status" aria-live="polite"></p>
    </form>
  </div>
</div>
<script>
(function () {
  var btn = document.getElementById('flag-button');
  var win = document.getElementById('flag-window');
  var cancel = document.getElementById('flag-cancel');
  var form = document.getElementById('flag-form');
  var status = document.getElementById('flag-status');
  if (!btn || !win) return;
  btn.addEventListener('click', function () {
    win.hidden = false;
    status.textContent = '';
    document.getElementById('flag-name').focus();
  });
  cancel.addEventListener('click', function () { win.hidden = true; });
  win.addEventListener('click', function (e) { if (e.target === win) win.hidden = true; });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' && !win.hidden) win.hidden = true;
  });
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var name = document.getElementById('flag-name').value.trim();
    var email = document.getElementById('flag-email').value.trim();
    var issue = document.getElementById('flag-issue').value.trim();
    var subject = encodeURIComponent('Flag the article: ' + document.title);
    var body = encodeURIComponent(
      'Name: ' + name + '\\n' +
      'E-Mail ID: ' + email + '\\n' +
      'Please explain the issue.: ' + issue + '\\n\\n' +
      'Article: ' + location.href
    );
    status.textContent = 'Opening your email app to send this report...';
    window.location.href = 'mailto:shrknt2580@gmail.com?subject=' + subject + '&body=' + body;
  });
})();
</script>
"""

# Homepage: masthead and a plain-text list of clickable headlines.
html_parts = [HEAD.format(title="CG Sudhi", css="style.css")]
html_parts.append('<header class="masthead"><h1>CG Sudhi</h1></header>\n<main class="front-page">\n<ol class="headlines">')
for story in stories:
    href = "articles/" + story["slug"] + ".html"
    html_parts.append(
        f'<li><a href="{esc(href)}"{lang_attr(story["title"])}>{esc(story["title"])}</a></li>'
    )
html_parts.append("</ol>\n</main>\n</body>\n</html>\n")
with open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8") as fh:
    fh.write("\n".join(html_parts))

# Article pages: headline, Hindi summary first, English summary, full report,
# then a footer with sources and the flag-the-article button only.
for story in stories:
    src_items = "\n".join(
        f'<li><a href="{esc(src["url"])}" rel="noopener noreferrer">{esc(src["name"])}</a></li>'
        for src in story["sources"]
    )
    body = render_blocks(story["body"])
    page = HEAD.format(title=esc(story["title"]) + " — CG Sudhi", css="../style.css")
    page += f"""<header class="masthead"><h1><a href="../index.html">CG Sudhi</a></h1></header>
<main class="story">
<h2{lang_attr(story["title"])}>{esc(story["title"])}</h2>
<section class="summary" aria-label="Hindi summary">
<h3 lang="hi" class="hi">हिंदी सारांश</h3>
<p{lang_attr(story["hindi_summary"])}>{esc(story["hindi_summary"])}</p>
</section>
<section class="summary" aria-label="English summary">
<h3 lang="en">English Summary</h3>
<p{lang_attr(story["english_summary"])}>{esc(story["english_summary"])}</p>
</section>
<section class="article-body">
{body}
</section>
</main>
<footer class="site-footer">
<h3>Sources</h3>
<ul>
{src_items}
</ul>
<button type="button" id="flag-button">flag the article</button>
</footer>
{FLAG_HTML}
</body>
</html>
"""
    with open(os.path.join(ARTICLES, story["slug"] + ".html"), "w", encoding="utf-8") as fh:
        fh.write(page)

print(f"Built index.html and {len(stories)} article pages.")
