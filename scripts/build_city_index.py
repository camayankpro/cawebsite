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
from markupsafe import Markup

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


# Old article folders mapped to the new hubs. Unknown folders go to the main city guides page only.
TOPIC_HUB = {
    "gst": "gst", "itr": "direct-tax", "tds": "direct-tax", "audit": "direct-tax",
    "company": "business-setup", "accounting": "corporate-compliance", "payroll": "corporate-compliance",
    "loans": "schemes-and-finance", "industry": "industries",
}
LINK_MARK = "<!-- all-guides-link -->"

def hub_links():
    hubs = list(silo_map.HUBS) + ([silo_map.INDUSTRIES] if getattr(silo_map, "INDUSTRIES", None) else [])
    return [dict(label=h["label"], href="../" + h["slug"] + "/") for h in hubs]

def page_for(root, items, name, h1, desc, rel_base):
    env = Environment(loader=FileSystemLoader(os.path.join(TOOLKIT, "templates")), autoescape=True)
    url = SITE + "/" + rel_base
    chips = [dict(slug=t, label=t.replace("-", " ").title(), n=sum(1 for i in items if i["topic"] == t))
             for t in sorted({i["topic"] for i in items})]
    cards = [dict(title=i["title"], href=i["href"], desc=i["desc"], hub=i["topic"].replace("-", " ").title(),
                  hubslug=i["topic"], pillar="") for i in items]
    crumbs = [dict(name="Home", href="../index.html"), dict(name=name, href="")]
    depth_base = "../" if rel_base.count("/") == 1 else "../../"
    page_schema = json.dumps({"@context": "https://schema.org", "@type": "CollectionPage", "name": name, "url": url}, ensure_ascii=False)
    crumb_schema = json.dumps({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
        {"@type": "ListItem", "position": 2, "name": name, "item": url}]}, ensure_ascii=False)
    out_html = env.get_template("silo/articles.html").render(
        base=depth_base, canonical=url, title=h1 + " | TaxAMC", description=desc, h1=h1, tag="TaxAMC",
        crumbs=crumbs, noindex=False, hub_links=hub_links(), firm_schema=Markup(json.dumps(FIRM, ensure_ascii=False)),
        page_schema=Markup(page_schema), breadcrumb_schema=Markup(crumb_schema), cards=cards, chips=chips)
    out = os.path.join(root, *rel_base.split("/"))
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w", encoding="utf-8").write(out_html)
    return out

def add_hub_link(root, hub, count):
    idx = os.path.join(root, hub, "index.html")
    if not os.path.isfile(idx): return False
    t = open(idx, encoding="utf-8").read()
    if LINK_MARK in t: return True
    block = ('%s\n<div class="sm-card" style="margin:18px 0"><p><strong>All guides in this service area:</strong> '
             '<a href="/%s/all-guides.html">browse %d guides with search</a>.</p></div>\n' % (LINK_MARK, hub, count))
    if t.count('<div class="cta">') != 1: return False
    open(idx, "w", encoding="utf-8").write(t.replace('<div class="cta">', block + '<div class="cta">', 1))
    return True

def run(root):
    root = os.path.abspath(root)
    items = scan(root)
    page_for(root, items, "City Guides", "City Guides",
             "Find a city guide from Agarwal Mayank & Company: accounting, GST, income tax, company, TDS and loan guides for cities across India.",
             "main/city-guides.html")
    print("city-guides: %d guides -> main/city-guides.html" % len(items))
    for hub in sorted(set(TOPIC_HUB.values())):
        mine = [i for i in items if TOPIC_HUB.get(i["topic"]) == hub]
        if not mine: continue
        label = {h["slug"]: h["label"] for h in list(silo_map.HUBS) + [silo_map.INDUSTRIES]}.get(hub, hub)
        page_for(root, mine, "All " + label + " Guides", "All " + label + " Guides",
                 "Every guide in the " + label + " service area of Agarwal Mayank & Company, Chartered Accountants, with search.",
                 hub + "/all-guides.html")
        ok = add_hub_link(root, hub, len(mine))
        print("%s: %d guides -> %s/all-guides.html (link on hub page: %s)" % (label, len(mine), hub, "yes" if ok else "NO, add manually"))

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    run(ap.parse_args().root)
