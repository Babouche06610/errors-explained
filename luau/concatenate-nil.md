# attempt to concatenate nil with string

<!-- match: attempt to concatenate * -->

**What it means.** `..` was given something that is not text or a number.

## Breaks

```lua
local name
print("Hello " .. name)
```

## Works

```lua
local name
print(`Hello {name or "stranger"}`)
```

## Good to know

- Backticks accept any value, even `nil`, and show it as text.
- To see what a variable holds: `print(typeof(name), name)`.

[All errors](../README.md)
