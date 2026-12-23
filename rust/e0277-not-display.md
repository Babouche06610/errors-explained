# error[E0277]: doesn't implement `std::fmt::Display`

<!-- match: E0277 -->

**What it means.** A type is missing an ability (a trait) that the code needs. Here: being printed with `{}`.

## Breaks

```rust
struct Point { x: i32, y: i32 }

fn main() {
    println!("{}", Point { x: 1, y: 2 });
}
```

## Works

```rust
#[derive(Debug)]
struct Point { x: i32, y: i32 }

fn main() {
    let p = Point { x: 1, y: 2 };
    println!("{p:?} {}", p.x + p.y);
}
```

## Good to know

- `#[derive(Debug)]` with `{:?}` is enough for debugging.
- E0277 covers every missing trait. The line `the trait ... is not implemented` names the one you need.

[All errors](../README.md)
