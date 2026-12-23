# KeyError: 'x'

<!-- match: KeyError: * -->

**What it means.** The dictionary has no such key.

## Breaks

```python
prices = {"apple": 2}
print(prices["pear"])
```

## Works

```python
prices = {"apple": 2}
print(prices.get("pear", 0))
```

## Good to know

- Print `prices.keys()` to see what is really in there. Watch for capitals and spaces.
- `1` and `"1"` are two different keys. Keys loaded from JSON are always text.

[All errors](../README.md)
