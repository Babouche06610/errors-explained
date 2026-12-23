# error[E0308]: mismatched types

<!-- match: E0308 -->

**What it means.** A value has one type and the code promised another.

## Breaks

```rust
fn double(n: i32) -> i32 {
    n * 2;
}

fn main() {
    println!("{}", double(4));
}
```

## Works

```rust
fn double(n: i32) -> i32 {
    n * 2
}

fn main() {
    println!("{}", double(4));
}
```

## Good to know

- A semicolon on the last line throws the result away. That is the case here.
- For text, turn `&str` into `String` with `.to_string()`.
- For numbers, convert with `as` or `.into()`.

[All errors](../README.md)
