# ReferenceError: Cannot access 'x' before initialization

<!-- match: Cannot access '*' before initialization -->

**What it means.** The variable exists, but the line that creates it has not run yet.

## Breaks

```js
console.log(total);
const total = 3;
```

## Works

```js
const total = 3;
console.log(total);
```

## Good to know

- Move the declaration up.
- Two files that import each other can cause this too. Move what they share into a third file.

[All errors](../README.md)
