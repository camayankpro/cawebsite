#!/usr/bin/env python3
"""
update_sitemap.py - regenerates every listing page of the site from the pages that exist.

  python3 scripts/update_sitemap.py                  # toolkit folder (also called at the end of build_silo.py)
  python3 scripts/update_sitemap.py --root ../repo   # the real repo / deploy folder, after adding ANY page

It scans --root for every .html page and (re)writes, inside --root:
  sitemap.xml               pages that are indexable (noindex pages are left out), with an honest <lastmod>
  main/sitemap.html         the HTML sitemap: EVERY page, organised by service area, pillar and guide
  main/sitemap-<n>.html     only when a group is large (over 150 pages), so one page never gets huge
  main/articles.html        the guides page: search box, hub filter chips and one card per guide

<lastmod> is kept in scripts/sitemap_state.json: a page's date changes only when its HTML changes.
Add a page -> run this script -> deploy. Nothing else needs editing.
"""
import argparse, hashlib, html, json, os, re, sys
from datetime import date
from jinja2 import Environment, FileSystemLoader

HERE = os.path.dirname(os.path.abspath(__file__))
TOOLKIT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from site_config import SITE, FIRM          # noqa: E402
import silo_map                              # noqa: E402

SKIP_DIRS = {"tools", "scripts", "templates", "content", "_legacy", "assets", ".git", "node_modules", "__pycache__"}
LISTING = {"main/sitemap.html", "main/articles.html"}          # never listed inside themselves
BIG_GROUP = 150          # pages; larger groups get their own sitemap pages
CHUNK = 500              # links per sitemap sub-page
TODAY = date.today().isoformat()

def first(rx, text, flags=re.S | re.I):
    m = re.search(rx, text, flags)
    return html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", m.group(1))).strip()) if m else ""

def scan(root):
    pages = {}
    for dp, dns, fns in os.walk(root):
        dns[:] = sorted(d for d in dns if d not in SKIP_DIRS and not d.startswith("."))
        for fn in sorted(fns):
            if not fn.endswith(".html") or fn.startswith(("_", "google")) or fn == "404.html":
                continue
            full = os.path.join(dp, fn); rel = os.path.relpath(full, root).replace(os.sep, "/")
            if rel in LISTING or re.match(r"main/sitemap-\d+\.html$", rel):
                continue
            raw = open(full, encoding="utf-8", errors="ignore").read()
            if "<title" not in raw.lower():
                continue
            canon = first(r'<link[^>]+rel="canonical"[^>]+href="([^"]+)"', raw)
            url = canon if canon.startswith(SITE) else SITE + "/" + (rel[:-10] if rel.endswith("index.html") else rel)
            if rel == "index.html": url = SITE + "/"
            pages[rel] = dict(
                rel=rel, url=url, hash=hashlib.sha1(raw.encode("utf-8")).hexdigest(),
                title=first(r"<title[^>]*>(.*?)</title>", raw),
                h1=first(r"<h1[^>]*>(.*?)</h1>", raw),
                desc=first(r'<meta[^>]+name="description"[^>]+content="([^"]*)"', raw),
                noindex=bool(re.search(r'<meta[^>]+name="robots"[^>]+content="[^"]*noindex', raw, re.I)))
    return pages

def label(p):
    t = p["h1"] or re.sub(r"\s*[|\-]\s*TaxAMC.*$", "", p["title"])
    return t or p["rel"]

def short(text, n=150):
    text = text.strip()
    if len(text) <= n: return text
    cut = text[:n].rsplit(" ", 1)[0].rstrip(",;:- ")
    return cut + "..."

def lastmods(pages, state_path):
    try: state = json.load(open(state_path, encoding="utf-8"))
    except Exception: state = {}
    out, new = {}, {}
    for rel, p in pages.items():
        old = state.get(rel)
        if old and old.get("hash") == p["hash"]: new[rel] = old
        else: new[rel] = dict(hash=p["hash"], lastmod=TODAY)
        out[rel] = new[rel]["lastmod"]
    json.dump(new, open(state_path, "w", encoding="utf-8"), indent=1, sort_keys=True)
    return out

ALL_HUBS = list(silo_map.HUBS) + ([silo_map.INDUSTRIES] if getattr(silo_map, "INDUSTRIES", None) else [])

def hub_info():
    hubs = {}
    for hi, h in enumerate(ALL_HUBS):
        pillars = {pl["slug"]: (pi, pl) for pi, pl in enumerate(h.get("pillars", []))}
        hubs[h["slug"]] = dict(order=hi, label=h["label"], pillars=pillars)
    return hubs

def classify(rel):
    """-> (kind, hub, pillar, spoke_slug) for a page path"""
    if rel == "index.html": return ("home", None, None, None)
    parts = rel.split("/")
    if parts[0] == "main": return ("main", None, None, None)
    if parts[0] in HUBS:
        if len(parts) == 2 and parts[1] == "index.html": return ("hub", parts[0], None, None)
        if parts[0] == "industries":
            return ("spoke", parts[0], "", parts[1]) if len(parts) >= 3 else ("other", None, None, None)
        if len(parts) == 3 and parts[2] == "index.html": return ("pillar", parts[0], parts[1], None)
        if len(parts) == 4 and parts[3] == "index.html": return ("spoke", parts[0], parts[1], parts[2])
    return ("other", None, None, None)

HUBS = hub_info()

def spoke_order(hub, pillar, slug):
    pl = HUBS[hub]["pillars"].get(pillar)
    if hub == "industries":
        sp = [s["slug"] for s in next(h for h in ALL_HUBS if h["slug"] == "industries").get("spokes", [])]
        return sp.index(slug) if slug in sp else 9999
    if not pl: return 9999
    sp = [s["slug"] for s in pl[1].get("spokes", [])]
    return sp.index(slug) if slug in sp else 9999

def map_labels():
    pl, sp = {}, {}
    for h in ALL_HUBS:
        for k in h.get("spokes", []): sp[(h["slug"], "", k["slug"])] = k["label"]
        for p in h.get("pillars", []):
            pl[(h["slug"], p["slug"])] = p["label"]
            for k in p.get("spokes", []): sp[(h["slug"], p["slug"], k["slug"])] = k["label"]
    return pl, sp
PL_LABEL, SP_LABEL = map_labels()

def build_tree(pages):
    sections, main, legal, other = [], [], [], []
    for hub, info in sorted(HUBS.items(), key=lambda x: x[1]["order"]):
        sections.append(dict(slug=hub, label=info["label"], href=None, pillars={}, pages=[], count=0))
    sec = {s["slug"]: s for s in sections}
    for rel, p in pages.items():
        kind, hub, pillar, spoke = classify(rel)
        item = dict(label=label(p), title=label(p), href="/" + (rel[:-10] if rel.endswith("index.html") else rel), p=p)
        if kind == "spoke": item["label"] = SP_LABEL.get((hub, pillar, spoke), item["label"])
        if kind == "home": main.insert(0, dict(item, label="Home", href="/")); continue
        if kind == "main":
            (legal if (p["noindex"] or rel in ("main/disclaimer.html", "main/privacy-policy.html")) else main).append(item); continue
        if kind == "other": other.append(item); continue
        s = sec[hub]; s["count"] += 1
        if kind == "hub": s["href"] = item["href"]; s["label"] = item["label"] if False else s["label"]; continue
        if kind == "spoke" and hub == "industries":
            s["pages"].append((spoke_order(hub, "", spoke), item)); continue
        pl = s["pillars"].setdefault(pillar, dict(slug=pillar, label=PL_LABEL.get((hub, pillar), pillar.replace("-", " ").title()), href=None, spokes=[]))
        if kind == "pillar": pl["href"] = item["href"]; pl["label"] = PL_LABEL.get((hub, pillar), item["label"]); pl["title"] = item["title"]
        else: pl["spokes"].append((spoke_order(hub, pillar, spoke), item))
    out = []
    for s in sections:
        pls = []
        for slug, pl in s["pillars"].items():
            po = HUBS[s["slug"]]["pillars"].get(slug, (999,))[0]
            pls.append((po, dict(pl, spokes=[i for _, i in sorted(pl["spokes"], key=lambda x: (x[0], x[1]["label"]))])))
        s["pillars"] = [pl for _, pl in sorted(pls, key=lambda x: (x[0], x[1]["label"]))]
        s["pages"] = [i for _, i in sorted(s["pages"], key=lambda x: (x[0], x[1]["label"]))]
        if s["count"] or s["href"]: out.append(s)
    key = lambda i: i["label"].lower()
    return out, main, sorted(legal, key=key), sorted(other, key=key)

def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f: f.write(text)

def run(root, state_path=None):
    root = os.path.abspath(root)
    state_path = state_path or os.path.join(HERE, "sitemap_state.json")
    pages = scan(root)
    mods = lastmods(pages, state_path)
    env = Environment(loader=FileSystemLoader(os.path.join(TOOLKIT, "templates")), autoescape=False)
    sections, main, legal, other = build_tree(pages)
    hub_links = [dict(label=s["label"], href="../" + s["slug"] + "/") for s in sections if s["href"]]
    firm = json.dumps(FIRM, ensure_ascii=False)

    def crumbs(name): return [dict(name="Home", href="../index.html"), dict(name=name, href="")]
    def schema(name, url, kind="CollectionPage"):
        return (json.dumps({"@context": "https://schema.org", "@type": kind, "name": name, "url": url}, ensure_ascii=False),
                json.dumps({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
                    {"@type": "ListItem", "position": 2, "name": name, "item": url}]}, ensure_ascii=False))

    # ---- big groups (other pages) are split into sub-sitemap pages
    other_groups = []
    if len(other) > BIG_GROUP:
        n = 0
        for i in range(0, len(other), CHUNK):
            n += 1; part = other[i:i + CHUNK]
            other_groups.append(dict(n=n, first=part[0]["label"], last=part[-1]["label"], count=len(part), items=part))
        for g in other_groups:
            rel = "main/sitemap-%d.html" % g["n"]; url = SITE + "/" + rel
            title = "Sitemap: More Pages, Part %d | TaxAMC" % g["n"]
            ps, bs = schema("Sitemap part %d" % g["n"], url)
            write(os.path.join(root, rel), env.get_template("silo/sitemap_part.html").render(
                base="../", canonical=url, title=title, description="Part %d of the TaxAMC sitemap: %d more pages, listed alphabetically." % (g["n"], g["count"]),
                h1="Sitemap: More Pages (Part %d)" % g["n"], tag="TaxAMC", crumbs=crumbs("Sitemap"), noindex=True, hub_links=hub_links,
                firm_schema=firm, page_schema=ps, breadcrumb_schema=bs, items=g["items"], parts=other_groups, current=g["n"]))
        other_inline = []
    else:
        other_inline = other

    total = len(pages)
    url = SITE + "/main/sitemap.html"; ps, bs = schema("Sitemap", url)
    write(os.path.join(root, "main/sitemap.html"), env.get_template("silo/sitemap.html").render(
        base="../", canonical=url, title="Sitemap | TaxAMC", description="Every page on TaxAMC in one place, organised by service area: GST, direct tax, business setup, corporate compliance, schemes and finance, and industries.",
        h1="Sitemap", tag="TaxAMC", crumbs=crumbs("Sitemap"), noindex=False, hub_links=hub_links, firm_schema=firm, page_schema=ps, breadcrumb_schema=bs,
        total=total, sections=sections, main=main, legal=legal, other=other_inline, other_groups=other_groups, updated=TODAY))

    # ---- articles page: one card per guide (pillars and spokes), with search and hub chips
    cards = []
    for s in sections:
        for pl in s["pillars"]:
            pl_item = dict(pl, p=pages[pl["href"].strip("/") + "/index.html"]) if pl.get("href") and (pl["href"].strip("/") + "/index.html") in pages else None
            for it in ([pl_item] if pl_item else []) + pl["spokes"]:
                cards.append(dict(title=it.get("title", it["label"]), href=it["href"], desc=short(it["p"]["desc"]), hub=s["label"], hubslug=s["slug"], pillar=pl["label"] if it is not pl_item else ""))
        for it in s["pages"]:
            cards.append(dict(title=it.get("title", it["label"]), href=it["href"], desc=short(it["p"]["desc"]), hub=s["label"], hubslug=s["slug"], pillar=""))
    chips = [dict(slug=s["slug"], label=s["label"], n=sum(1 for c in cards if c["hubslug"] == s["slug"])) for s in sections if any(c["hubslug"] == s["slug"] for c in cards)]
    url = SITE + "/main/articles.html"; ps, bs = schema("All Guides & Services", url)
    write(os.path.join(root, "main/articles.html"), env.get_template("silo/articles.html").render(
        base="../", canonical=url, title="All Guides & Services | TaxAMC", description="Browse every guide from Agarwal Mayank & Company, Chartered Accountants: GST, income tax, company and LLP registration, ROC compliance, MSME and loans.",
        h1="All Guides & Services", tag="TaxAMC", crumbs=crumbs("All Guides & Services"), noindex=False, hub_links=hub_links, firm_schema=firm, page_schema=ps, breadcrumb_schema=bs,
        cards=cards, chips=chips))

    # ---- sitemap.xml (indexable pages only)
    def prio(rel):
        k = classify(rel)[0]
        return {"home": "1.0", "hub": "0.9", "pillar": "0.8", "spoke": "0.7", "main": "0.6"}.get(k, "0.5")
    listing = {"main/sitemap.html": False, "main/articles.html": True}
    pages2 = dict(pages)
    for rel, idx in listing.items():
        if idx: pages2[rel] = dict(url=SITE + "/" + rel, noindex=False)
    lines = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    order = sorted(pages2, key=lambda r: (0 if r == "index.html" else 1, classify(r)[0] != "hub", r))
    n_xml = 0
    for rel in order:
        p = pages2[rel]
        if p.get("noindex"): continue
        lm = mods.get(rel, TODAY)
        lines.append("  <url><loc>%s</loc><lastmod>%s</lastmod><priority>%s</priority></url>" % (p["url"], lm, prio(rel))); n_xml += 1
    lines.append("</urlset>")
    write(os.path.join(root, "sitemap.xml"), "\n".join(lines) + "\n")
    print("update_sitemap: %d pages found, %d in sitemap.xml, %d guide cards, %d sub-sitemaps (%s)" % (total, n_xml, len(cards), len(other_groups), root))
    return dict(pages=total, xml=n_xml, cards=len(cards))

if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", default=TOOLKIT, help="folder that holds the site's pages (default: the toolkit folder)")
    ap.add_argument("--state", default=None, help="lastmod registry (default: scripts/sitemap_state.json)")
    a = ap.parse_args()
    run(a.root, a.state)
