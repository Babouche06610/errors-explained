# ModuleNotFoundError: No module named 'x'

<!-- match: ModuleNotFoundError: No module named '*' -->

**What it means.** Python looked for that module and it is not installed in **the Python you are running**.

## Breaks

```python
import reqests
```

## Works

```python
import importlib.util

name = "json"
if importlib.util.find_spec(name) is None:
    print(f"Run: python -m pip install {name}")
else:
    print(name, "is available")
```

## Good to know

- First check the spelling: here it was `requests`.
- Install with `python -m pip install NAME`, not just `pip install NAME`. That way pip and your script use the same Python.
- The name to install can differ from the name to import: `pip install pillow`, then `import PIL`.
- In a virtual environment, activate it first.

[All errors](../README.md)
