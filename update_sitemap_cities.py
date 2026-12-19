#!/usr/bin/env python3
"""
Update the sitemaps after the city page split.

Usage:
    python3 update_sitemap_cities.py <site_root> <keep_list.txt> <exclude_list.txt>

- Adds the kept city URLs and the Hapur main page to sitemap.xml.
- Removes the excluded city URLs from sitemap-cities.xml.
- Never removes an existing URL from sitemap.xml, and never adds a duplicate.
"""
import pathlib
import re
import sys
from xml.sax.saxutils import escape

HAPUR_MAIN = "https://taxamc.com/main/ca-in-hapur.html"
LOC_RE = re.compile(r"<loc>(.*?)</loc>")


def read_urls(path: pathlib.Path) -> list:
    return [u.strip() for u in path.read_text(encoding="utf-8").splitlines() if u.strip()]


def urlset_entry(url: str, lastmod: str) -> str:
    return (
        "  <url>\n"
        f"    <loc>{escape(url)}</loc>\n"
        f"    <lastmod>{lastmod}</lastmod>\n"
        "  </url>"
    )


def main() -> int:
    if len(sys.argv) != 4:
        print(__doc__)
        return 2

    root = pathlib.Path(sys.argv[1]).resolve()
    keep = read_urls(pathlib.Path(sys.argv[2]))
    exclude = set(read_urls(pathlib.Path(sys.argv[3])))

    if HAPUR_MAIN not in keep:
        keep.append(HAPUR_MAIN)

    # 1. Add kept URLs to sitemap.xml
    main_sitemap = root / "sitemap.xml"
    main_text = main_sitemap.read_text(encoding="utf-8")
    existing = set(LOC_RE.findall(main_text))
    today = __import__("datetime").date.today().isoformat()

    to_add = [u for u in keep if u not in existing]
    if to_add:
        entries = "\n".join(urlset_entry(u, today) for u in to_add)
        main_text = main_text.replace("</urlset>", entries + "\n</urlset>")
        main_sitemap.write_text(main_text, encoding="utf-8")
    print(f"sitemap.xml: added {len(to_add)} URLs, {len(existing)} were already there")

    # 2. Remove excluded URLs from sitemap-cities.xml
    city_sitemap = root / "sitemap-cities.xml"
    if city_sitemap.is_file():
        city_text = city_sitemap.read_text(encoding="utf-8")
        blocks = re.findall(r"  <url>.*?</url>", city_text, re.S)
        kept_blocks = []
        removed = 0
        for block in blocks:
            loc = LOC_RE.search(block).group(1)
            if loc in exclude:
                removed += 1
            else:
                kept_blocks.append(block)
        header = city_text.split("<url>", 1)[0]
        new_text = header + "\n".join(kept_blocks) + "\n</urlset>\n"
        city_sitemap.write_text(new_text, encoding="utf-8")
        print(f"sitemap-cities.xml: removed {removed} excluded URLs, {len(kept_blocks)} remain")
    else:
        print("sitemap-cities.xml not found, skipped")

    return 0


if __name__ == "__main__":
    sys.exit(main())
