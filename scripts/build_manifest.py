#!/usr/bin/env python3
"""Rebuild pages.json — the machine-readable index of every wiki page.

Consumed by Botfather2's wiki viewer (and anything else that downloads the
repo zip): it saves consumers from parsing markdown to discover pages,
categories and tags. Regenerated automatically by the manifest GitHub Action
on every push to main; run it locally after adding pages if you want the
manifest in the same commit.

Page format contract (DO NOT change — external consumers parse it):
    # Title
    <blank>
    > **Category:** Top / Sub
    > **Tags:** `a` · `b`        (optional, same blockquote)
    <blank>
    content...
"""
import json
import os
import re
import subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main():
    pages = []
    docs_root = os.path.join(ROOT, "docs")
    for dirpath, _dirs, files in os.walk(docs_root):
        for fn in sorted(files):
            if not fn.endswith(".md") or fn == "README.md":
                continue
            path = os.path.join(dirpath, fn)
            rel = os.path.relpath(path, ROOT).replace(os.sep, "/")
            with open(path, encoding="utf-8") as f:
                text = f.read()
            m = re.search(r"^# (.+)$", text, re.M)
            title = m.group(1).strip() if m else fn[:-3]
            m = re.search(r"^> \*\*Category:\*\*\s*(.+?)\s*$", text, re.M)
            category_path = [c.strip() for c in m.group(1).split(" / ")] if m else []
            m = re.search(r"^> \*\*Tags:\*\*\s*(.+?)\s*$", text, re.M)
            tags = re.findall(r"`([^`]+)`", m.group(1)) if m else []
            pages.append(
                {
                    "title": title,
                    "path": rel,
                    "category_path": category_path,
                    "tags": tags,
                }
            )
    pages.sort(key=lambda p: (p["category_path"], p["title"].lower()))

    try:
        sha = subprocess.run(
            ["git", "rev-parse", "HEAD"], capture_output=True, text=True, cwd=ROOT
        ).stdout.strip()
    except OSError:
        sha = ""

    manifest = {
        "schema": 1,
        "generated_from_commit": sha,
        "page_count": len(pages),
        "pages": pages,
    }
    out = os.path.join(ROOT, "pages.json")
    with open(out, "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=1, ensure_ascii=False)
        f.write("\n")
    print(f"pages.json: {len(pages)} pages")


if __name__ == "__main__":
    main()
