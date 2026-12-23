# ReferenceError: require is not defined in ES module scope

<!-- match: require is not defined in ES module scope -->
<!-- file: main.mjs -->

**What it means.** The file is a modern module, where `require` does not exist.

## Breaks

```js
const path = require("node:path");
```

## Works

```js
import path from "node:path";

console.log(path.basename("/a/b.txt"));
```

## Good to know

- A file is a module when it ends in `.mjs`, or when `package.json` says `"type": "module"`.
- To keep `require`, rename the file to `.cjs`.

[All errors](../README.md)
