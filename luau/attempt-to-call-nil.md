# attempt to call a nil value

<!-- match: attempt to call a nil value -->

**What it means.** You put `()` after something that does not exist: a typo, or a function defined further down.

## Breaks

```lua
greet()

local function greet()
	print("hi")
end
```

## Works

```lua
local function greet()
	print("hi")
end

greet()
```

## Good to know

- `local function` must be written above the line that calls it.
- For a method, check `:` and capitals: `part:Destroy()`, not `part:destroyed()`.

[All errors](../README.md)
