# TypeError: missing 1 required positional argument: 'self'

<!-- match: missing 1 required positional argument: 'self' -->

**What it means.** You called a method on the class itself instead of on an object made from it.

## Breaks

```python
class Dog:
    def bark(self):
        print("woof")

Dog.bark()
```

## Works

```python
class Dog:
    def bark(self):
        print("woof")

Dog().bark()
```

## Good to know

- The parentheses in `Dog()` create the object.

[All errors](../README.md)
