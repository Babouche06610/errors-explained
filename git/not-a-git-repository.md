# fatal: not a git repository (or any of the parent directories): .git

<!-- match: not a git repository -->

**What it means.** The folder you are in is not tracked by Git.

## Breaks

```bash
git status
```

## Works

```bash
git init
git status
```

## Good to know

- Often you are just in the wrong folder: `cd` into your project first.
- To get a project from GitHub, use `git clone URL`. It does the `init` for you.

[All errors](../README.md)
