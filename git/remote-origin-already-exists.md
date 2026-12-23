# error: remote origin already exists

<!-- match: remote origin already exists -->

**What it means.** The project already has a server address.

## Breaks

```bash
git init
git remote add origin https://example.com/old.git
git remote add origin https://example.com/new.git
```

## Works

```bash
git init
git remote add origin https://example.com/old.git
git remote set-url origin https://example.com/new.git
git remote -v
```

## Good to know

- `git remote -v` shows the current address.

[All errors](../README.md)
