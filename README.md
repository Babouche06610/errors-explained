<div align="center">

<img src="assets/banner.svg" alt="errors-explained, by BOX² Studio. An error message, then the line that fixes it." width="100%" />

**The error messages everyone gets, what they mean, and code that works.**

English · [Français](README.fr.md)

[Python](#python) · [JavaScript](#javascript) · [Luau (Roblox)](#luau-roblox) · [Rust](#rust) · [Git](#git) · [In your terminal](#in-your-terminal)

</div>

Every page has the same four parts: what the message means, code that breaks, code that works, and what else to check. One minute each, in plain words.

**Nothing here is written from memory.** Each broken example is run to make sure it really gives that message, and each fix is run to make sure it works. This happens again on every change.

## In your terminal

`why.py` is one file. It needs Python 3.8 or newer, nothing else, and it works offline.

```
curl -O https://raw.githubusercontent.com/Babouche06610/errors-explained/main/why.py
```

Put it in front of any command. Your program runs as usual, and if it crashes on a known error you get the explanation:

```
$ python why.py python app.py

Traceback (most recent call last):
  ...
AttributeError: 'NoneType' object has no attribute 'group'

You wrote something.x, but something is None. The real problem is on
the line that created it.

Works:

    match = re.search(r"\d+", "no digits here")
    print(match.group() if match else "nothing found")
```

Or paste a message: `python why.py "KeyError: 'name'"`.

## All errors

<!-- list -->

### Python

| Error | What it means |
| :-- | :-- |
| [TypeError: can only concatenate str (not "int") to str](python/concatenate-str-int.md) | `+` joins text with text or adds numbers with numbers. |
| [IndentationError: expected an indented block](python/indentation-expected-block.md) | A line ending with `:` opens a block, and Python found nothing indented under it. |
| [ValueError: invalid literal for int() with base 10](python/invalid-literal-for-int.md) | `int()` got text that is not a whole number. |
| [JSONDecodeError: Expecting value: line 1 column 1 (char 0)](python/json-expecting-value.md) | The text you are decoding is not JSON at all. |
| [KeyError: 'x'](python/key-error.md) | The dictionary has no such key. |
| [IndexError: list index out of range](python/list-index-out-of-range.md) | You asked for a position that does not exist. |
| [TypeError: missing 1 required positional argument: 'self'](python/missing-self.md) | You called a method on the class itself instead of on an object made from it. |
| [ModuleNotFoundError: No module named 'x'](python/module-not-found.md) | Python looked for that module and it is not installed in **the Python you are running**. |
| [NameError: name 'x' is not defined](python/name-not-defined.md) | You used a name Python has never seen: a typo, missing quotes, or a line that runs before the definition. |
| [AttributeError: 'NoneType' object has no attribute 'x'](python/nonetype-no-attribute.md) | You wrote `something.x`, but `something` is `None`. |
| [TypeError: 'NoneType' object is not subscriptable](python/nonetype-not-subscriptable.md) | You wrote `something[...]`, but `something` is `None`. |
| [RecursionError: maximum recursion depth exceeded](python/recursion-error.md) | A function keeps calling itself and never stops. |
| [ValueError: too many values to unpack](python/too-many-values-to-unpack.md) | There are more values on the right than names on the left. |
| [UnboundLocalError: cannot access local variable 'x'](python/unbound-local.md) | Assigning to a variable inside a function makes it local to the **whole** function, even on the lines above. |
| [UnicodeDecodeError: 'utf-8' codec can't decode byte](python/unicode-decode-error.md) | The file was saved with one encoding and read with another. |

### JavaScript

| Error | What it means |
| :-- | :-- |
| [TypeError: Assignment to constant variable.](javascript/assignment-to-constant.md) | A `const` cannot be given a new value. |
| [SyntaxError: await is only valid in async functions](javascript/await-only-in-async.md) | `await` was used inside a function that is not marked `async`. |
| [ReferenceError: Cannot access 'x' before initialization](javascript/before-initialization.md) | The variable exists, but the line that creates it has not run yet. |
| [TypeError: Cannot read properties of undefined (reading 'x')](javascript/cannot-read-properties-of-undefined.md) | You wrote `something.x`, but `something` is `undefined`. |
| [SyntaxError: Unexpected token '<' ... is not valid JSON](javascript/html-is-not-valid-json.md) | You expected JSON and received a web page. |
| [SyntaxError: Cannot use import statement outside a module](javascript/import-outside-module.md) | You used `import` in an old-style (CommonJS) file, which only knows `require`. |
| [TypeError: x is not a function](javascript/is-not-a-function.md) | You put `()` after something that is not a function. |
| [ReferenceError: x is not defined](javascript/is-not-defined.md) | That name does not exist here: a typo, a missing import, or a variable declared inside another block. |
| [RangeError: Maximum call stack size exceeded](javascript/maximum-call-stack.md) | A function calls itself, directly or through others, without ever stopping. |
| [TypeError: object is not iterable](javascript/object-is-not-iterable.md) | `for...of`, `...spread` and `[a, b] =` need a list. |
| [ReferenceError: require is not defined in ES module scope](javascript/require-is-not-defined.md) | The file is a modern module, where `require` does not exist. |
| [SyntaxError: Unexpected end of JSON input](javascript/unexpected-end-of-json.md) | The JSON stops too early. |

### Luau (Roblox)

| Error | What it means |
| :-- | :-- |
| [attempt to perform arithmetic (add) on nil and number](luau/arithmetic-on-nil.md) | One side of the calculation is not a number. |
| [attempt to call a nil value](luau/attempt-to-call-nil.md) | You put `()` after something that does not exist: a typo, or a function defined further down. |
| [attempt to index nil with 'x'](luau/attempt-to-index-nil.md) | The thing **before** the dot does not exist. |
| [attempt to compare number < string](luau/compare-number-string.md) | You compared two different kinds of values. |
| [attempt to concatenate nil with string](luau/concatenate-nil.md) | `..` was given something that is not text or a number. |
| [Expected 'end' (to close 'function' at line 1), got <eof>](luau/expected-end.md) | A block was opened and never closed. |
| [invalid argument #1 to 'insert' (table expected, got nil)](luau/invalid-argument-table-expected.md) | You gave a built-in function the wrong kind of value. |
| [attempt to modify a readonly table](luau/readonly-table.md) | The table was locked with `table.freeze`, or it belongs to Luau itself. |

### Rust

| Error | What it means |
| :-- | :-- |
| [error[E0106]: missing lifetime specifier](rust/e0106-missing-lifetime.md) | The function returns a reference and Rust cannot tell which argument it comes from. |
| [error[E0277]: doesn't implement `std::fmt::Display`](rust/e0277-not-display.md) | A type is missing an ability (a trait) that the code needs. |
| [error[E0308]: mismatched types](rust/e0308-mismatched-types.md) | A value has one type and the code promised another. |
| [error[E0382]: borrow of moved value](rust/e0382-borrow-of-moved-value.md) | The value was given away to another variable or function, so the old name can no longer be used. |
| [error[E0502]: cannot borrow as mutable because it is also borrowed as immutable](rust/e0502-mutable-and-immutable.md) | You are changing something while a reference to it is still in use. |
| [error[E0597]: borrowed value does not live long enough](rust/e0597-does-not-live-long-enough.md) | A reference would outlive the thing it points to. |
| [index out of bounds: the len is 3 but the index is 3](rust/index-out-of-bounds.md) | You asked for a position after the end. |
| [called `Option::unwrap()` on a `None` value](rust/unwrap-on-none.md) | `unwrap()` means "I promise there is a value". |

### Git

| Error | What it means |
| :-- | :-- |
| [error: failed to push some refs (fetch first)](git/failed-to-push-some-refs.md) | The server has commits you do not have. |
| [fatal: Unable to create '.git/index.lock': File exists](git/index-lock.md) | Another Git command is running, or one crashed and left its lock behind. |
| [error: Your local changes to the following files would be overwritten](git/local-changes-would-be-overwritten.md) | Git would have to replace a file you changed and did not commit, so it stops. |
| [CONFLICT (content): Merge conflict in x](git/merge-conflict.md) | Both sides changed the same lines. |
| [fatal: not a git repository (or any of the parent directories): .git](git/not-a-git-repository.md) | The folder you are in is not tracked by Git. |
| [error: pathspec 'x' did not match any file(s) known to git](git/pathspec-did-not-match.md) | Git knows no branch or file with that name. |
| [error: remote origin already exists](git/remote-origin-already-exists.md) | The project already has a server address. |
| [error: src refspec main does not match any](git/src-refspec-does-not-match.md) | You are pushing a branch that does not exist yet, usually because nothing was committed. |
| [fatal: refusing to merge unrelated histories](git/unrelated-histories.md) | The two projects do not share a single commit. |

<!-- /list -->

## Contribute

- **You hit an error that is missing?** [Tell us](https://github.com/Babouche06610/errors-explained/issues/new?template=new-error.yml), it takes a minute. Or write the page yourself: it is one short file, and [CONTRIBUTING.md](CONTRIBUTING.md) has the template.
- **You speak another language?** Translate the list: it is [one text file](translations/fr.txt).

If a page saved you some time, a star helps the next person find it.

---

**The BOX² Studio team:** Babouche (founder, lead developer) · killian.maro (co-lead developer) · slimecarlate (CMO) · SirMacFrog (designer) · lilayo (administrator)

Made by [BOX² Studio](https://github.com/Babouche06610) · [Discord](https://discord.gg/krqDb83zG6) · [Support us](https://buymeacoffee.com/box2studio) · MIT license
