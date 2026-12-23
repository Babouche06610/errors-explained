# RangeError: Maximum call stack size exceeded

<!-- match: Maximum call stack size exceeded -->

**What it means.** A function calls itself, directly or through others, without ever stopping.

## Breaks

```js
const sum = (n) => n + sum(n - 1);
sum(3);
```

## Works

```js
const sum = (n) => (n === 0 ? 0 : n + sum(n - 1));
console.log(sum(3));
```

## Good to know

- In React, `onClick={save()}` calls it on every render. Write `onClick={save}`.

[All errors](../README.md)
