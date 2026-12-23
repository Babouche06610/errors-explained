# SyntaxError: await is only valid in async functions

<!-- match: await is only valid in async functions -->
<!-- file: main.cjs -->

**What it means.** `await` was used inside a function that is not marked `async`.

## Breaks

```js
function load() {
  const value = await Promise.resolve(42);
  return value;
}
load();
```

## Works

```js
async function load() {
  const value = await Promise.resolve(42);
  return value;
}
load().then(console.log);
```

## Good to know

- The function that calls it must use `await` or `.then()` too, otherwise it only gets a promise.
- `forEach` does not wait. Use `for (const x of list) { await ... }`.

[All errors](../README.md)
