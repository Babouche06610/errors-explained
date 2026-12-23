# TypeError: Assignment to constant variable.

<!-- match: Assignment to constant variable -->

**What it means.** A `const` cannot be given a new value.

## Breaks

```js
const score = 1;
score = 2;
```

## Works

```js
let score = 1;
score = 2;
console.log(score);
```

## Good to know

- You **can** change what is inside a `const` object or array: `list.push(4)` is fine.
- In a loop, write `for (let i = 0; ...)`.

[All errors](../README.md)
