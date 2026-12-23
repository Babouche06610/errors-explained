# TypeError: can only concatenate str (not "int") to str

<!-- match: can only concatenate str (not "*") to str -->

**What it means.** `+` joins text with text or adds numbers with numbers. It never mixes them.

## Breaks

```python
age = 20
print("Age: " + age)
```

## Works

```python
age = 20
print(f"Age: {age}")
```

## Good to know

- An f-string converts everything for you.
- To calculate instead, convert the text: `int("5") + 1`.

[All errors](../README.md)
