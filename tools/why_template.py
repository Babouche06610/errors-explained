#!/usr/bin/env python3
"""why: explains an error message, right in your terminal.

    python why.py python app.py         run a program, explain the error if it fails
    python why.py "KeyError: 'name'"    explain a message you paste
    npm test 2>&1 | python why.py       explain what another command printed

One file, no dependencies, works offline. Nothing leaves your computer.
By BOX2 Studio, MIT license: https://github.com/Babouche06610/errors-explained
"""
import json
import os
import re
import shutil
import subprocess
import sys

URL = "https://github.com/Babouche06610/errors-explained/blob/main/"
PAGES = json.loads(r'''@@PAGES@@''')


def find(text):
    """The most specific explanation whose message appears in the text."""
    def matches(page):
        return re.search(".*?".join(re.escape(part) for part in page["match"].split("*")), text)
    return max((p for p in PAGES if matches(p)), key=lambda p: len(p["match"].replace("*", "")), default=None)


def show(page):
    color = sys.stderr.isatty() and "NO_COLOR" not in os.environ
    paint = lambda code, text: f"\033[{code}m{text}\033[0m" if color else text
    # `Code` in the pages is written for Markdown.
    plain = lambda text: re.sub(r"\*\*|`", "", text)
    lines = ["", paint("1;35", page["title"]), "", plain(page["means"]), "", paint("1", "Works:"), ""]
    lines += ["    " + paint("32", line) for line in page["works"].splitlines()]
    lines += [""] + ["- " + plain(tip) for tip in page["tips"]]
    lines += ["", paint("2", URL + page["path"]), ""]
    print("\n".join(lines), file=sys.stderr)


def run(command):
    """Runs a program as usual while keeping a copy of its errors."""
    program = shutil.which(command[0])
    if not program:
        sys.exit(f"why: I can't find a program called {command[0]}")
    process = subprocess.Popen([program, *command[1:]], stderr=subprocess.PIPE)
    kept = b""
    try:
        for line in process.stderr:
            sys.stderr.buffer.write(line)
            sys.stderr.flush()
            kept = (kept + line)[-200_000:]
        code = process.wait()
    except KeyboardInterrupt:
        process.wait()
        return 130
    if code != 0:
        page = find(kept.decode("utf-8", "replace"))
        if page:
            show(page)
        else:
            print("\nwhy: I don't know this one yet. Add it: " + URL.replace("blob/main/", "issues"), file=sys.stderr)
    return code


def main():
    if hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    words = sys.argv[1:]
    if words and words[0] in ("-h", "--help"):
        print(__doc__.strip())
        return 0
    # One word with spaces, or something that isn't a program: it's a message.
    if words and not (len(words) == 1 and " " in words[0]) and shutil.which(words[0]):
        return run(words)
    if words:
        text = " ".join(words)
    elif not sys.stdin.isatty():
        text = sys.stdin.buffer.read().decode("utf-8", "replace")
        print(text, end="" if text.endswith("\n") else "\n")
    else:
        print(__doc__.strip())
        return 0
    page = find(text)
    if page:
        show(page)
        return 0
    print("\nwhy: I don't know this one yet. Add it: " + URL.replace("blob/main/", "issues"), file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main())
