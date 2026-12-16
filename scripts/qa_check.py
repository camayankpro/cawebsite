"""
QA gate for the TaxAMC site. Run from the site root:  python scripts/qa_check.py [--strict]
Checks every built page (hubs, pillars, spokes, homepage, main/*.html) for the project's rules.
Exit code 1 if any ERROR is found (WARN never fails the run unless --strict).
"""
import os, re, sys, json, glob, collections

ROOT = os.getcwd()
SKIP_DIRS = {"_legacy", "content", "scripts", "templates", "tools", "dist", "assets", "node_modules", ".git"}
errors, warns = [], []

def E(p, m): errors.append((p, m))
def W(p, m): warns.append((p, m))

def pages():
    out = []
    for dp, dn, fn in os.walk(ROOT):
        dn[:] = [d for d in dn if d not in SKIP_DIRS and not d.startswith(".")]
        for f in fn:
            if f.endswith(".html"):
                out.append(os.path.relpath(os.path.join(dp, f), ROOT).replace("\\", "/"))
    return sorted(out)

def url_to_file(url, page):
    url = url.split("#")[0].split("?")[0]
    if not url: return None
    if url.startswith("/"): path = url.lstrip("/")
    else: path = os.path.normpath(os.path.join(os.path.dirname(page), url)).replace("\\", "/")
    if path == "" or path.endswith("/"): path += "index.html"
    return path

FORBIDDEN = [
    (r"\bwe\s+guarantee|\bguarantee(?:d|s)?\s+(?:results?|success|approval|refunds?|savings|outcomes?|delivery|response|acceptance|rankings?)|money[- ]back guarantee|\b(?:response|approval|results?|success|delivery|refund|savings)\s+(?:is\s+|are\s+)?guaranteed", "promotional 'guarantee' claim (ICAI advertising rules)"),
    (r"100\s*%\s*(success|approval|safe)", "success/approval claim"),
    (r"(?<!Agarwal )\bMayank\b", "personal name (CTAs must use TaxAMC CA or the firm name)", "main/about-us.html"),
    (r"\b(best|top|No\.?\s*1|number one)\s+(CA|chartered accountant|firm)\b", "superlative self-promotion"),
    (r"\bour (fee|fees|charges|price|pricing)\b[^.]{0,40}\b(Rs\.?|INR|\u20b9)\s*[\d,]+", "firm fee amount"),
    (r"\b(starting|starts)\s+(at|from)\s+(Rs\.?|INR|\u20b9)\s*[\d,]+", "'starting from' price"),
    (r"\bTODO\b|lorem ipsum|\[\[|\]\]", "placeholder text"),
    (r"(?-i:\bCHECK:)", "unresolved CHECK marker in page text"),
]

titles = collections.defaultdict(list); descs = collections.defaultdict(list)
plist = pages()
for p in plist:
    h = open(os.path.join(ROOT, p), encoding="utf-8", errors="replace").read()
    body = re.sub(r"<script.*?</script>|<style.*?</style>", " ", h, flags=re.S)
    text = re.sub(r"<[^>]+>", " ", re.sub(r"<blockquote.*?</blockquote>", " ", body, flags=re.S))
    # title / description
    m = re.search(r"<title>(.*?)</title>", h, re.S)
    if not m: E(p, "missing <title>")
    else:
        t = re.sub(r"\s+", " ", m.group(1)).strip(); titles[t].append(p)
        if len(t) > 60: W(p, "title is %d chars (over 60)" % len(t))
    m = re.search(r'<meta\s+name="description"\s+content="([^"]*)"', h)
    if not m: E(p, "missing meta description")
    else:
        d = m.group(1); descs[d].append(p)
        if len(d) > 165: W(p, "meta description is %d chars" % len(d))
        if len(d) < 70: W(p, "meta description is short (%d chars)" % len(d))
    n_h1 = len(re.findall(r"<h1[\s>]", h))
    if n_h1 != 1: E(p, "has %d <h1> tags (need exactly 1)" % n_h1)
    if 'rel="canonical"' not in h: W(p, "no canonical link")
    # JSON-LD
    for blk in re.findall(r'<script type="application/ld\+json">(.*?)</script>', h, re.S):
        try: json.loads(blk)
        except Exception as ex: E(p, "invalid JSON-LD: %s" % str(ex)[:60])
    # forbidden phrases
    for rule in FORBIDDEN:
        rx, why = rule[0], rule[1]
        exempt = rule[2] if len(rule) > 2 else None   # page allowed to use this rule's pattern (e.g. founder profile)
        if exempt and p == exempt: continue
        mm = re.search(rx, text, re.I)
        if mm:
            s = max(0, mm.start() - 30); E(p, "%s: ...%s..." % (why, re.sub(r"\s+", " ", text[s:mm.end() + 30]).strip()))
    # links and images
    for href in set(re.findall(r'href="([^"]+)"', h)):
        if re.match(r"(https?:|mailto:|tel:|javascript:|#|whatsapp:|sms:|data:)", href): continue
        f = url_to_file(href, p)
        if f and not os.path.exists(os.path.join(ROOT, f)) and not os.path.isdir(os.path.join(ROOT, f.rsplit("/index.html", 1)[0])):
            E(p, "broken link: %s" % href)
    for src in set(re.findall(r'src="([^"]+)"', h)):
        if re.match(r"(https?:|data:|//)", src): continue
        f = url_to_file(src, p)
        if f and not os.path.exists(os.path.join(ROOT, f)): W(p, "missing image/script: %s" % src)
    # thin content for silo pages
    words = len(text.split())
    if re.match(r"(gst|direct-tax|business-setup|corporate-compliance|schemes-and-finance|industries)/.+/.+/index\.html", p) and words < 450:
        W(p, "thin page (%d words)" % words)
    # conversion features: lead box on every hub/pillar/spoke, lead.js on silo pages, no old popup or pill
    if re.match(r"(gst|direct-tax|business-setup|corporate-compliance|schemes-and-finance|industries)/(.+/)?index\.html", p):
        if p.split("/")[0] in ("gst","direct-tax","business-setup","corporate-compliance","schemes-and-finance","industries") and h.count('id="lead-form"') != 1:
            E(p, "lead form missing or duplicated (need exactly one id=lead-form)")
        if "lead.js" not in h: E(p, "lead.js not loaded")
        if "initPopup(" in h: E(p, "old exit-intent popup call still present")
        if 'main/privacy-policy.html' not in h: E(p, "lead box does not link to the Privacy Policy")
    # links to tools/ or _legacy/
    if re.search(r'href="[^"]*(/tools/|_legacy/)', h): E(p, "links to tools/ or _legacy/ (not part of the live site)")

for t, ps in titles.items():
    if len(ps) > 1: W(ps[0], "duplicate title shared by %d pages: %s" % (len(ps), ", ".join(ps[:3])))
for d, ps in descs.items():
    if len(ps) > 1: W(ps[0], "duplicate meta description shared by %d pages" % len(ps))

# sitemap check
sm = os.path.join(ROOT, "sitemap.xml")
if os.path.exists(sm):
    locs = re.findall(r"<loc>https?://[^/]+/?([^<]*)</loc>", open(sm, encoding="utf-8").read())
    for l in locs:
        f = (l or "index.html"); f = f + "index.html" if f.endswith("/") or f == "" else f
        if not os.path.exists(os.path.join(ROOT, f)): E("sitemap.xml", "lists a page that does not exist: /%s" % l)
    silo = [p for p in plist if p.endswith("/index.html") and p != "index.html"]
    missing = [p for p in silo if p.rsplit("index.html", 1)[0] not in set(locs)]
    if missing: W("sitemap.xml", "%d built pages are not in the sitemap (e.g. %s)" % (len(missing), missing[0]))

strict = "--strict" in sys.argv
print("Checked %d pages" % len(plist))
for p, m in errors: print("ERROR  %s  %s" % (p, m))
for p, m in warns:  print("WARN   %s  %s" % (p, m))
print("\n%d errors, %d warnings" % (len(errors), len(warns)))
sys.exit(1 if errors or (strict and warns) else 0)
