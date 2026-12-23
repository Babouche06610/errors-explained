# error: failed to push some refs (fetch first)

<!-- match: failed to push some refs -->

**What it means.** The server has commits you do not have. Git refuses to erase them.

## Breaks

```bash
git init --bare ../server.git
git clone ../server.git ../friend
git -C ../friend commit --allow-empty -m "From a friend"
git -C ../friend push origin main
git init
git remote add origin ../server.git
git commit --allow-empty -m "Mine"
git push origin main
```

## Works

```bash
git init --bare ../server.git
git clone ../server.git ../friend
git -C ../friend commit --allow-empty -m "Start"
git -C ../friend push origin main
git clone ../server.git ../me
git -C ../friend commit --allow-empty -m "From a friend"
git -C ../friend push origin main
git -C ../me commit --allow-empty -m "Mine"
git -C ../me pull --rebase
git -C ../me push
```

## Good to know

- Get their work first with `git pull --rebase`, then push.
- Avoid `git push --force`: it deletes other people's commits. If you must, `--force-with-lease` is safer.

[All errors](../README.md)
