# error: pathspec 'x' did not match any file(s) known to git

<!-- match: pathspec '*' did not match any file -->

**What it means.** Git knows no branch or file with that name.

## Breaks

```bash
git init
git commit --allow-empty -m start
git checkout new-feature
```

## Works

```bash
git init
git commit --allow-empty -m start
git switch -c new-feature
```

## Good to know

- To create a branch, add `-c` to `switch` (or `-b` to `checkout`).
- If it exists on the server, run `git fetch` first.
- `git commit -m my message` without quotes gives this too: write `-m "my message"`.

[All errors](../README.md)
