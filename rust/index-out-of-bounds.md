# index out of bounds: the len is 3 but the index is 3

<!-- match: index out of bounds: the len is * but the index is * -->

**What it means.** You asked for a position after the end. With 3 items, the last index is 2.

## Breaks

```rust
fn main() {
    let list = vec![1, 2, 3];
    let i = list.len();
    println!("{}", list[i]);
}
```

## Works

```rust
fn main() {
    let list = vec![1, 2, 3];
    println!("{:?} {:?}", list.last(), list.get(3));
}
```

## Good to know

- `.get(i)` returns `None` instead of crashing.

[All errors](../README.md)
