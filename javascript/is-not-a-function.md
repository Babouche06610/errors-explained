# TypeError: x is not a function

<!-- match: * is not a function -->

**What it means.** You put `()` after something that is not a function.

## Breaks

```js
const names = { first: "Ana", second: "Bob" };
names.map((n) => n.toUpperCase());
```

## Works

```js
const names = { first: "Ana", second: "Bob" };
console.log(Object.values(names).map((n) => n.toUpperCase()));
```

## Good to know

- `map`, `filter` and `forEach` exist on arrays, not on plain objects.
- Check the import: `import x from` and `import { x } from` are different things.
- A missing semicolon before a line starting with `(` or `[` also does this.

[All errors](../README.md)
