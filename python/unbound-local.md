# UnboundLocalError: cannot access local variable 'x'

<!-- match: cannot access local variable '*' where it is not associated with a value -->

**What it means.** Assigning to a variable inside a function makes it local to the **whole** function, even on the lines above.

## Breaks

```python
count = 0

def add():
    count += 1

add()
```

## Works

```python
def add(count):
    return count + 1

count = add(0)
print(count)
```

## Good to know

- Pass the value in and return the new one. It is easier to test than `global count`.
- It also happens when the variable is only set inside an `if` that did not run.

[All errors](../README.md)
