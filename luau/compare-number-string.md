# attempt to compare number < string

<!-- match: attempt to compare * -->

**What it means.** You compared two different kinds of values.

## Breaks

```lua
local typed = "15"
print(10 < typed)
```

## Works

```lua
local typed = "15"
local number = tonumber(typed)
print(number ~= nil and 10 < number)
```

## Good to know

- Text from a TextBox is always a string. `tonumber` returns `nil` if it is not a number.

[All errors](../README.md)
