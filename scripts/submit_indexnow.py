#!/usr/bin/env python3
"""
submit_indexnow.py - tells Bing (and other IndexNow engines) about pages that changed.

  python scripts/submit_indexnow.py --root .            # dry run: shows what would be sent
  python scripts/submit_indexnow.py --root . --send     # sends to api.indexnow.org

How it works:
  1. Makes sure <key>.txt exists in the site root (IndexNow checks this file).
  2. Compares each page's hash with the last submitted snapshot (scripts/indexnow_last.json).
  3. Sends only new or changed indexable URLs, in batches of 500.
Run it after update_sitemap.py, on the repo folder, then push.
"""
import argparse, json, os, sys, urllib.request, urllib.error

HERE = os.path.dirname(os.path.abspath(__file__))
CFG = json.load(open(os.path.join(HERE, "indexnow.json")))
KEY, HOST = CFG["key"], CFG["host"]
LAST = os.path.join(HERE, "indexnow_last.json")
STATE = os.path.join(HERE, "sitemap_state.json")
ENDPOINT = "https://api.indexnow.org/IndexNow"
BATCH = 500

def sitemap_urls(root):
    import re
    xml = open(os.path.join(root, "sitemap.xml"), encoding="utf-8").read()
    return re.findall(r"<loc>(.*?)</loc>", xml)

def url_to_rel(url):
    path = url.split("/", 3)[3] if url.count("/") >= 3 else ""
    if path == "" or path.endswith("/"):
        path = path + "index.html"
    return path

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    ap.add_argument("--send", action="store_true")
    a = ap.parse_args()
    root = os.path.abspath(a.root)

    key_file = os.path.join(root, KEY + ".txt")
    if not os.path.isfile(key_file):
        open(key_file, "w").write(KEY)
        print("created key file:", os.path.basename(key_file), "(commit and push it)")

    state = json.load(open(STATE, encoding="utf-8")) if os.path.isfile(STATE) else {}
    last = json.load(open(LAST, encoding="utf-8")) if os.path.isfile(LAST) else {}
    changed = []
    for url in sitemap_urls(root):
        rel = url_to_rel(url)
        h = (state.get(rel) or {}).get("hash")
        if h is None:
            continue
        if last.get(rel) != h:
            changed.append(url)
    print("pages changed since last submission:", len(changed))
    for u in changed[:20]:
        print("  ", u)
    if len(changed) > 20:
        print("   ... and", len(changed) - 20, "more")

    if not a.send:
        print("dry run: nothing sent. Add --send to submit.")
        return
    if not changed:
        print("nothing to send.")
        return
    for i in range(0, len(changed), BATCH):
        part = changed[i:i + BATCH]
        body = json.dumps({"host": HOST, "key": KEY,
                           "keyLocation": "https://%s/%s.txt" % (HOST, KEY),
                           "urlList": part}).encode("utf-8")
        req = urllib.request.Request(ENDPOINT, data=body, headers={"Content-Type": "application/json; charset=utf-8"})
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                print("batch", i // BATCH + 1, "sent:", len(part), "URLs, status", r.status)
        except urllib.error.HTTPError as e:
            print("batch", i // BATCH + 1, "failed, status", e.code, "(see https://www.indexnow.org)")
            sys.exit(1)
    json.dump({k: v.get("hash") for k, v in state.items() if v.get("hash")}, open(LAST, "w", encoding="utf-8"), indent=1)
    print("done. snapshot saved to indexnow_last.json")

if __name__ == "__main__":
    main()
