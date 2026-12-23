# ReferenceError: x is not defined

<!-- match: ReferenceError: * is not defined -->

**What it means.** That name does not exist here: a typo, a missing import, or a variable declared inside another block.

## Breaks

```js
if (true) {
  const message = "hi";
}
console.log(message);
```

## Works

```js
let message;
if (true) {
  message = "hi";
}
console.log(message);
```

## Good to know

- `let` and `const` only live inside their `{ }`.
- `document` and `window` exist in browsers, not in Node.js.

[All errors](../README.md)
