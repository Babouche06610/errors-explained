# RecursionError: maximum recursion depth exceeded

<!-- match: maximum recursion depth exceeded -->

**What it means.** A function keeps calling itself and never stops.

## Breaks

```python
def countdown(n):
    return countdown(n - 1)

countdown(3)
```

## Works

```python
def countdown(n):
    if n == 0:
        return "done"
    return countdown(n - 1)

print(countdown(3))
```

## Good to know

- Every recursive function needs a case that returns without calling itself.
- In a class, a property that returns itself (`self.name` inside `name`) does this too.

[All errors](../README.md)
