# JSONDecodeError: Expecting value: line 1 column 1 (char 0)

<!-- match: Expecting value: line 1 column 1 (char 0) -->

**What it means.** The text you are decoding is not JSON at all. It is often empty, or an HTML error page.

## Breaks

```python
import json

print(json.loads(""))
```

## Works

```python
import json

text = '{"ok": true}'
print(json.loads(text) if text.strip() else "empty answer")
```

## Good to know

- Print the raw text first. With `requests`, look at `response.status_code` and `response.text`.
- JSON needs double quotes: `{'a': 1}` is Python, not JSON.

[All errors](../README.md)
