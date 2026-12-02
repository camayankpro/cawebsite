#!/usr/bin/env python3
"""
build_city_index.py - builds main/city-guides.html, a searchable index of every
city article under articles/<topic>/article-*.html in the repo.

  python3 scripts/build_city_index.py --root F:\\Github\\cawebsite

Run it after adding or removing city articles, then commit main/city-guides.html.
Titles come from each page's <h1> (or <title>), so the index always matches the pages.
"""
import argparse, html, json, os, re, sys
from datetime import date
from jinja2 import Environment, FileSystemLoader

HERE = os.path.dirname(os.path.abspath(__file__))
TOOLKIT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from site_config import SITE, FIRM   # noqa: E402
import silo_map                      # noqa: E402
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


def hub_links():
    hubs = list(silo_map.HUBS) + ([silo_map.INDUSTRIES] if getattr(silo_map, "INDUSTRIES", None) else [])
    return [dict(label=h["label"], href="../" + h["slug"] + "/") for h in hubs]

def run(root):
    root = os.path.abspath(root)
    items = scan(root)
    topics = sorted({i["topic"] for i in items})
    chips = [dict(slug=t, label=t.replace("-", " ").title(), n=sum(1 for i in items if i["topic"] == t)) for t in topics]
    cards = [dict(title=i["title"], href="/" + i["href"].lstrip("/") if False else i["href"], desc=i["desc"],
                  hub=i["topic"].replace("-", " ").title(), hubslug=i["topic"], pillar="")
             for i in items]
    env = Environment(loader=FileSystemLoader(os.path.join(TOOLKIT, "templates")), autoescape=True)
    url = SITE + "/main/city-guides.html"
    crumbs = [dict(name="Home", href="../index.html"), dict(name="City Guides", href="")]
    page_schema = json.dumps({"@context": "https://schema.org", "@type": "CollectionPage", "name": "City Guides", "url": url}, ensure_ascii=False)
    crumb_schema = json.dumps({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
        {"@type": "ListItem", "position": 2, "name": "City Guides", "item": url}]}, ensure_ascii=False)
    html_out = env.get_template("silo/articles.html").render(
        base="../", canonical=url, title="City Guides | TaxAMC",
        description="Find a city guide from Agarwal Mayank & Company: accounting, GST, income tax, company, TDS and loan guides for cities across India.",
        h1="City Guides", tag="TaxAMC", crumbs=crumbs, noindex=False, hub_links=hub_links(),
        firm_schema=json.dumps(FIRM, ensure_ascii=False), page_schema=page_schema, breadcrumb_schema=crumb_schema,
        cards=cards, chips=chips)
    out = os.path.join(root, "main", "city-guides.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w", encoding="utf-8").write(html_out)
    print("city-guides: %d guides indexed -> %s" % (len(items), out))

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    run(ap.parse_args().root)
