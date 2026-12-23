# ValueError: too many values to unpack

<!-- match: too many values to unpack (expected * -->

**What it means.** There are more values on the right than names on the left.

## Breaks

```python
name, age = ["Ana", 20, "Paris"]
```

## Works

```python
name, age, *rest = ["Ana", 20, "Paris"]
print(name, age, rest)
```

## Good to know

- To loop over a dictionary with two names, use `for key, value in data.items():`.
- The opposite message, `not enough values to unpack`, means there are too few.

[All errors](../README.md)
