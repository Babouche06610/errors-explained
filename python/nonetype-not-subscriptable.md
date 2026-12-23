# TypeError: 'NoneType' object is not subscriptable

<!-- match: 'NoneType' object is not subscriptable -->

**What it means.** You wrote `something[...]`, but `something` is `None`. Usually a function returned nothing.

## Breaks

```python
numbers = [3, 1, 2]
ordered = numbers.sort()
print(ordered[0])
```

## Works

```python
numbers = [3, 1, 2]
ordered = sorted(numbers)
print(ordered[0])
```

## Good to know

- `list.sort()`, `append()` and `reverse()` change the list and return `None`.
- Did you forget `return` in your own function?

[All errors](../README.md)
