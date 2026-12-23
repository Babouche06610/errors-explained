# attempt to modify a readonly table

<!-- match: attempt to modify a readonly table -->

**What it means.** The table was locked with `table.freeze`, or it belongs to Luau itself.

## Breaks

```lua
local config = table.freeze({ speed = 16 })
config.speed = 20
```

## Works

```lua
local config = table.freeze({ speed = 16 })
local fast = table.clone(config)
fast.speed = 20
print(config.speed, fast.speed)
```

## Good to know

- `table.clone` gives you an unlocked copy.

[All errors](../README.md)
