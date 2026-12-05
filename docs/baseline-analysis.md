# Baseline Analysis - Tennis Refactoring (Group 3)

## Source
Kode-Rex/tddbuddy-reference-katas, `tennis-refactoring` (MIT licence).
The repository's `python` folder already contains a refactored reference solution.
The legacy function is published in the kata brief in JavaScript-style syntax, so we
ported it line by line to Python and used that port as our starting point.

## Code smells
| # | Smell | Where in legacy code | Fowler technique | Branch |
|---|---|---|---|---|
| 1 | Mysterious Name | `p1Score`, `diff`, `result` | Rename Variable | refactor/rename |
| 2 | Magic Literals | `3`, `4`, inline list of point names | Replace Magic Literal | refactor/rename |
| 3 | Nested Conditionals | if inside if, one mutable `result` | Replace Nested Conditional with Guard Clauses | refactor/guard-clauses |
| 4 | Long Function | `get_score` handles three game states | Extract Function | refactor/extract-method |
| 5 | Duplicated Code | separate branches for each player | Consolidate duplicate logic with a `leader` variable (Extract Variable) | refactor/extract-method |
| 6 | Data Clumps / Primitive Obsession | name and score always travel together | Introduce Parameter Object | refactor/extract-class |
| 7 | Repeated state switching | conditional chooses behaviour by game state | Replace Conditional with Polymorphism | refactor/polymorphism |

## Behaviour to preserve
- Public signature: `get_score(p1_score, p2_score, p1_name, p2_name) -> str` (positional calls).
- All outputs for scores -1 to 7 for both players, recorded from the legacy code.
- Quirks kept on purpose: equal negative scores return an empty string, and -1 against
  another in-play score indexes the list from the end. Fixing them would change behaviour.

Note: parameter names change to snake_case, so keyword-argument callers would be affected.
No such callers exist in this codebase.

## Design model
![Design model](design-model.png)
