"""Reads the pages. The pages are the only source: everything else is built from them."""
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
LANGUAGES = {"python": "Python", "javascript": "JavaScript", "luau": "Luau (Roblox)", "rust": "Rust", "git": "Git"}

PAGE = re.compile(
    r"# (?P<title>[^\n]+)\n\n<!-- match: (?P<match>[^\n]+) -->\n(?:<!-- file: (?P<file>[^\n]+) -->\n)?\n"
    r"\*\*What it means\.\*\* (?P<means>[^\n]+)\n\n"
    r"## Breaks\n\n```\w+\n(?P<breaks>.*?)\n```\n\n## Works\n\n```\w+\n(?P<works>.*?)\n```\n\n"
    r"## Good to know\n\n(?P<tips>(?:- [^\n]+\n)+)\n\[All errors\]\(\.\./README\.md\)\n",
    re.S,
)


def load():
    out = []
    for lang in LANGUAGES:
        for path in sorted((ROOT / lang).glob("*.md")):
            found = PAGE.fullmatch(path.read_text(encoding="utf-8"))
            if not found:
                raise SystemExit(f"{path.relative_to(ROOT)} does not follow the template, see CONTRIBUTING.md")
            page = found.groupdict()
            page["tips"] = [t[2:] for t in page["tips"].splitlines()]
            page.update(lang=lang, path=path.relative_to(ROOT).as_posix())
            out.append(page)
    return out


def pattern(match):
    """`*` stands for anything on the same line."""
    return re.compile(".*?".join(re.escape(part) for part in match.split("*")))


def explain(output, pages):
    """The most specific page whose message appears in the output."""
    hits = [p for p in pages if pattern(p["match"]).search(output)]
    return max(hits, key=lambda p: len(p["match"].replace("*", "")), default=None)
