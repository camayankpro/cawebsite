#!/usr/bin/env python3
"""
List the folder and file structure of the built site.

Usage:
    python3 list_structure.py F:\Github\cawebsite structure.txt

Prints a tree of the folder. If an output file is given, the same tree
is also saved there so it can be shared.
"""
import pathlib
import sys

SKIP = {".git", "node_modules", "__pycache__"}


def walk(path: pathlib.Path, prefix: str, lines: list) -> None:
    entries = sorted(
        [p for p in path.iterdir() if p.name not in SKIP],
        key=lambda p: (p.is_file(), p.name.lower()),
    )
    for i, entry in enumerate(entries):
        last = i == len(entries) - 1
        branch = "└── " if last else "├── "
        if entry.is_dir():
            count = sum(1 for _ in entry.rglob("*") if _.is_file())
            lines.append(f"{prefix}{branch}{entry.name}/  ({count} files)")
            walk(entry, prefix + ("    " if last else "│   "), lines)
        else:
            lines.append(f"{prefix}{branch}{entry.name}")


def main() -> int:
    if len(sys.argv) < 2:
        print(__doc__)
        return 2

    root = pathlib.Path(sys.argv[1]).resolve()
    if not root.is_dir():
        print(f"ERROR: folder not found: {root}")
        return 1

    lines = [f"{root.name}/"]
    walk(root, "", lines)
    text = "\n".join(lines) + "\n"
    print(text)

    if len(sys.argv) >= 3:
        pathlib.Path(sys.argv[2]).write_text(text, encoding="utf-8")
        print(f"Saved to {sys.argv[2]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
