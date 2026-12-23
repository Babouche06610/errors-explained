<div align="center">

<img src="assets/banner.svg" alt="errors-explained, par BOX² Studio" width="100%" />

**Les messages d'erreur que tout le monde rencontre, ce qu'ils veulent dire, et du code qui marche.**

[English](README.md) · Français

[Python](#python) · [JavaScript](#javascript) · [Luau (Roblox)](#luau-roblox) · [Rust](#rust) · [Git](#git) · [Dans ton terminal](#dans-ton-terminal)

</div>

Chaque page a les quatre mêmes parties : le sens du message, le code qui plante, le code qui marche, et ce qu'il faut vérifier d'autre. Les pages détaillées sont en anglais simple.

**Rien n'est écrit de mémoire.** Chaque exemple cassé est exécuté pour vérifier qu'il donne bien ce message, et chaque correction est exécutée pour vérifier qu'elle marche. Ces tests sont refaits à chaque modification.

## Dans ton terminal

`why.py` est un seul fichier. Il lui faut Python 3.8 ou plus récent, rien d'autre, et il marche hors ligne.

```
curl -O https://raw.githubusercontent.com/Babouche06610/errors-explained/main/why.py
```

Mets-le devant n'importe quelle commande : ton programme se lance comme d'habitude, et s'il plante sur une erreur connue tu as l'explication.

```
python why.py python app.py
```

Ou colle un message : `python why.py "KeyError: 'name'"`.

## Toutes les erreurs

<!-- list -->

### Python

| Erreur | Ce que ça veut dire |
| :-- | :-- |
| [TypeError: can only concatenate str (not "int") to str](python/concatenate-str-int.md) | `+` assemble du texte ou additionne des nombres, jamais les deux. |
| [IndentationError: expected an indented block](python/indentation-expected-block.md) | Une ligne finie par `:` ouvre un bloc, et rien n'est décalé en dessous. |
| [ValueError: invalid literal for int() with base 10](python/invalid-literal-for-int.md) | `int()` a reçu un texte qui n'est pas un nombre entier. |
| [JSONDecodeError: Expecting value: line 1 column 1 (char 0)](python/json-expecting-value.md) | Le texte à décoder n'est pas du JSON : souvent vide, ou une page d'erreur HTML. |
| [KeyError: 'x'](python/key-error.md) | Cette clé n'existe pas dans le dictionnaire. |
| [IndexError: list index out of range](python/list-index-out-of-range.md) | Tu demandes une position qui n'existe pas dans la liste. |
| [TypeError: missing 1 required positional argument: 'self'](python/missing-self.md) | Méthode appelée sur la classe au lieu d'un objet créé avec elle. |
| [ModuleNotFoundError: No module named 'x'](python/module-not-found.md) | Ce module n'est pas installé dans **le Python que tu utilises**. |
| [NameError: name 'x' is not defined](python/name-not-defined.md) | Nom inconnu : faute de frappe, guillemets oubliés, ou définition placée trop bas. |
| [AttributeError: 'NoneType' object has no attribute 'x'](python/nonetype-no-attribute.md) | Tu as écrit `truc.x`, mais `truc` vaut `None`. |
| [TypeError: 'NoneType' object is not subscriptable](python/nonetype-not-subscriptable.md) | Tu as écrit `truc[...]`, mais `truc` vaut `None`. |
| [RecursionError: maximum recursion depth exceeded](python/recursion-error.md) | Une fonction s'appelle elle-même sans jamais s'arrêter. |
| [ValueError: too many values to unpack](python/too-many-values-to-unpack.md) | Il y a plus de valeurs à droite que de noms à gauche. |
| [UnboundLocalError: cannot access local variable 'x'](python/unbound-local.md) | Donner une valeur à une variable dans une fonction la rend locale à **toute** la fonction. |
| [UnicodeDecodeError: 'utf-8' codec can't decode byte](python/unicode-decode-error.md) | Le fichier a été enregistré dans un encodage et lu dans un autre. |

### JavaScript

| Erreur | Ce que ça veut dire |
| :-- | :-- |
| [TypeError: Assignment to constant variable.](javascript/assignment-to-constant.md) | On ne peut pas donner une nouvelle valeur à un `const`. |
| [SyntaxError: await is only valid in async functions](javascript/await-only-in-async.md) | `await` utilisé dans une fonction qui n'est pas marquée `async`. |
| [ReferenceError: Cannot access 'x' before initialization](javascript/before-initialization.md) | La variable existe, mais la ligne qui la crée n'a pas encore été exécutée. |
| [TypeError: Cannot read properties of undefined (reading 'x')](javascript/cannot-read-properties-of-undefined.md) | Tu as écrit `truc.x`, mais `truc` vaut `undefined`. |
| [SyntaxError: Unexpected token '<' ... is not valid JSON](javascript/html-is-not-valid-json.md) | Tu attendais du JSON et tu as reçu une page web. |
| [SyntaxError: Cannot use import statement outside a module](javascript/import-outside-module.md) | `import` utilisé dans un fichier à l'ancienne (CommonJS), qui ne connaît que `require`. |
| [TypeError: x is not a function](javascript/is-not-a-function.md) | Tu as mis `()` après quelque chose qui n'est pas une fonction. |
| [ReferenceError: x is not defined](javascript/is-not-defined.md) | Ce nom n'existe pas ici : faute de frappe, import oublié, ou variable d'un autre bloc. |
| [RangeError: Maximum call stack size exceeded](javascript/maximum-call-stack.md) | Une fonction s'appelle elle-même sans jamais s'arrêter. |
| [TypeError: object is not iterable](javascript/object-is-not-iterable.md) | `for...of`, `...spread` et `[a, b] =` ont besoin d'une liste. |
| [ReferenceError: require is not defined in ES module scope](javascript/require-is-not-defined.md) | Le fichier est un module moderne, où `require` n'existe pas. |
| [SyntaxError: Unexpected end of JSON input](javascript/unexpected-end-of-json.md) | Le JSON s'arrête trop tôt, le plus souvent parce que le texte est vide. |

### Luau (Roblox)

| Erreur | Ce que ça veut dire |
| :-- | :-- |
| [attempt to perform arithmetic (add) on nil and number](luau/arithmetic-on-nil.md) | Un des deux côtés du calcul n'est pas un nombre. |
| [attempt to call a nil value](luau/attempt-to-call-nil.md) | Tu as mis `()` après quelque chose qui n'existe pas. |
| [attempt to index nil with 'x'](luau/attempt-to-index-nil.md) | La chose **avant** le point n'existe pas. L'erreur la plus courante sur Roblox. |
| [attempt to compare number < string](luau/compare-number-string.md) | Tu compares deux valeurs de types différents. |
| [attempt to concatenate nil with string](luau/concatenate-nil.md) | `..` a reçu autre chose que du texte ou un nombre. |
| [Expected 'end' (to close 'function' at line 1), got <eof>](luau/expected-end.md) | Un bloc a été ouvert et jamais refermé. |
| [invalid argument #1 to 'insert' (table expected, got nil)](luau/invalid-argument-table-expected.md) | Mauvais type de valeur donné à une fonction de Luau. |
| [attempt to modify a readonly table](luau/readonly-table.md) | La table est verrouillée par `table.freeze`, ou appartient à Luau. |

### Rust

| Erreur | Ce que ça veut dire |
| :-- | :-- |
| [error[E0106]: missing lifetime specifier](rust/e0106-missing-lifetime.md) | Rust ne sait pas de quel argument vient la référence renvoyée. |
| [error[E0277]: doesn't implement `std::fmt::Display`](rust/e0277-not-display.md) | Il manque au type une capacité (un trait) dont le code a besoin. |
| [error[E0308]: mismatched types](rust/e0308-mismatched-types.md) | La valeur a un type et le code en avait promis un autre. |
| [error[E0382]: borrow of moved value](rust/e0382-borrow-of-moved-value.md) | La valeur a été donnée ailleurs : l'ancien nom n'est plus utilisable. |
| [error[E0502]: cannot borrow as mutable because it is also borrowed as immutable](rust/e0502-mutable-and-immutable.md) | Tu modifies une chose alors qu'une référence vers elle sert encore. |
| [error[E0597]: borrowed value does not live long enough](rust/e0597-does-not-live-long-enough.md) | Une référence vivrait plus longtemps que ce qu'elle désigne. |
| [index out of bounds: the len is 3 but the index is 3](rust/index-out-of-bounds.md) | Tu demandes une position après la fin. |
| [called `Option::unwrap()` on a `None` value](rust/unwrap-on-none.md) | `unwrap()` promet qu'il y a une valeur, et il n'y en avait pas. |

### Git

| Erreur | Ce que ça veut dire |
| :-- | :-- |
| [error: failed to push some refs (fetch first)](git/failed-to-push-some-refs.md) | Le serveur a des commits que tu n'as pas. |
| [fatal: Unable to create '.git/index.lock': File exists](git/index-lock.md) | Une autre commande Git tourne, ou a planté en laissant son verrou. |
| [error: Your local changes to the following files would be overwritten](git/local-changes-would-be-overwritten.md) | Git devrait écraser un fichier modifié et pas encore commité. |
| [CONFLICT (content): Merge conflict in x](git/merge-conflict.md) | Les deux côtés ont changé les mêmes lignes : à toi de choisir. |
| [fatal: not a git repository (or any of the parent directories): .git](git/not-a-git-repository.md) | Le dossier où tu es n'est pas suivi par Git. |
| [error: pathspec 'x' did not match any file(s) known to git](git/pathspec-did-not-match.md) | Git ne connaît ni branche ni fichier de ce nom. |
| [error: remote origin already exists](git/remote-origin-already-exists.md) | Le projet a déjà une adresse de serveur. |
| [error: src refspec main does not match any](git/src-refspec-does-not-match.md) | Tu envoies une branche qui n'existe pas encore : rien n'a été commité. |
| [fatal: refusing to merge unrelated histories](git/unrelated-histories.md) | Les deux projets n'ont aucun commit en commun. |

<!-- /list -->

## Contribuer

Il manque une erreur ? [Dis-le-nous](https://github.com/Babouche06610/errors-explained/issues/new?template=new-error.yml), ou écris la page : le modèle est dans [CONTRIBUTING.md](CONTRIBUTING.md) (en anglais).

---

**L'équipe BOX² Studio :** Babouche (fondateur, lead dev) · killian.maro (co-lead dev) · slimecarlate (CMO) · SirMacFrog (designer) · lilayo (administrateur)

Fait par [BOX² Studio](https://github.com/Babouche06610) · [Discord](https://discord.gg/krqDb83zG6) · [Nous soutenir](https://buymeacoffee.com/box2studio) · Licence MIT
