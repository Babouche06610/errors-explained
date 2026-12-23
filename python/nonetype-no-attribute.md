# AttributeError: 'NoneType' object has no attribute 'x'

<!-- match: 'NoneType' object has no attribute '*' -->

**What it means.** You wrote `something.x`, but `something` is `None`. The real problem is on the line that created it.

## Breaks

```python
import re

match = re.search(r"\d+", "no digits here")
print(match.group())
```

## Works

```python
import re

match = re.search(r"\d+", "no digits here")
print(match.group() if match else "nothing found")
```

## Good to know

- Searches return `None` when they find nothing: `re.search`, `dict.get`, BeautifulSoup's `find`...
- Test with `if value is not None:` before using it.

[All errors](../README.md)
