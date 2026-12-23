# Expected 'end' (to close 'function' at line 1), got <eof>

<!-- match: Expected 'end' (to close '* -->

**What it means.** A block was opened and never closed. The message tells you which one and where it starts.

## Breaks

```lua
local function heal(n)
	if n > 0 then
		return n + 1
end
print(heal(1))
```

## Works

```lua
local function heal(n)
	if n > 0 then
		return n + 1
	end
	return n
end
print(heal(1))
```

## Good to know

- Every `function`, `if`, `for`, `while` and `do` needs its own `end`.
- `:Connect(function()` must be closed with `end)`, parenthesis included.

[All errors](../README.md)
