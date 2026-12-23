# UnicodeDecodeError: 'utf-8' codec can't decode byte

<!-- match: codec can't decode byte * -->

**What it means.** The file was saved with one encoding and read with another.

## Breaks

```python
data = "café".encode("latin-1")
print(data.decode("utf-8"))
```

## Works

```python
data = "café".encode("latin-1")
print(data.decode("latin-1"))
```

## Good to know

- Always say which one you want: `open(path, encoding="utf-8")`.
- Old Windows files are often `cp1252`.
- For images, zips and other non-text files, open with `"rb"`.

[All errors](../README.md)
