# error[E0106]: missing lifetime specifier

<!-- match: E0106 -->

**What it means.** The function returns a reference and Rust cannot tell which argument it comes from.

## Breaks

```rust
fn longest(a: &str, b: &str) -> &str {
    if a.len() > b.len() { a } else { b }
}

fn main() {
    println!("{}", longest("hi", "hello"));
}
```

## Works

```rust
fn longest<'a>(a: &'a str, b: &'a str) -> &'a str {
    if a.len() > b.len() { a } else { b }
}

fn main() {
    println!("{}", longest("hi", "hello"));
}
```

## Good to know

- `'a` reads as: the result is valid as long as both arguments are.
- If this feels heavy, return a `String` instead.

[All errors](../README.md)
