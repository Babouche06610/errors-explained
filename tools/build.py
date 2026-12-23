#!/usr/bin/env python3
"""Writes the lists in the READMEs and the self-contained why.py from the pages.

    python3 tools/build.py          write them
    python3 tools/build.py --check  fail if they are out of date (used by CI)
"""
import json
import sys

import pages

START, END = "<!-- list -->", "<!-- /list -->"


HEADERS = {"en": "| Error | What it means |", "fr": "| Erreur | Ce que ça veut dire |"}


def translation(code):
    """`page.md | meaning` lines. Pages that are not translated stay in English."""
    if code == "en":
        return {}
    text = (pages.ROOT / f"translations/{code}.txt").read_text(encoding="utf-8")
    return dict(line.split(" | ", 1) for line in text.splitlines() if " | " in line)


def readme(everything, code="en"):
    path = pages.ROOT / ("README.md" if code == "en" else f"README.{code}.md")
    text = path.read_text(encoding="utf-8")
    known = translation(code)
    unknown = set(known) - {p["path"] for p in everything}
    if unknown:
        sys.exit(f"translations/{code}.txt mentions pages that don't exist: {', '.join(sorted(unknown))}")
    out = []
    for lang, name in pages.LANGUAGES.items():
        mine = [p for p in everything if p["lang"] == lang]
        out += [f"### {name}", "", HEADERS[code], "| :-- | :-- |"]
        for p in mine:
            # First sentence only, the page has the rest.
            means = known.get(p["path"]) or p["means"].split(". ")[0].rstrip(".:") + "."
            cell = lambda s: s.replace("|", "\\|")
            out.append(f"| [{cell(p['title'])}]({p['path']}) | {cell(means)} |")
        out.append("")
    before, rest = text.split(START)
    after = rest.split(END)[1]
    return path, before + START + "\n\n" + "\n".join(out) + "\n" + END + after


def why(everything):
    keep = ("title", "match", "means", "works", "tips", "path")
    data = json.dumps([{k: p[k] for k in keep} for p in everything], ensure_ascii=True, separators=(",", ":"))
    assert "'''" not in data
    template = (pages.ROOT / "tools/why_template.py").read_text(encoding="utf-8")
    return pages.ROOT / "why.py", template.replace("@@PAGES@@", data)


def main():
    everything = pages.load()
    old = []
    for path, text in (*(readme(everything, code) for code in HEADERS), why(everything)):
        if "--check" in sys.argv:
            if not path.exists() or path.read_text(encoding="utf-8") != text:
                old.append(path.name)
        else:
            path.write_text(text, encoding="utf-8", newline="\n")
    if old:
        sys.exit(f"Out of date: {', '.join(old)}. Run python3 tools/build.py")
    print(f"{len(everything)} errors")


if __name__ == "__main__":
    main()
