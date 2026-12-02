#!/usr/bin/env python3
"""
build_city_index.py - builds main/city-guides.html, a searchable index of every
city article under articles/<topic>/article-*.html in the repo.

  python3 scripts/build_city_index.py --root F:\\Github\\cawebsite

Run it after adding or removing city articles, then commit main/city-guides.html.
Titles come from each page's <h1> (or <title>), so the index always matches the pages.
"""
import argparse, html, os, re, json
from datetime import date

SITE = "https://taxamc.com"
SKIP = {"tools", "scripts", "templates", "content", "_legacy", "assets", ".git", "node_modules"}

def clean(s):
    return html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", s))).strip()

def scan(root):
    items = []
    base = os.path.join(root, "articles")
    for dp, dns, fns in os.walk(base):
        dns[:] = [d for d in dns if d not in SKIP and not d.startswith(".")]
        for fn in fns:
            if not (fn.startswith("article-") and fn.endswith(".html")):
                continue
            full = os.path.join(dp, fn)
            rel = os.path.relpath(full, root).replace(os.sep, "/")
            raw = open(full, encoding="utf-8", errors="ignore").read()
            m = re.search(r"<h1[^>]*>(.*?)</h1>", raw, re.S | re.I)
            t = re.search(r"<title[^>]*>(.*?)</title>", raw, re.S | re.I)
            d = re.search(r'<meta[^>]+name="description"[^>]+content="([^"]*)"', raw, re.I)
            title = clean(m.group(1)) if m else (clean(t.group(1)) if t else fn)
            desc = html.unescape(d.group(1)).strip() if d else ""
            topic = rel.split("/")[1] if rel.count("/") >= 2 else "other"
            items.append(dict(title=title, href="/" + rel, desc=desc[:160], topic=topic))
    items.sort(key=lambda i: i["title"].lower())
    return items

PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>City Guides | TaxAMC</title>
<meta name="description" content="Find a city guide from Agarwal Mayank & Company: accounting, GST, income tax, company, TDS and loan guides for cities across India.">
<link rel="canonical" href="%(site)s/main/city-guides.html">
<meta name="robots" content="index,follow">
<link rel="stylesheet" href="../common.css"><link rel="stylesheet" href="../silo.css">
</head><body>
<script src="../common.js"></script>
<div class="content art-page">
<h1>City Guides</h1>
<p class="art-intro">%(total)d city guides, updated %(today)s. Search by city or topic, or filter by topic.</p>
<div class="art-tools">
<input type="search" id="cg-search" class="art-search" placeholder="Search a city, for example Agra or Meerut" aria-label="Search city guides" autocomplete="off">
<div class="chips" role="group" aria-label="Filter by topic">
<button type="button" class="chip is-on" data-topic="all" aria-pressed="true">All <span>%(total)d</span></button>
%(chips)s
</div>
<p class="art-count" id="cg-count" aria-live="polite"></p>
</div>
<div class="art-grid" id="cg-grid">
%(cards)s
</div>
<p class="art-empty" id="cg-empty" hidden>No city guide matches. Try a shorter word, or choose All.</p>
</div>
<script>
(function(){
var q=document.getElementById('cg-search'),grid=document.getElementById('cg-grid');
var cards=[].slice.call(grid.children),chips=document.querySelectorAll('.chip');
var cnt=document.getElementById('cg-count'),empty=document.getElementById('cg-empty');
var topic='all';
function apply(){var w=q.value.toLowerCase().split(/\\s+/).filter(Boolean),n=0;
cards.forEach(function(c){var ok=(topic==='all'||c.getAttribute('data-topic')===topic),t=c.getAttribute('data-text');
for(var i=0;ok&&i<w.length;i++){if(t.indexOf(w[i])<0)ok=false;}c.hidden=!ok;if(ok)n++;});
cnt.textContent='Showing '+n+' of '+cards.length+' guides';empty.hidden=n!==0;}
[].forEach.call(chips,function(b){b.addEventListener('click',function(){topic=b.getAttribute('data-topic');
[].forEach.call(chips,function(x){var on=x===b;x.classList.toggle('is-on',on);x.setAttribute('aria-pressed',on?'true':'false');});apply();});});
q.addEventListener('input',apply);apply();
})();
</script>
</body></html>
"""

def run(root):
    root = os.path.abspath(root)
    items = scan(root)
    topics = sorted({i["topic"] for i in items})
    chips = "\n".join('<button type="button" class="chip" data-topic="%s" aria-pressed="false">%s <span>%d</span></button>'
                      % (t, t.replace("-", " ").title(), sum(1 for i in items if i["topic"] == t)) for t in topics)
    cards = "\n".join(
        '<a class="art-card" href="..%s" data-topic="%s" data-text="%s"><span class="art-tags"><span class="art-tag">%s</span></span>'
        '<span class="art-title">%s</span><span class="art-desc">%s</span><span class="art-more">Read the guide &rarr;</span></a>'
        % (i["href"], i["topic"], html.escape((i["title"] + " " + i["desc"] + " " + i["topic"]).lower(), quote=True),
           html.escape(i["topic"].replace("-", " ").title()), html.escape(i["title"]), html.escape(i["desc"]))
        for i in items)
    out = os.path.join(root, "main", "city-guides.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w", encoding="utf-8").write(PAGE % dict(site=SITE, total=len(items), today=date.today().isoformat(), chips=chips, cards=cards))
    print("city-guides: %d guides indexed -> %s" % (len(items), out))

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    run(ap.parse_args().root)
