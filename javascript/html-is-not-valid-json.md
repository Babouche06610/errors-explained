# SyntaxError: Unexpected token '<' ... is not valid JSON

<!-- match: Unexpected token '<', *is not valid JSON -->

**What it means.** You expected JSON and received a web page. `<` is the start of `<!DOCTYPE html>`.

## Breaks

```js
JSON.parse("<!DOCTYPE html><p>404</p>");
```

## Works

```js
const reply = { ok: false, status: 404, body: "<!DOCTYPE html><p>404</p>" };

if (!reply.ok) {
  console.log(`Server answered ${reply.status}`);
} else {
  console.log(JSON.parse(reply.body));
}
```

## Good to know

- With `fetch`, check `response.ok` before `response.json()`.
- The address is usually wrong, or you are being sent to a login page. Open it in the browser to see.

[All errors](../README.md)
