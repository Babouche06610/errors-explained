# attempt to perform arithmetic (add) on nil and number

<!-- match: attempt to perform arithmetic (*) on * -->

**What it means.** One side of the calculation is not a number.

## Breaks

```lua
local stats = {}
stats.coins = stats.coins + 5
```

## Works

```lua
local stats = {}
stats.coins = (stats.coins or 0) + 5
print(stats.coins)
```

## Good to know

- `or 0` gives a starting value.
- With an IntValue on Roblox, use `coins.Value + 5`, not `coins + 5`.

[All errors](../README.md)
