# NameError: name 'x' is not defined

<!-- match: NameError: name '*' is not defined -->

**What it means.** You used a name Python has never seen: a typo, missing quotes, or a line that runs before the definition.

## Breaks

```python
score = 10
print(scroe)
```

## Works

```python
score = 10
print(score)
```

## Good to know

- `print(hello)` looks for a variable. `print("hello")` prints text.
- Python reads top to bottom: define a function above the line that calls it.

[All errors](../README.md)
