# TypeError: Cannot read properties of undefined (reading 'x')

<!-- match: Cannot read properties of undefined (reading '*') -->

**What it means.** You wrote `something.x`, but `something` is `undefined`. The part **before** the dot is the problem.

## Breaks

```js
const user = { name: "Ana" };
console.log(user.address.city);
```

## Works

```js
const user = { name: "Ana" };
console.log(user.address?.city ?? "unknown");
```

## Good to know

- `?.` stops and gives `undefined` instead of crashing. `??` adds a default.
- In React, data is often `undefined` on the first render, before the request has finished.
- With `null` the message says `of null`: typical of `document.querySelector` finding nothing.

[All errors](../README.md)
