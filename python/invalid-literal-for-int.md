# ValueError: invalid literal for int() with base 10

<!-- match: invalid literal for int() with base 10: * -->

**What it means.** `int()` got text that is not a whole number.

## Breaks

```python
print(int("3.5"))
```

## Works

```python
def to_int(text):
    try:
        return int(text)
    except ValueError:
        return None

print(to_int("42"), to_int("abc"), int(float("3.5")))
```

## Good to know

- The message shows the exact text it received. `''` means the user typed nothing.
- For decimals use `float()`.

[All errors](../README.md)
