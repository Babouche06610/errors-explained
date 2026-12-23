# error[E0597]: borrowed value does not live long enough

<!-- match: E0597 -->

**What it means.** A reference would outlive the thing it points to.

## Breaks

```rust
fn main() {
    let r;
    {
        let x = 5;
        r = &x;
    }
    println!("{r}");
}
```

## Works

```rust
fn main() {
    let x = 5;
    let r = &x;
    println!("{r}");
}
```

## Good to know

- Create the value in the outer block, or move the value itself instead of a reference.

[All errors](../README.md)
