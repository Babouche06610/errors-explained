# TypeError: object is not iterable

<!-- match: is not iterable -->

**What it means.** `for...of`, `...spread` and `[a, b] =` need a list. You gave them a plain object or nothing.

## Breaks

```js
const prices = { apple: 2, pear: 3 };
for (const [name, price] of prices) {
  console.log(name, price);
}
```

## Works

```js
const prices = { apple: 2, pear: 3 };
for (const [name, price] of Object.entries(prices)) {
  console.log(name, price);
}
```

## Good to know

- `undefined is not iterable` often means a function forgot to return its array.

[All errors](../README.md)
