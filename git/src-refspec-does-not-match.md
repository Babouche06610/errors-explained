# error: src refspec main does not match any

<!-- match: src refspec * does not match any -->

**What it means.** You are pushing a branch that does not exist yet, usually because nothing was committed.

## Breaks

```bash
git init
git remote add origin ../nowhere.git
git push origin main
```

## Works

```bash
git init --bare ../server.git
git init
git remote add origin ../server.git
echo hello > readme.txt
git add readme.txt
git commit -m "First commit"
git push -u origin main
```

## Good to know

- Check your branch name with `git branch`. Older projects use `master`.
- To rename it: `git branch -M main`.

[All errors](../README.md)
