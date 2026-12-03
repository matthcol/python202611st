# Fiche : builtins / opérateurs / blocs ↔ méthodes spéciales (`__xyz__`)

## Construction / destruction
| Syntaxe | Méthode(s) |
|---|---|
| `Classe(...)` | `__new__`, puis `__init__` |
| `del obj` | `__del__` |

## Représentation / conversion
| Syntaxe | Méthode |
|---|---|
| `str(obj)`, `print(obj)`, f-string | `__str__` |
| `repr(obj)`, console/debug | `__repr__` |
| `format(obj, spec)` | `__format__` |
| `bool(obj)`, `if obj:` | `__bool__` (repli sur `__len__`) |
| `int(obj)` | `__int__` |
| `float(obj)` | `__float__` |
| `hash(obj)` | `__hash__` |
| `round(obj)` | `__round__` |

## Comparaisons
| Syntaxe | Méthode |
|---|---|
| `a == b` | `__eq__` |
| `a != b` | `__ne__` |
| `a < b` | `__lt__` |
| `a <= b` | `__le__` |
| `a > b` | `__gt__` |
| `a >= b` | `__ge__` |

## Opérateurs arithmétiques
| Syntaxe | Méthode | Miroir | En place |
|---|---|---|---|
| `a + b` | `__add__` | `__radd__` | `__iadd__` |
| `a - b` | `__sub__` | `__rsub__` | `__isub__` |
| `a * b` | `__mul__` | `__rmul__` | `__imul__` |
| `a / b` | `__truediv__` | `__rtruediv__` | `__itruediv__` |
| `a // b` | `__floordiv__` | `__rfloordiv__` | `__ifloordiv__` |
| `a % b` | `__mod__` | `__rmod__` | `__imod__` |
| `a ** b` | `__pow__` | `__rpow__` | `__ipow__` |
| `-a` | `__neg__` | — | — |
| `+a` | `__pos__` | — | — |
| `abs(a)` | `__abs__` | — | — |

## Conteneurs / itération
| Syntaxe | Méthode |
|---|---|
| `len(obj)` | `__len__` |
| `obj[i]` | `__getitem__` |
| `obj[i] = v` | `__setitem__` |
| `del obj[i]` | `__delitem__` |
| `x in obj` | `__contains__` (repli sur `__iter__`) |
| `for x in obj:` | `__iter__` puis `__next__` |
| `next(it)` | `__next__` |
| `reversed(obj)` | `__reversed__` |

## Bloc `with` (gestionnaire de contexte)
| Syntaxe | Méthode |
|---|---|
| entrée `with obj as x:` | `__enter__` (retour affecté à `x`) |
| sortie du bloc | `__exit__(self, exc_type, exc_value, traceback)` |

`__exit__` renvoie `True` pour avaler l'exception, `False`/`None` pour la laisser se propager.

## Appel et attributs
| Syntaxe | Méthode |
|---|---|
| `obj(...)` | `__call__` |
| `obj.attr` | `__getattribute__` (toujours), `__getattr__` (si non trouvé) |
| `obj.attr = v` | `__setattr__` |
| `del obj.attr` | `__delattr__` |
| `dir(obj)` | `__dir__` |

## Copie
| Syntaxe | Méthode |
|---|---|
| `copy.copy(obj)` | `__copy__` |
| `copy.deepcopy(obj)` | `__deepcopy__` |
