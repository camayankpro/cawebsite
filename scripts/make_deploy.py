"""
Build a clean, upload-ready copy of the live site.   Run from the site root:
    python scripts/build_silo.py --legacy _legacy      (rebuild first)
    python scripts/qa_check.py                          (must show 0 errors)
    python scripts/make_deploy.py [--out ../taxamc-live] [--domain taxamc.com]
The output folder is what you push to GitHub Pages. tools/, _legacy/, content/, scripts/, templates/ and
the report files never go into it.
"""
import os, sys, shutil, argparse

ap = argparse.ArgumentParser()
ap.add_argument("--out", default="../taxamc-live")
ap.add_argument("--domain", default="taxamc.com")
a = ap.parse_args()

ROOT = os.getcwd()
OUT = os.path.abspath(a.out)
EXCLUDE_TOP = {"_legacy", "content", "scripts", "templates", "tools", "silo_report.md", "START-HERE.txt",
               "start-local-server.bat", "DEPLOY-CHECKLIST.md", "__pycache__", ".git", ".github"}

if os.path.exists(OUT):
    shutil.rmtree(OUT)
os.makedirs(OUT)

n = 0
for name in sorted(os.listdir(ROOT)):
    if name in EXCLUDE_TOP or name.startswith("."):
        continue
    src = os.path.join(ROOT, name)
    dst = os.path.join(OUT, name)
    if os.path.isdir(src):
        shutil.copytree(src, dst, ignore=shutil.ignore_patterns("__pycache__", "*.pyc", "*.bak", "*.tmp", "Thumbs.db", ".DS_Store"))
    else:
        shutil.copy2(src, dst)
    n += 1

with open(os.path.join(OUT, "CNAME"), "w") as f:
    f.write(a.domain + "\n")
open(os.path.join(OUT, ".nojekyll"), "w").close()

pages = sum(1 for dp, dn, fn in os.walk(OUT) for f in fn if f.endswith(".html"))
size = sum(os.path.getsize(os.path.join(dp, f)) for dp, dn, fn in os.walk(OUT) for f in fn) / 1e6
print("Live site written to %s" % OUT)
print("  %d top-level items, %d HTML pages, %.1f MB, CNAME=%s" % (n, pages, size, a.domain))
REQUIRED = ("common.css", "common.js", "silo.css", "lead.js", "main/privacy-policy.html", "main/sitemap.html", "main/articles.html", "index.html", "sitemap.xml")
for req in REQUIRED:
    assert os.path.isfile(os.path.join(OUT, req)), "%s is missing from the live folder (run build_silo.py first)" % req
print("  Checked: required files present (%s)" % ", ".join(REQUIRED))
for bad in ("tools", "_legacy", "content", "scripts", "templates"):
    assert not os.path.exists(os.path.join(OUT, bad)), "%s leaked into the live folder" % bad
print("  Checked: tools/, _legacy/, content/, scripts/, templates/ are NOT in the live folder")
