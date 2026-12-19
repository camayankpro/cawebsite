#!/usr/bin/env python3
"""
Add a noindex robots meta tag to the excluded city pages.

Usage:
    python3 noindex_excluded_cities.py <site_root> <exclude_list.txt>

- <site_root>: the repo folder (e.g. F:\\Github\\cawebsite)
- <exclude_list.txt>: one full URL per line (exclude_city_urls.txt)

Behaviour:
- Converts each URL to its file path under <site_root>.
- Inserts <meta name="robots" content="noindex, follow"> right after <head>.
- Skips files that already have a robots meta tag (safe to re-run).
- Reports missing files and files with no <head> tag, so nothing is missed.
"""
import pathlib
import re
import sys

BASE = "https://taxamc.com/"
TAG = '<meta name="robots" content="noindex, follow">'
HEAD_RE = re.compile(r"<head[^>]*>", re.I)
ROBOTS_RE = re.compile(r'<meta[^>]+name=["\']robots["\']', re.I)


def url_to_path(root: pathlib.Path, url: str) -> pathlib.Path:
    rel = url.strip().removeprefix(BASE)
    return root / rel


def main() -> int:
    if len(sys.argv) != 3:
        print(__doc__)
        return 2

    root = pathlib.Path(sys.argv[1]).resolve()
    urls = [u for u in pathlib.Path(sys.argv[2]).read_text(encoding="utf-8").splitlines() if u.strip()]

    updated, already, missing, no_head = [], [], [], []

    for url in urls:
        path = url_to_path(root, url)
        if not path.is_file():
            missing.append(str(path))
            continue

        text = path.read_text(encoding="utf-8")
        if ROBOTS_RE.search(text):
            already.append(str(path))
            continue

        match = HEAD_RE.search(text)
        if not match:
            no_head.append(str(path))
            continue

        new_text = text[: match.end()] + "\n" + TAG + text[match.end():]
        path.write_text(new_text, encoding="utf-8")
        updated.append(str(path))

    print(f"Updated:          {len(updated)}")
    print(f"Already noindexed: {len(already)}")
    print(f"Missing files:    {len(missing)}")
    print(f"No <head> tag:    {len(no_head)}")

    if missing or no_head:
        report = root / "noindex_report.txt"
        with report.open("w", encoding="utf-8") as f:
            f.write("MISSING FILES\n" + "\n".join(missing) + "\n\n")
            f.write("NO <head> TAG\n" + "\n".join(no_head) + "\n")
        print(f"Details saved to {report}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
