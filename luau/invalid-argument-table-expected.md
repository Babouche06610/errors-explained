# invalid argument #1 to 'insert' (table expected, got nil)

<!-- match: invalid argument #* to '*' (* expected, got *) -->

**What it means.** You gave a built-in function the wrong kind of value. The number tells you which one.

## Breaks

```lua
local inventory
table.insert(inventory, "sword")
```

## Works

```lua
local inventory = {}
table.insert(inventory, "sword")
print(#inventory)
```

## Good to know

- Create the table before filling it.
- `missing argument #2` means you did not give enough values.

[All errors](../README.md)
