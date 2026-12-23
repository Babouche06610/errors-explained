# attempt to index nil with 'x'

<!-- match: attempt to index nil with '*' -->

**What it means.** The thing **before** the dot does not exist. The most common Roblox error.

## Breaks

```lua
local player = { name = "Noob" }
print(player.stats.coins)
```

## Works

```lua
local player = { name = "Noob" }
local coins = if player.stats then player.stats.coins else 0
print(coins)
```

## Good to know

- On Roblox, use `:WaitForChild("Name")` in LocalScripts: objects may not have arrived yet.
- `:FindFirstChild()` returns `nil` when it finds nothing. Check before using it.
- `player.Character` is `nil` until the character has loaded.

[All errors](../README.md)
