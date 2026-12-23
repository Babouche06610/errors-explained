# CONFLICT (content): Merge conflict in x

<!-- match: CONFLICT (content): Merge conflict in * -->

**What it means.** Both sides changed the same lines. Git asks you to choose.

## Breaks

```bash
git init
echo one > a.txt
git add . && git commit -m one
git switch -c other
echo theirs > a.txt
git commit -am theirs
git switch main
echo mine > a.txt
git commit -am mine
git merge other
```

## Works

```bash
git init
echo one > a.txt
git add . && git commit -m one
git switch -c other
echo theirs > a.txt
git commit -am theirs
git switch main
echo mine > a.txt
git commit -am mine
git merge other || true
echo "mine and theirs" > a.txt
git add a.txt
git commit --no-edit
```

## Good to know

- Open the file, look for `<<<<<<<`, keep what you want and delete the three marker lines.
- Then `git add` the file and `git commit`.
- Changed your mind? `git merge --abort` puts everything back.

[All errors](../README.md)
