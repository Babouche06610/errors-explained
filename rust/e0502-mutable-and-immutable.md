# error[E0502]: cannot borrow as mutable because it is also borrowed as immutable

<!-- match: E0502 -->

**What it means.** You are changing something while a reference to it is still in use.

## Breaks

```rust
fn main() {
    let mut list = vec![1, 2, 3];
    let first = &list[0];
    list.push(4);
    println!("{first}");
}
```

## Works

```rust
fn main() {
    let mut list = vec![1, 2, 3];
    let first = list[0];
    list.push(4);
    println!("{first} {}", list.len());
}
```

## Good to know

- Copy the small value out, or finish using the reference before you change the list.
- The danger is real: `push` can move the whole list elsewhere in memory.

[All errors](../README.md)
