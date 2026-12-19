#!/usr/bin/env python3
"""
TaxAMC - Silo site builder
==========================
Run from the repo root:   python scripts/build_silo.py
Optional:                 python scripts/build_silo.py --out ../preview

What it does
  1. Reads scripts/silo_map.py (the only file you edit to change structure)
  2. Re-uses the body of every existing core article / service page
  3. Writes  /<hub>/<pillar>/<spoke>/index.html  with breadcrumbs, upward + downward links,
     schema (Breadcrumb, Service/Article, ProfessionalService) and the site's own common.css/common.js
  4. Writes sitemap.xml and silo_report.md (what was built, what is still to be written)

New pages (source=None) are built only when you drop their HTML into  content/<hub>/<pillar>/<spoke>.html
(see content/README.txt). Until then they are skipped and listed in the report.
"""
import argparse, html, json, os, posixpath, re, sys
from datetime import date
from urllib.parse import quote
from jinja2 import Environment, FileSystemLoader

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import silo_map
try:
    import home_content
except ImportError:
    home_content = None

SITE = "https://taxamc.com"
WA = "919045222870"
TODAY = date.today().isoformat()

from site_config import FIRM  # noqa: E402  (moved to scripts/site_config.py)

# ------------------------------------------------------------------ helpers
def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()

def balanced_div(src, start):
    """Return index just after the </div> that closes the <div> starting at `start`."""
    depth = 0
    for m in re.finditer(r"<div\b|</div>", src[start:], flags=re.I):
        depth += 1 if m.group(0).lower().startswith("<div") else -1
        if depth == 0:
            return start + m.end()
    return len(src)

def grab_div(src, class_name):
    m = re.search(r'<div[^>]*class="[^"]*\b%s\b[^"]*"[^>]*>' % re.escape(class_name), src)
    if not m: return None, None
    end = balanced_div(src, m.start())
    return m.start(), end

def remove_divs(src, class_names):
    for cn in class_names:
        while True:
            s, e = grab_div(src, cn)
            if s is None: break
            src = src[:s] + src[e:]
    return src

def meta(src, name):
    m = re.search(r'<meta\s+name="%s"\s+content="([^"]*)"' % name, src, re.I)
    return html.unescape(m.group(1)) if m else ""

def short(text, n=115):
    text = re.sub(r"\s+", " ", text).strip()
    if len(text) <= n: return text
    return text[:n].rsplit(" ", 1)[0].rstrip(",;:-") + "..."

def rel_base(url_path):
    depth = len([p for p in url_path.split("/") if p])
    return "../" * depth

# ------------------------------------------------------------------ node tree
class Node:
    def __init__(self, kind, d, parent=None):
        self.kind, self.d, self.parent = kind, d, parent
        self.slug, self.label = d["slug"], d["label"]
        self.anchor = d.get("anchor") or d["label"]
        self.source = d.get("source")
        self.intro = d.get("intro", "")
        self.children = []
        self.lateral_ids = d.get("lateral", [])
        self.parts = ([] if parent is None else parent.parts) + [self.slug]
        self.id = "/".join(self.parts)
        self.path = self.id + "/"
        self.published = False
        self.page = {}          # parsed source data

def build_tree():
    hubs = []
    for h in silo_map.HUBS:
        hub = Node("hub", h)
        for p in h["pillars"]:
            pil = Node("pillar", p, hub)
            for s in p.get("spokes", []):
                pil.children.append(Node("spoke", s, pil))
            hub.children.append(pil)
        hubs.append(hub)
    ind = Node("hub", silo_map.INDUSTRIES)
    for s in silo_map.INDUSTRIES["spokes"]:
        ind.children.append(Node("spoke", s, ind))
    hubs.append(ind)
    return hubs

def walk(hubs):
    for h in hubs:
        yield h
        for c in h.children:
            yield c
            for s in c.children:
                yield s

# ------------------------------------------------------------------ page content
import section_map_2025
ACT_NOTES = [0]
ACT_RE = re.compile(r"Income[- ]tax Act|Section\s+(?:80[A-Z]*|44[A-Z]*|43B|19[4-9][A-Z]*|143|148|54[A-Z]*|56|115[A-Z]*)\b")
LEGACY = "."   # folder that holds the old pages (set by --legacy)

# ICAI advertising-rule clean-up applied to every old article body (no guarantees, no superlatives, no personal name in CTAs)
SANITIZE = [
    ("Quick response guaranteed.", "We respond promptly."),
    ("Quick response guaranteed", "We respond promptly"),
    ("Which is the best CA firm for online CA services in India?", "Does TaxAMC CA provide CA services fully online?"),
    ("CA Mayank Agarwal will", "TaxAMC CA will"),
    ("CA Mayank Agarwal", "TaxAMC CA"),
    # fee / offer claims removed 2026-11-21 (owner decision: no \"free\", \"affordable\", \"transparent fees\", \"no hidden charges\")
    ("TaxAMC charges affordable, transparent professional fees with no hidden charges. The exact fee depends on your specific situation. WhatsApp us for an instant quote.",
     "Professional fees depend on your specific situation. WhatsApp us to discuss your requirement."),
    ("Transparent fees, no hidden charges, fast turnaround. WhatsApp us", "Prompt response. WhatsApp us"),
    ("Free Consultation Available", "Get in Touch"),
    ("WhatsApp for a free consultation", "WhatsApp us"),
    ("Get a free consultation", "Contact us"),
    (" for a free consultation.", " to discuss your requirement."),
    # wrong audit-report date in an older article (the report is due one month before the return due date)
    ("on or before <strong>31st October</strong> of the assessment year (for cases without transfer pricing). For cases with international/specified domestic transactions (requiring transfer pricing audit under Section 92E), the deadline is <strong>30th November</strong>.",
     "on or before <strong>30th September</strong> of the assessment year, one month before the 31st October due date of the return (for cases without transfer pricing). For cases with international or specified domestic transactions (transfer pricing report under Section 92E), the return is due on 30th November, so the audit report and the transfer pricing report are due one month earlier, on <strong>31st October</strong>. CBDT has extended these dates in some years, so check the date for your year."),
    # ITR date rows for AY 2026-27 (Finance Act 2026 moved non-audit business to 31 August; CBDT moved audit cases to 21 November 2026)
    ("<td>Proprietorship (presumptive, turnover &lt; \u20b92 crore)</td><td>ITR-4</td><td>31st July 2026</td>",
     "<td>Proprietorship (presumptive, turnover &lt; \u20b92 crore)</td><td>ITR-4</td><td>31st August 2026</td>"),
    ("<td>Proprietorship (regular books)</td><td>ITR-3</td><td>31st July or 31st October 2026</td>",
     "<td>Proprietorship (regular books)</td><td>ITR-3</td><td>31st August 2026 (21st November 2026 if audited)</td>"),
    ("<td>Partnership Firm</td><td>ITR-5</td><td>31st October 2026</td>",
     "<td>Partnership Firm</td><td>ITR-5</td><td>31st August 2026 (21st November 2026 if audited)</td>"),
    ("<td>Private Limited Company</td><td>ITR-6</td><td>31st October 2026</td>",
     "<td>Private Limited Company</td><td>ITR-6</td><td>21st November 2026</td>"),
    ("<td>Professional gross receipts above \u20b950 lakh</td><td>Yes</td><td>31st October 2026</td>",
     "<td>Professional gross receipts above \u20b950 lakh</td><td>Yes</td><td>21st November 2026</td>"),
    ("<td>Presumptive taxpayer declaring below 8% / 50%</td><td>Yes</td><td>31st October 2026</td>",
     "<td>Presumptive taxpayer declaring below 8% / 50%</td><td>Yes</td><td>21st November 2026</td>"),
    ("<td>Private Limited Company</td><td>31st October 2026</td>", "<td>Private Limited Company</td><td>21st November 2026</td>"),
    ("<td>Partner in audited firm</td><td>31st October 2026</td>", "<td>Partner in audited firm</td><td>21st November 2026</td>"),
    ("<td>Business turnover above \u20b91 crore</td><td>Yes (Section 44AB)</td><td>31st October 2026</td>",
     "<td>Business turnover above \u20b91 crore</td><td>Yes (Section 44AB)</td><td>21st November 2026</td>"),
    ("<td>Business turnover above \u20b910 crore (all digital)</td><td>Yes</td><td>31st October 2026</td>",
     "<td>Business turnover above \u20b910 crore (all digital)</td><td>Yes</td><td>21st November 2026</td>"),
    ("Due date: 31st July 2026 (or 31st October 2026 if tax audit applies).",
     "Due date: 31st July 2026 (31st August 2026 for ITR-3 and ITR-4 without audit, 21st November 2026 if a tax audit applies)."),
    # salaried / business ITR articles: proposal-era wording about the 2025 Act
    ('the New Income Tax Act 2025 has been passed and is applicable from FY 2026-27. For FY 2025-26 returns however, the existing Income Tax Act 1961 continues to apply with the same regime choices as before.',
     'the Income-tax Act, 2025 came into force on 1 April 2026 and applies from Tax Year 2026-27. For FY 2025-26 returns, however, the Income-tax Act, 1961 continues to apply with the same regime choices as before.'),
    ('The new Income Tax Act 2025 has been passed by Parliament and will be applicable from <strong>FY 2026-27</strong> (AY 2027-28) onwards. For your FY 2025-26 ITR, the existing Income Tax Act 1961 still applies. Key points to know about the new Act:',
     'The Income-tax Act, 2025 has been in force since 1 April 2026 and applies from <strong>Tax Year 2026-27</strong> (the income of FY 2026-27). For your FY 2025-26 ITR, the Income-tax Act, 1961 still applies. Key points to know about the new Act:'),
    ('<li>Section numbers will change — for example, Section 80C will have a new reference number in the new Act</li>',
     '<li>Section numbers have changed — for example, Section 80C of the 1961 Act is Section 123 of the 2025 Act</li>'),
    ('<li>HRA, standard deduction, and basic exemption limits are expected to be retained</li>',
     '<li>The HRA exemption (old regime only), the standard deduction and the basic exemption limits continue. From 1 April 2026 the list of 50% metro cities for HRA grew from four to eight: see <a href="/direct-tax/itr/hra-exemption/">HRA exemption</a></li>'),
    ("<li>For FY 2025-26, file your ITR as per the existing Act — nothing changes for this year's filing</li>",
     '<li>For FY 2025-26, file your ITR under the 1961 Act. The new Act applies from Tax Year 2026-27</li>'),
    ('The new Income Tax Act 2025, applicable from FY 2026-27, will simplify some provisions but the core compliance structure remains the same.',
     'The Income-tax Act, 2025, applicable from Tax Year 2026-27, simplifies the wording, but the core compliance structure remains the same.'),
    ('<p>The new Income Tax Act 2025 applies from FY 2026-27. For business owners, key points:</p>',
     '<p>The Income-tax Act, 2025 applies from Tax Year 2026-27. For business owners, key points:</p>'),
    ('<li>Section 44AD equivalent will exist under new Act with similar thresholds</li>',
     '<li>Section 44AD continues as Section 58 of the 2025 Act with the same limits (see <a href="/direct-tax/itr/section-44ad-presumptive/">Section 44AD</a>)</li>'),
    ('<li>For FY 2025-26 filing, file as per the existing Income Tax Act 1961</li>',
     '<li>For FY 2025-26 filing, file under the Income-tax Act, 1961</li>'),
    # proposal-era wording about the 2025 Act (it has been in force since 1 April 2026)
    ("The new Income Tax Act 2025 will replace the Income Tax Act 1961 from <strong>FY 2026-27 (AY 2027-28)</strong> onwards. Key points:",
     "The Income-tax Act, 2025 replaced the Income-tax Act, 1961 from 1 April 2026 and applies from <strong>Tax Year 2026-27</strong> (the income of FY 2026-27, which was Assessment Year 2027-28 under the old terms). Key points:"),
    ("<strong>Section numbers change</strong> \u2014 for example, what is currently Section 80C will have a new reference number",
     "<strong>Section numbers have changed</strong> \u2014 for example, Section 80C of the 1961 Act is Section 123 of the 2025 Act"),
    ("<strong>For FY 2025-26 filing</strong> \u2014 the existing Income Tax Act 1961 applies. File your return as usual.",
     "<strong>For FY 2025-26 returns</strong> \u2014 the Income-tax Act, 1961 still applies. File as usual under the old section numbers."),
    (" for a free quote.", " to discuss your requirement."),
    (" for a free quote", " to discuss your requirement"),
    (" for a free initial consultation.", " to discuss your requirement."),
    ("fast turnaround, fully online", "handled fully online"),
    (", with no hidden charges.", "."),
    ("Get a free tax planning session", "Talk to us about tax planning"),
    ("Get a free calculation", "Ask us for a calculation"),
]
FEE_CLAIM_RE = re.compile(r"TaxAMC charges transparent professional fees for (.+?) businesses with no hidden charges\. Fees depend on")
def sanitize_legacy(body):
    for a, b in SANITIZE:
        body = body.replace(a, b)
    body = FEE_CLAIM_RE.sub(lambda m: "Professional fees for " + m.group(1) + " businesses depend on", body)
    return body

def fit_title(title, label):
    """Keep SERP titles within 60 characters: drop trailing brand parts, else fall back to the page label."""
    t = re.sub(r"\s+", " ", html.unescape(title)).strip()
    if len(t) <= 60: return t
    core = re.split(r"\s+[|\u2013\u2014]\s+|\s+-\s+", t)[0].strip()
    if len(core) + 9 <= 60: return core + " | TaxAMC"
    lab = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", label))).strip()
    return (lab + " | TaxAMC") if len(lab) + 9 <= 60 else lab[:60].rsplit(" ", 1)[0]

def fit_desc(desc, limit=158):
    d = re.sub(r"\s+", " ", html.unescape(desc or "")).strip()
    if len(d) <= limit: return d
    cut = d[:limit]
    k = max(cut.rfind(". "), cut.rfind("? "), cut.rfind("! "))
    if k >= 90: return cut[:k + 1]
    return cut.rsplit(" ", 1)[0].rstrip(",;:- ") + "..."

# ---- owner decision 2026-11-29: no "expert" self-descriptions anywhere ("expert CA services" -> "CA services", "consult our experts" -> "consult us")
_EXPERT_RULES = [
    (re.compile(r"consult our experts directly", re.I), "consult us directly"),
    (re.compile(r"consult our experts", re.I), "consult us"),
    (re.compile(r"Expert assistance \u2014 100% online"), "Assistance \u2014 100% online"),
    (re.compile(r"\b(Expert|expert)(,)? (?=industry-specific)"), ""),
]
_EXPERT_ANY = re.compile(r"\b([Ee])xpert ")
def neutralise_claims(text):
    for rx, rep in _EXPERT_RULES:
        text = rx.sub(rep, text)
    def sub(m):
        # drop the word; if it started a sentence or phrase, capitalise what follows
        nxt = text[m.end():m.end() + 1]
        return "" if m.group(1) == "e" else ""
    out, i = [], 0
    for m in _EXPERT_ANY.finditer(text):
        out.append(text[i:m.start()])
        i = m.end()
        if m.group(1) == "E" and i < len(text):
            out.append(text[i].upper()); i += 1
    out.append(text[i:])
    text = "".join(out)
    text = re.sub(r"\s*\bexpert(\.\.\.)", r"\1", text)
    return re.sub(r"\bexperts\b", "specialists", text)

def extra_faq_html(node_id, content_dir):
    """Optional FAQs for older (legacy-sourced) pages: content/_faq_extra/<node id>.json = [[question, answer_html], ...]"""
    fp = os.path.join(content_dir, "_faq_extra", node_id + ".json")
    if not os.path.isfile(fp): return ""
    faqs = json.load(open(fp, encoding="utf-8"))
    ent = [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": " ".join(re.sub("<[^>]+>", " ", a).split())}} for q, a in faqs]
    sec = "<h2>Frequently Asked Questions</h2>\n" + "\n".join("<h3>%s</h3>\n<p>%s</p>" % (q, a) for q, a in faqs)
    ld = json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": ent}, ensure_ascii=False)
    return "\n" + sec + '\n<script type="application/ld+json">' + ld + "</script>\n"

def parse_source(node, content_dir):
    """Fill node.page from the existing page or from content/<id>.html. Returns True if content exists."""
    frag = os.path.join(content_dir, node.id + ".html")
    if node.source and os.path.isfile(os.path.join(LEGACY, node.source)) and not os.path.isfile(frag):
        raw = read(os.path.join(LEGACY, node.source))
        tag = re.search(r'<span class="tag">(.*?)</span>', raw, re.S)
        h1 = re.search(r"<h1[^>]*>(.*?)</h1>", raw, re.S)
        s, e = grab_div(raw, "content")
        if s is None: return False
        body = raw[s:e]
        body = re.sub(r'^<div[^>]*>', '', body, count=1)
        body = body[:body.rfind("</div>")]
        body = remove_divs(body, ["cta", "disc", "cta-box", "disclaimer-box"])
        ts, te = grab_div(raw, "toc")
        node.page = dict(
            title=html.unescape(re.search(r"<title>(.*?)</title>", raw, re.S).group(1)).strip() if "<title>" in raw else node.label,
            description=meta(raw, "description"),
            h1=h1.group(1).strip() if h1 else node.label,
            body=sanitize_legacy(body) + extra_faq_html(node.id, content_dir), toc=raw[ts:te] if ts is not None else "", origin=os.path.dirname(node.source))
        return True
    if os.path.isfile(frag):
        raw = read(frag)
        g = lambda k: (re.search(r"<!--\s*%s:\s*(.*?)\s*-->" % k, raw, re.S) or [None, ""])[1]
        node.page = dict(title=g("TITLE") or node.label, description=g("DESC"), h1=g("H1") or node.label,
                         body=re.sub(r"<!--\s*(TITLE|DESC|H1):.*?-->", "", raw, flags=re.S), toc="", origin=None)
        return True
    return False

def fix_links(body, origin, base, old2new):
    def js_nav(m):   # onclick="window.location.href='services/x.html'"
        url = m.group(2)
        if re.match(r"(https?:|#|//)", url) or origin is None: return m.group(0)
        path, frag = (url.split("#", 1) + [""])[:2]
        target = posixpath.normpath(posixpath.join(origin, path))
        new = old2new.get(target)
        return "%s%s%s%s" % (m.group(1), base + (new if new else target), ("#" + frag) if frag else "", m.group(3))
    body = re.sub(r"(location\.href\s*=\s*')([^']+)(')", js_nav, body)
    def resolve(m):
        attr, url = m.group(1), m.group(2)
        if url.startswith("/") and not url.startswith("//"):      # root-relative link, make it relative to this page
            return '%s="%s%s"' % (attr, base, url[1:])
        if re.match(r"(https?:|mailto:|tel:|#|javascript:|data:|//)", url, re.I) or origin is None:
            return m.group(0)
        path, frag = (url.split("#", 1) + [""])[:2]
        if not path: return m.group(0)
        target = posixpath.normpath(posixpath.join(origin, path))
        new = old2new.get(target)
        out = base + (new if new else target)
        return '%s="%s%s"' % (attr, out, ("#" + frag) if frag else "")
    return re.sub(r'\b(href|src)="([^"]*)"', resolve, body)

# ------------------------------------------------------------------ main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=".", help="folder to write the new silo folders into (default: repo root)")
    ap.add_argument("--content", default="content", help="folder with HTML for NEW pages")
    ap.add_argument("--legacy", default="_legacy", help="folder that holds the OLD pages the new pages are built from (default: _legacy)")
    a = ap.parse_args()
    # Safety check: stop before anything is written if the source folders are missing.
    if (not os.path.isdir(a.content)
            or not os.path.isfile(os.path.join(a.legacy, "index.html"))
            or os.path.abspath(a.legacy) == os.path.abspath(".")):
        raise SystemExit(
            "BUILD STOPPED. No files were changed.\n"
            "This build needs the '%s' and '%s' folders. The '%s' folder must not be the site root.\n"
            "Run it in the toolkit folder, not in the website repository." % (a.content, a.legacy, a.legacy))
    global LEGACY
    LEGACY = a.legacy

    hubs = build_tree()
    nodes = list(walk(hubs))
    byid = {n.id: n for n in nodes}

    # 1. which pages have content?
    for n in nodes:
        if n.kind == "spoke" or n.source or os.path.isfile(os.path.join(a.content, n.id + ".html")):
            n.published = parse_source(n, a.content)
    for p in [n for n in nodes if n.kind == "pillar"]:
        if not p.published:
            p.published = any(c.published for c in p.children) and bool(p.intro)
    for h in hubs:
        h.published = any(c.published for c in h.children)

    # 2. old-URL -> new-URL table (used to rewrite links inside reused content)
    old2new = {n.source: n.path for n in nodes if n.source and n.published}   # overridden pages keep their old link mapping too
    for old, nid in silo_map.LEGACY_ALIASES.items():
        if nid and byid.get(nid) is not None and byid[nid].published:
            old2new[old] = byid[nid].path

    env = Environment(loader=FileSystemLoader("templates"), autoescape=False)
    written, skipped = [], []

    def card(n, base):
        blurb = short(n.page.get("description", "")) if n.page else short(n.intro)
        return dict(label=n.label, href=base + n.path, blurb=blurb)

    for n in nodes:
        if not n.published:
            auto = n.kind == "pillar" and not n.source and n.intro   # auto overview page: appears by itself once its first spoke exists
            if n.kind != "hub" and not auto: skipped.append(n)
            continue
        base = rel_base(n.path)
        wa = "https://wa.me/%s?text=%s" % (WA, quote("Hello! I need help with %s. I found TaxAMC online." % n.label))
        canonical = "%s/%s" % (SITE, n.path)

        crumbs = [dict(name="Home", href=base + "index.html")]
        chain = []; cur = n
        while cur: chain.insert(0, cur); cur = cur.parent
        for c in chain[:-1]:
            crumbs.append(dict(name=c.label, href=base + c.path))
        crumbs.append(dict(name=n.label, href=""))
        urls = [SITE + "/"] + [SITE + "/" + c.path for c in chain]
        bc = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": c["name"], "item": urls[i]}
            for i, c in enumerate(crumbs)]}

        kids = [c for c in n.children if c.published]
        lat = []
        for lid in n.lateral_ids[:2]:
            t = byid.get(lid)
            if t and t.published:
                lat.append(dict(href=base + t.path, anchor=t.anchor if t.kind != "spoke" else t.label))

        ctx = dict(base=base, canonical=canonical, wa_url=wa, label=n.label, crumbs=crumbs,
                   firm_schema=json.dumps(FIRM, ensure_ascii=False),
                   breadcrumb_schema=json.dumps(bc, ensure_ascii=False), lateral=lat, noindex=False,
                   hub_links=[dict(label=h.label, href=base + h.path) for h in hubs if h.published])

        if n.kind == "hub":
            ctx.update(hub_slug=n.slug, hub_label=n.label, page_type="hub")
            groups = []
            for pil in kids:
                sp = [c for c in pil.children if c.published]
                if sp or pil.published:
                    groups.append(dict(label=pil.label, href=base + pil.path, card=card(pil, base), spokes=[card(c, base) for c in sp]))
            ctx.update(groups=groups)
            title = n.d.get("title", n.label)
            ctx.update(title=fit_title(title + " | TaxAMC", n.label), description=short(n.intro, 155), h1=title, tag=n.label,
                       intro=n.intro, children=[card(k, base) for k in kids], body_html="",
                       section_heading="Choose a Service" if n.slug != "industries" else "Choose Your Industry",
                       page_schema=json.dumps({"@context": "https://schema.org", "@type": "CollectionPage", "name": title,
                                               "url": canonical, "isPartOf": {"@id": SITE + "/#business"}}, ensure_ascii=False))
            tpl = "silo/hub.html"
        else:
            pg = n.page
            body = fix_links(pg["body"], pg["origin"], base, old2new) if pg else ""
            toc = fix_links(pg["toc"], pg["origin"], base, old2new) if pg and pg.get("toc") else ""
            title = fit_title(pg["title"], n.label) if pg else n.label + " | TaxAMC"
            desc = fit_desc(pg["description"]) if pg else short(n.intro, 155)
            h1 = pg["h1"] if pg else n.label
            hubnode = chain[0]
            sib = []
            if n.kind == "pillar" and n.parent is not None:
                sib = [card(q, base) for q in n.parent.children if q is not n and q.published]
            ctx.update(sibling_pillars=sib, sibling_hub=(n.parent.label if n.parent is not None else ""))
            plain_body = re.sub(r"<[^>]+>", " ", body)
            act_note = pg.get("origin") is not None and (chain[0].slug == "direct-tax" or bool(ACT_RE.search(plain_body))) and "Income-tax Act, 2025" not in plain_body and chain[0].slug != "gst"
            sec_guide = section_map_2025.guide_for(plain_body) if act_note else []
            if act_note and pg.get("origin") is not None and chain[0].slug == "direct-tax":
                body = section_map_2025.annotate_inline(body)
            ctx.update(act_note=act_note, sec_guide=sec_guide, title=title, description=desc, h1=h1, tag=hubnode.label, body_html=body, toc_html=toc,
                       intro=n.intro, children=[card(k, base) for k in kids],
                       hub_href=base + hubnode.path, hub_label=hubnode.label,
                       hub_slug=hubnode.slug, page_type=n.kind)
            if n.kind == "pillar":
                ctx["page_schema"] = json.dumps({"@context": "https://schema.org", "@type": "Service", "name": n.label,
                    "serviceType": n.label, "description": desc, "url": canonical,
                    "provider": {"@id": SITE + "/#business"}, "areaServed": {"@type": "Country", "name": "India"}}, ensure_ascii=False)
                tpl = "silo/pillar.html"
            else:
                par = n.parent
                ctx.update(pillar_href=base + par.path, pillar_anchor=par.anchor)
                ctx["page_schema"] = json.dumps({"@context": "https://schema.org", "@type": "Article", "headline": re.sub("<[^>]+>", "", h1)[:110],
                    "description": desc, "mainEntityOfPage": canonical, "dateModified": TODAY,
                    "author": {"@id": SITE + "/#business"}, "publisher": {"@id": SITE + "/#business"}, "isPartOf": SITE + "/" + par.path}, ensure_ascii=False)
                tpl = "silo/spoke.html"

        if ctx.get("act_note"): ACT_NOTES[0] += 1
        outdir = os.path.join(a.out, n.path)
        os.makedirs(outdir, exist_ok=True)
        with open(os.path.join(outdir, "index.html"), "w", encoding="utf-8") as f:
            f.write(neutralise_claims(env.get_template(tpl).render(**ctx)))
        written.append(n)

    # silo.css next to common.css
    if os.path.abspath(a.out) != os.path.abspath("."):
        import shutil; shutil.copy("silo.css", os.path.join(a.out, "silo.css"))

    # ---- homepage + main pages (re-linked to the new URLs) and generated list pages
    extra_files = []
    def write_text(rel, text):
        full = os.path.join(a.out, rel); os.makedirs(os.path.dirname(full) or ".", exist_ok=True)
        with open(full, "w", encoding="utf-8") as fh: fh.write(neutralise_claims(text))
        extra_files.append(full)
    wa_home = "https://wa.me/%s?text=%s" % (WA, quote("Hello! I need CA services. I found TaxAMC online."))
    if home_content and getattr(home_content, "MODE", "legacy") == "template" and os.path.isfile("templates/silo/home.html"):
        hub_cards = []
        for h in hubs:
            if not h.published or h.slug == "industries": continue
            tops = [c for c in h.children if c.published][:4]
            hub_cards.append(dict(label=h.label, href=h.path, intro=h.intro, top=[dict(label=c.label, href=c.path) for c in tops]))
        sit = [dict(label=t, href=byid[i].path) for i, t in home_content.SITUATIONS if i in byid and byid[i].published]
        ind = byid.get("industries")
        ind_links = [dict(label=k.label, href=k.path) for k in (ind.children if ind else []) if k.published][:6]
        faqs = [dict(q=q, a=ans) for q, ans in home_content.FAQS]
        plain = lambda t: re.sub(r"\s+", " ", re.sub("<[^>]+>", " ", html.unescape(t))).strip()
        firm = dict(FIRM)
        firm.update({"@type": ["ProfessionalService", "AccountingService"], "image": SITE + "/og-image.png", "logo": SITE + "/favicon-512.png",
            "slogan": "Takes your business as seriously as you do",
            "description": home_content.DESCRIPTION, "geo": {"@type": "GeoCoordinates", "latitude": 28.73, "longitude": 77.775},
            "knowsAbout": ["GST registration", "GST returns", "GST notices", "Income tax return filing", "Tax audit", "Company registration",
                           "LLP registration", "ROC compliance", "MSME schemes", "Business loans and project reports"],
            "hasOfferCatalog": {"@type": "OfferCatalog", "name": "CA services",
                "itemListElement": [{"@type": "OfferCatalog", "name": c["label"], "url": SITE + "/" + c["href"]} for c in hub_cards]}})
        web = {"@context": "https://schema.org", "@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/",
               "name": "TaxAMC | CA Mayank Agarwal", "alternateName": ["TaxAMC", "Agarwal Mayank & Company"],
               "publisher": {"@id": SITE + "/#business"}, "inLanguage": "en-IN"}
        faq_schema = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": f["q"], "acceptedAnswer": {"@type": "Answer", "text": plain(f["a"])}} for f in faqs]}
        write_text("index.html", env.get_template("silo/home.html").render(
            site=SITE, title=home_content.TITLE, description=home_content.DESCRIPTION, wa_url=wa_home, hubs=hub_cards, situations=sit,
            industries=ind_links, industries_href=ind.path if ind else "", faqs=faqs, updated=date.today().strftime("%d %B %Y"),
            firm_schema=json.dumps(firm, ensure_ascii=False), website_schema=json.dumps(web, ensure_ascii=False),
            faq_schema=json.dumps(faq_schema, ensure_ascii=False)))
    elif os.path.isfile(os.path.join(a.legacy, "index.html")):
        raw = fix_links(read(os.path.join(a.legacy, "index.html")), "", "", old2new)
        if os.path.basename(os.path.dirname(os.path.join(a.out, "x"))) == os.path.basename(a.out) or True:
            import home_content as _hc
            raw = re.sub(r'(<meta name="description" content=")[^"]*(")', lambda m: m.group(1) + _hc.DESCRIPTION.replace("&", "&amp;") + m.group(2), raw, count=1)  # homepage meta description from home_content
            raw = re.sub(r'(<meta property="og:description" content=")[^"]*(")', lambda m: m.group(1) + _hc.DESCRIPTION.replace("&", "&amp;") + m.group(2), raw, count=1)
            raw = re.sub(r'(<meta name="twitter:description" content=")[^"]*(")', lambda m: m.group(1) + _hc.DESCRIPTION.replace("&", "&amp;") + m.group(2), raw, count=1)
            raw = re.sub(r"<title>.*?</title>", "<title>%s</title>" % _hc.TITLE.replace("&", "&amp;"), raw, count=1, flags=re.S)
            raw = re.sub(r'"@type": "WebSite", "@id": "https://taxamc\.com/#website", "name": "[^"]*", "alternateName": \[[^\]]*\]',
                         '"@type": "WebSite", "@id": "https://taxamc.com/#website", "name": "TaxAMC | CA Mayank Agarwal", "alternateName": ["TaxAMC", "Agarwal Mayank & Company"]', raw, count=1)  # Option A site name
        raw = re.sub(r'"name": "TaxAMC",(\s*)"alternateName": "Agarwal Mayank & Company"', lambda m: '"name": "TaxAMC | CA Mayank Agarwal",' + m.group(1) + '"alternateName": ["TaxAMC", "Agarwal Mayank & Company"]', raw, count=1)  # Option A site name in homepage WebSite schema
        raw = re.sub(r'"name": "TaxAMC", "alternateName": \[[^\]]*\]', '"name": "TaxAMC | CA Mayank Agarwal", "alternateName": ["TaxAMC", "Agarwal Mayank & Company"]', raw, count=1)  # Option A site name (single-line schema form)
        raw = re.sub(r'"name":\s*"TaxAMC",\s*"alternateName":\s*(?:"Agarwal Mayank & Company"|\[[^\]]*\])', '"name": "TaxAMC | CA Mayank Agarwal", "alternateName": ["TaxAMC", "Agarwal Mayank & Company"]', raw, count=1)  # Option A site name, any whitespace
        raw = raw.replace('<li><a href="#about">About</a></li>', '<li><a href="main/about-us.html">About Us</a></li>')  # top bar About goes to the About Us page
        raw = re.sub(r"<!-- Exit Intent Lead Magnet Popup -->.*?if \(e\.target === this\) closeExitPopup\(\);\s*\}\);\s*</script>", "", raw, flags=re.S)  # old exit-intent popup removed
        hub_cards = [dict(label=h.label, href=h.path) for h in hubs if h.published and h.slug != "industries"]
        plain = lambda t: re.sub(r"\s+", " ", re.sub("<[^>]+>", " ", html.unescape(t))).strip()
        sit = [dict(label=t, href=byid[i].path) for i, t in home_content.SITUATIONS if i in byid and byid[i].published] if home_content else []
        faqs = [dict(q=q, a=ans) for q, ans in home_content.FAQS] if home_content else []
        # (a) replace every JSON-LD block with one clean, consistent set
        raw = re.sub(r'\s*<script type="application/ld\+json">.*?</script>', "", raw, flags=re.S)
        firm = dict(FIRM)
        firm["hasOfferCatalog"] = {"@type": "OfferCatalog", "name": "CA services", "itemListElement": [
            {"@type": "OfferCatalog", "name": c["label"], "url": SITE + "/" + c["href"]} for c in hub_cards]}
        web = {"@context": "https://schema.org", "@type": "WebSite", "@id": SITE + "/#website", "name": "TaxAMC | CA Mayank Agarwal",
               "alternateName": ["TaxAMC", "Agarwal Mayank & Company"], "url": SITE + "/", "inLanguage": "en-IN", "publisher": {"@id": SITE + "/#business"}}
        faqld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": f["q"], "acceptedAnswer": {"@type": "Answer", "text": plain(f["a"])}} for f in faqs]}
        ld = "".join('\n    <script type="application/ld+json">%s</script>' % json.dumps(x, ensure_ascii=False) for x in (firm, web, faqld))
        raw = raw.replace('<link rel="canonical" href="https://taxamc.com/">', '<link rel="canonical" href="https://taxamc.com/">' + ld, 1)
        # (b) small head fixes
        raw = re.sub(r'\s*<meta name="twitter:site_name"[^>]*>', "", raw)
        raw = raw.replace('<meta name="viewport" content="width=device-width, initial-scale=1.0">',
            '<meta name="viewport" content="width=device-width, initial-scale=1.0">\n    <meta name="robots" content="index,follow,max-snippet:-1,max-image-preview:large">', 1)
        css = """<style id="tx-home-extras">
.tx-quick{background:#fff;border-bottom:1px solid #eee;padding:34px 24px}
.tx-quick-in{max-width:1100px;margin:0 auto;border-left:5px solid var(--accent);padding:4px 0 4px 22px}
.tx-quick h2{font-size:1.25rem;color:var(--primary);margin-bottom:8px;font-weight:700}
.tx-quick p{font-size:1.02rem;line-height:1.8;color:#444}
.tx-sec{padding:56px 24px;max-width:1100px;margin:0 auto}
.tx-chips{display:flex;flex-wrap:wrap;gap:10px;justify-content:center;margin-top:22px}
.tx-chips a{background:#fff;border:1.5px solid #e2e2e2;border-radius:24px;padding:9px 17px;font-size:.88rem;font-weight:500;color:var(--primary);text-decoration:none;transition:all .2s}
.tx-chips a:hover{border-color:var(--accent);color:var(--accent-dark);transform:translateY(-1px)}
.tx-faq{background:#f6f6f6;padding:56px 24px}
.tx-faq-in{max-width:900px;margin:0 auto}
.tx-faq h3{font-size:1.02rem;color:var(--primary);margin:22px 0 6px;font-weight:600}
.tx-faq p{line-height:1.8;color:#444;font-size:.95rem}
.tx-faq a,.tx-quick a{color:var(--accent-dark)}
</style>
"""
        quick = """<section class="tx-quick" aria-label="Quick answer"><div class="tx-quick-in"><h2>What does TaxAMC do?</h2>
<p><strong>TaxAMC is the online practice of Agarwal Mayank &amp; Company, a Chartered Accountant firm based in Hapur, Uttar Pradesh.</strong> We handle GST registration, returns and notices; income tax returns, tax audit and notices; private limited company, LLP and other business registrations; ROC annual compliance, accounting and payroll; and MSME, loan and funding support. Clients work with us by WhatsApp, phone and email from anywhere in India.</p></div></section>
"""
        chips = "".join('<a href="%s">%s</a>' % (c["href"], html.escape(c["label"])) for c in sit)
        sitsec = """<section class="tx-sec" id="situations"><div class="section-label">FIND HELP</div><h2 class="section-title">Find Help for Your Situation</h2>
<p class="section-description">The questions we are asked most often, each with a detailed guide.</p><div class="tx-chips">%s</div></section>
""" % chips
        faqsec = '<section class="tx-faq" id="faq"><div class="tx-faq-in"><div class="section-label">FAQ</div><h2 class="section-title">Frequently Asked Questions</h2>%s</div></section>\n' % \
                 "".join("<h3>%s</h3><p>%s</p>" % (html.escape(f["q"]), f["a"]) for f in faqs)
        for marker, block in (("    <!-- Services Section -->", quick), ("    <!-- Stats Section -->", sitsec), ('    <section class="contact-form-section" id="contact">', faqsec)):
            if marker in raw: raw = raw.replace(marker, block + marker, 1)
            else: print("WARNING: homepage marker not found:", marker.strip()[:40])
        raw = raw.replace("</head>", css + "</head>", 1)
        write_text("index.html", raw)
    for name in ("ca-in-hapur.html", "disclaimer.html"):
        src = os.path.join(a.legacy, "main", name)
        if os.path.isfile(src):
            write_text("main/" + name, fix_links(read(src), "main", "../", old2new))
    # ---- static policy pages written from content/_static/ (Privacy Policy)
    _abt = os.path.join("content", "_static", "about-us.html")
    if os.path.isfile(_abt):
        _urla = SITE + "/main/about-us.html"
        write_text("main/about-us.html", env.get_template("silo/page.html").render(
            base="../", canonical=_urla, title="About Us | Agarwal Mayank & Co., Hapur CA",
            description="About Agarwal Mayank & Company, a Chartered Accountant practice in Hapur serving clients across India: GST, income tax, company registration, ROC and accounting.",
            h1="About Agarwal Mayank & Company", tag="ABOUT US", body_html=read(_abt),
            crumbs=[dict(name="Home", href="../index.html"), dict(name="About Us", href="")], noindex=False,
            hub_links=[dict(label=h.label, href="../" + h.path) for h in hubs if h.published],
            firm_schema=json.dumps(FIRM, ensure_ascii=False),
            page_schema=json.dumps({"@context": "https://schema.org", "@type": "AboutPage", "name": "About Us", "url": _urla}, ensure_ascii=False),
            breadcrumb_schema=json.dumps({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
                {"@type": "ListItem", "position": 2, "name": "About Us", "item": _urla}]}, ensure_ascii=False)))
    _pph = os.path.join("content", "_static", "privacy-policy-hi.html")
    if os.path.isfile(_pph):
        _urlh = SITE + "/main/privacy-policy-hi.html"
        write_text("main/privacy-policy-hi.html", env.get_template("silo/page.html").render(
            base="../", canonical=_urlh, title="गोपनीयता नीति | TaxAMC", lang="hi",
            description="taxamc.com की गोपनीयता नीति हिंदी में, DPDP अधिनियम 2023 के अनुसार: डेटा, सहमति, कुकीज़ और आपके अधिकार।",
            h1="गोपनीयता नीति", tag="LEGAL", body_html=read(_pph),
            crumbs=[dict(name="Home", href="../index.html"), dict(name="गोपनीयता नीति", href="")], noindex=True,
            hub_links=[dict(label=h.label, href="../" + h.path) for h in hubs if h.published],
            firm_schema=json.dumps(FIRM, ensure_ascii=False),
            page_schema=json.dumps({"@context": "https://schema.org", "@type": "WebPage", "name": "गोपनीयता नीति", "url": _urlh}, ensure_ascii=False),
            breadcrumb_schema=json.dumps({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
                {"@type": "ListItem", "position": 2, "name": "गोपनीयता नीति", "item": _urlh}]}, ensure_ascii=False)))
    _pp = os.path.join("content", "_static", "privacy-policy.html")
    if os.path.isfile(_pp):
        _url = SITE + "/main/privacy-policy.html"
        _t = "Privacy Policy"
        write_text("main/privacy-policy.html", env.get_template("silo/page.html").render(
            base="../", canonical=_url, title="Privacy Policy | TaxAMC",
            description="How Agarwal Mayank & Company, Chartered Accountants, handles information shared through taxamc.com: enquiry form, WhatsApp, analytics and cookies.",
            h1=_t, tag="LEGAL", body_html=read(_pp),
            crumbs=[dict(name="Home", href="../index.html"), dict(name=_t, href="")], noindex=True,
            hub_links=[dict(label=h.label, href="../" + h.path) for h in hubs if h.published],
            firm_schema=json.dumps(FIRM, ensure_ascii=False),
            page_schema=json.dumps({"@context": "https://schema.org", "@type": "WebPage", "name": _t, "url": _url}, ensure_ascii=False),
            breadcrumb_schema=json.dumps({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
                {"@type": "ListItem", "position": 2, "name": _t, "item": _url}]}, ensure_ascii=False)))
    # ---- remove links whose target page is not part of the new site (keeps the text)
    removed = {}
    def unwrap(path):
        d = os.path.dirname(path); raw = read(path)
        def chk(m):
            url = m.group(1)
            if re.match(r"(https?:|mailto:|tel:|#|javascript:|data:|//|\s*$)", url, re.I): return m.group(0)
            t = os.path.normpath(os.path.join(d, url.split("#")[0].split("?")[0]))
            if os.path.isfile(t) or os.path.isfile(os.path.join(t, "index.html")): return m.group(0)
            removed[os.path.relpath(t, a.out)] = removed.get(os.path.relpath(t, a.out), 0) + 1
            return m.group(2)
        new = re.sub(r'<a\b[^>]*?\bhref="([^"]*)"[^>]*>(.*?)</a>', chk, raw, flags=re.S)
        if new != raw:
            with open(path, "w", encoding="utf-8") as fh: fh.write(new)
    for n in written: unwrap(os.path.join(a.out, n.path, "index.html"))
    for f in extra_files: unwrap(f)

    # sitemap.xml, main/sitemap.html and main/articles.html are written by update_sitemap.py (called at the end)

    # ---- llms.txt (for AI assistants) and robots.txt
    def desc_of(n): return short((n.page.get("description") if n.page else "") or n.intro or n.label, 140)
    L = ["# TaxAMC - Agarwal Mayank & Company, Chartered Accountants", "",
         "> TaxAMC is the online practice of Agarwal Mayank & Company, a Chartered Accountant firm based in Hapur, Uttar Pradesh, India. "
         "It serves businesses and individuals across India with GST, income tax, tax audit, company and LLP registration, ROC compliance, accounting, payroll and MSME finance support.", "",
         "Key facts:", "- Firm: Agarwal Mayank & Company, Chartered Accountants (brand: TaxAMC)",
         "- Office: 1097, Surya Vihar, Delhi Road, Hapur - 245101, Uttar Pradesh, India",
         "- Contact: WhatsApp and phone +91-9045222870, email contact@taxamc.com",
         "- Service area: all of India online; in person in Hapur, Ghaziabad, Meerut, Noida and Delhi NCR",
         "- Tax law note: the Income-tax Act, 2025 applies from 1 April 2026 (Tax Year 2026-27); FY 2025-26 is governed by the Income-tax Act, 1961",
         "- Guides are general information, not legal or tax advice", ""]
    for h in hubs:
        if not h.published: continue
        L.append("## %s" % h.label)
        L.append("- [%s](%s/%s): %s" % (h.label, SITE, h.path, short(h.intro, 140)))
        for c in h.children:
            if not c.published: continue
            L.append("- [%s](%s/%s): %s" % (c.label, SITE, c.path, desc_of(c)))
            for k in c.children:
                if k.published: L.append("  - [%s](%s/%s): %s" % (k.label, SITE, k.path, desc_of(k)))
        L.append("")
    write_text("llms.txt", "\n".join(L))
    write_text("robots.txt", "# taxamc.com - robots.txt\nUser-agent: *\nAllow: /\n\n"
        "# AI search and assistant crawlers are welcome (GEO). Remove a block below to opt out.\n"
        + "".join("User-agent: %s\nAllow: /\n\n" % b for b in ("GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-SearchBot", "PerplexityBot", "Google-Extended", "Applebot-Extended"))
        + "Sitemap: %s/sitemap.xml\n" % SITE)

    # report
    with open(os.path.join(a.out, "silo_report.md"), "w", encoding="utf-8") as f:
        f.write("# Silo build report (%s)\n\n" % TODAY)
        f.write("- Pages built: **%d** (hubs %d, pillars %d, spokes %d)\n" % (len(written),
                sum(n.kind=="hub" for n in written), sum(n.kind=="pillar" for n in written), sum(n.kind=="spoke" for n in written)))
        f.write("- Pages still to be written: **%d**\n\n" % len(skipped))
        f.write("## Still to write (put HTML in content/<path>.html, then rebuild)\n\n")
        for n in skipped:
            f.write("- `content/%s.html`  ->  /%s  (%s)\n" % (n.id, n.path, n.label))
        f.write("\n## Links removed (target page is not in the new site; the text stays)\n\n")
        f.write("Total: %d links to %d different pages. Top targets:\n\n" % (sum(removed.values()), len(removed)))
        for k, v in sorted(removed.items(), key=lambda x: -x[1])[:25]: f.write("- %s  (%d)\n" % (k, v))
        f.write("\n## Old page -> new page (for reference)\n\n")
        for n in written:
            if n.source and n.published: f.write("- %s  ->  /%s\n" % (n.source, n.path))
    import update_sitemap
    update_sitemap.run(a.out)
    print("Built %d pages (%d carry the Income-tax Act 2025 notice), %d still to write. See silo_report.md" % (len(written), ACT_NOTES[0], len(skipped)))

if __name__ == "__main__":
    main()

# Services dropdown and homepage fallback list
import build_menu
build_menu.main(".")
