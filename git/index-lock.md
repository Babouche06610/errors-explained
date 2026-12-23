# fatal: Unable to create '.git/index.lock': File exists

<!-- match: index.lock': File exists -->

**What it means.** Another Git command is running, or one crashed and left its lock behind.

## Breaks

```bash
git init
touch .git/index.lock
echo hi > a.txt
git add a.txt
```

## Works

```bash
git init
touch .git/index.lock
echo hi > a.txt
rm .git/index.lock
git add a.txt
```

## Good to know

- First close editors and other Git windows, and wait a few seconds.
- Delete the lock only when you are sure nothing is running.

[All errors](../README.md)
