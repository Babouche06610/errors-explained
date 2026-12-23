# Add an error

1. Copy the page closest to yours, for example [`python/key-error.md`](python/key-error.md), and keep its structure exactly.
2. Fill it in:
   - **Title**: the message as people see it, with `x` for the parts that change.
   - **`match`**: the part that never changes, with `*` for the rest. This is what `why.py` searches for.
   - **Breaks**: the shortest complete program that causes the error.
   - **Works**: the same program, fixed. It must run without any setup.
   - **Good to know**: other causes and habits that avoid the error. Three at most.
3. Run `python3 tools/check.py LANGUAGE`. It runs both programs.
4. Run `python3 tools/build.py`. It updates the list and `why.py`.

Write for someone who has been programming for a month: short sentences, no blame, no jargon.

If your example needs a special file name, add `<!-- file: main.mjs -->` under the `match` line.

To add a language, add it to `LANGUAGES` in `tools/pages.py` and to `TOOLS` and `FILES` in `tools/check.py`, with at least five pages.

# Translate the list

1. Copy `translations/fr.txt` to `translations/xx.txt` and translate what follows the `|`.
2. Copy `README.fr.md` to `README.xx.md` and translate it. Leave the list empty, it is filled in for you.
3. Add your language to `HEADERS` in `tools/build.py` and to the language line of the other READMEs.
4. Run `python3 tools/build.py`. Pages you have not translated yet stay in English.
