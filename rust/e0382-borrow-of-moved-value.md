# error[E0382]: borrow of moved value

<!-- match: E0382 -->

**What it means.** The value was given away to another variable or function, so the old name can no longer be used.

## Breaks

```rust
fn main() {
    let name = String::from("Ana");
    let other = name;
    println!("{name} {other}");
}
```

## Works

```rust
fn main() {
    let name = String::from("Ana");
    let other = &name;
    println!("{name} {other}");
}
```

## Good to know

- Lend it with `&` when you only need to look at it.
- Use `.clone()` when you really need two copies.
- In a loop, write `for x in &list` to keep the list.

[All errors](../README.md)
