# IndentationError: expected an indented block

<!-- match: expected an indented block -->

**What it means.** A line ending with `:` opens a block, and Python found nothing indented under it.

## Breaks

```python
def greet():
print("hello")
```

## Works

```python
def greet():
    print("hello")

greet()
```

## Good to know

- Use 4 spaces. Mixing tabs and spaces causes the cousin error `TabError`.
- For an empty block you will fill in later, write `pass`.

[All errors](../README.md)
