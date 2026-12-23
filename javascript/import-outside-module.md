# SyntaxError: Cannot use import statement outside a module

<!-- match: Cannot use import statement outside a module -->
<!-- file: main.cjs -->

**What it means.** You used `import` in an old-style (CommonJS) file, which only knows `require`.

## Breaks

```js
import path from "node:path";
```

## Works

```js
const path = require("node:path");

console.log(path.basename("/a/b.txt"));
```

## Good to know

- To keep `import`, add `"type": "module"` to `package.json` or rename the file to `.mjs`.
- In a web page, write `<script type="module" src="app.js"></script>`.

[All errors](../README.md)
