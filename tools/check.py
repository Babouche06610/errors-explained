#!/usr/bin/env python3
"""Runs every example. "Breaks" must fail with the promised message, "Works" must work.

    python3 tools/check.py            check everything
    python3 tools/check.py python     check one language

A language whose tool is not installed is skipped, unless --all is given.
Set LUAU=/path/to/luau if it is not in your PATH.
"""
import os
import pathlib
import shutil
import subprocess
import sys
import tempfile

import pages

TOOLS = {"python": sys.executable, "javascript": "node", "luau": os.environ.get("LUAU", "luau"), "rust": "rustc", "git": "bash"}
FILES = {"python": "main.py", "javascript": "main.js", "luau": "main.luau", "rust": "main.rs", "git": "main.sh"}


def run(lang, code, name):
    """Returns (worked, everything it printed)."""
    with tempfile.TemporaryDirectory() as home:
        work = pathlib.Path(home, "project")
        work.mkdir()
        # Git examples live in their own little world, not in your settings.
        env = {**os.environ, "HOME": home, "PYTHONIOENCODING": "utf-8", "NO_COLOR": "1", "LC_ALL": "C.UTF-8",
               "GIT_CONFIG_NOSYSTEM": "1", "GIT_CONFIG_GLOBAL": str(pathlib.Path(home, "gitconfig")), "GIT_CEILING_DIRECTORIES": home}
        env.setdefault("RUSTUP_HOME", str(pathlib.Path.home() / ".rustup"))
        env.setdefault("CARGO_HOME", str(pathlib.Path.home() / ".cargo"))
        pathlib.Path(home, "gitconfig").write_text("[user]\nname=You\nemail=you@example.com\n[init]\ndefaultBranch=main\n")
        source = pathlib.Path(home if lang == "git" else work, name)
        source.write_text(code, encoding="utf-8")
        if lang == "git":
            command = [TOOLS[lang], "-e", str(source)]
        elif lang == "rust":
            command = [TOOLS[lang], "--edition", "2021", "-o", str(work / "main"), str(source)]
        else:
            command = [TOOLS[lang], str(source)]
        options = dict(cwd=work, env=env, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=60)
        done = subprocess.run(command, **options)
        output = done.stdout + done.stderr
        if lang == "rust" and done.returncode == 0:
            done = subprocess.run([str(work / "main")], **options)
            output += done.stdout + done.stderr
        return done.returncode == 0, output


def main():
    wanted = [a for a in sys.argv[1:] if not a.startswith("-")]
    bad = checked = 0
    everything = pages.load()
    for page in everything:
        lang = page["lang"]
        if wanted and lang not in wanted:
            continue
        if not shutil.which(TOOLS[lang]):
            if "--all" in sys.argv:
                sys.exit(f"{TOOLS[lang]} is not installed")
            continue
        name = page["file"] or FILES[lang]
        problems = []
        worked, output = run(lang, page["breaks"], name)
        if worked:
            problems.append("the broken example works")
        elif not pages.pattern(page["match"]).search(output):
            problems.append(f"expected: {page['match']}\ngot: {output.strip()}")
        elif pages.explain(output, everything) is not page:
            problems.append(f"`why` picks another page: {(pages.explain(output, everything) or {}).get('path')}")
        worked, output = run(lang, page["works"], name)
        if not worked:
            problems.append(f"the fixed example fails:\n{output.strip()}")
        checked += 1
        if problems:
            bad += 1
            print(f"\n{page['path']}\n  " + "\n".join(problems).replace("\n", "\n  "))
    print(f"{checked} pages checked, {bad} with problems")
    sys.exit(bad > 0)


if __name__ == "__main__":
    main()
