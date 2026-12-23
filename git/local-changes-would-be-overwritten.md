# error: Your local changes to the following files would be overwritten

<!-- match: Your local changes to the following files would be overwritten by * -->

**What it means.** Git would have to replace a file you changed and did not commit, so it stops.

## Breaks

```bash
git init
echo one > a.txt
git add . && git commit -m one
git switch -c other
echo two > a.txt
git commit -am two
git switch main
echo mine > a.txt
git switch other
```

## Works

```bash
git init
echo one > a.txt
git add . && git commit -m one
git switch -c other
echo two > b.txt
git add . && git commit -m two
git switch main
echo mine > a.txt
git stash
git switch other
git stash pop
```

## Good to know

- `git stash` puts your changes aside and `git stash pop` brings them back.
- Or simply commit them.

[All errors](../README.md)
