# called `Option::unwrap()` on a `None` value

<!-- match: called `Option::unwrap()` on a `None` value -->

**What it means.** `unwrap()` means "I promise there is a value". There was none.

## Breaks

```rust
fn main() {
    let names: Vec<&str> = vec![];
    println!("{}", names.first().unwrap());
}
```

## Works

```rust
fn main() {
    let names: Vec<&str> = vec![];
    println!("{}", names.first().unwrap_or(&"nobody"));
}
```

## Good to know

- `if let Some(x) = value { ... }` handles both cases.
- Inside a function that returns `Option` or `Result`, use `?`.

[All errors](../README.md)
