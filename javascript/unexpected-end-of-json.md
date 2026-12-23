# SyntaxError: Unexpected end of JSON input

<!-- match: Unexpected end of JSON input -->

**What it means.** The JSON stops too early. Most of the time it is an empty text.

## Breaks

```js
JSON.parse("");
```

## Works

```js
const text = "";
const data = text ? JSON.parse(text) : null;
console.log(data);
```

## Good to know

- `response.json()` fails like this when the server answers with an empty body, for example status 204.
- In Node.js, reading a file while another part of the program writes it gives half a file.

[All errors](../README.md)
