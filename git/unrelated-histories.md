# fatal: refusing to merge unrelated histories

<!-- match: refusing to merge unrelated histories -->

**What it means.** The two projects do not share a single commit. Typical when you create a README on GitHub **and** run `git init` at home.

## Breaks

```bash
git init --bare ../server.git
git clone ../server.git ../friend
git -C ../friend commit --allow-empty -m "README made on GitHub"
git -C ../friend push origin main
git init
git commit --allow-empty -m "Made at home"
git pull --no-rebase ../server.git main
```

## Works

```bash
git init --bare ../server.git
git clone ../server.git ../friend
git -C ../friend commit --allow-empty -m "README made on GitHub"
git -C ../friend push origin main
git init
git commit --allow-empty -m "Made at home"
git pull --no-rebase --no-edit --allow-unrelated-histories ../server.git main
```

## Good to know

- Use the flag once, for this first pull only.
- Next time, create the GitHub repository empty, or start with `git clone`.

[All errors](../README.md)
