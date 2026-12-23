# IndexError: list index out of range

<!-- match: list index out of range -->

**What it means.** You asked for a position that does not exist. A list of 3 items has positions 0, 1 and 2.

## Breaks

```python
names = ["Ana", "Bob", "Cid"]
print(names[3])
```

## Works

```python
names = ["Ana", "Bob", "Cid"]
print(names[-1])
for name in names:
    print(name)
```

## Good to know

- `names[-1]` is always the last item.
- Loop over the items, not over positions. With `range(len(names) + 1)` you go one too far.
- The list may simply be empty: check with `if names:`.

[All errors](../README.md)
