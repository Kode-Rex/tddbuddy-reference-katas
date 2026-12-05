# SCD Group 3 - Tennis Refactoring

Refactoring of a legacy tennis scoring function (single game) in Python.
`get_score(p1_score, p2_score, p1_name, p2_name)` returns text such as `Love-All`,
`Deuce`, `Advantage Serena` or `Win for Venus`.

## How to run (Python 3.11+)
```bash
cd tennis-refactoring/python
python -m venv .venv
.venv\Scripts\activate        # Windows
source .venv/bin/activate     # Linux / macOS
pip install -e ".[dev]"
pytest
python -c "from tennis_refactoring import get_score; print(get_score(4, 3, 'Ali', 'Sara'))"
```

## Group members
| Name | Roll number |
|---|---|
| Amna Zahid| SWEN241101101|
| Maryum Arshad | SWEN241101008 |
| Tehreem Ramzan | SWEN241101088 |
| Khadija Gill | SWEN241101090 |

## Credit
Based on Kode-Rex/tddbuddy-reference-katas (MIT, (c) Travis Frisinger / TDD Buddy).

## Changelog
### v1.0.0
- Renamed variables and named the magic values
- Replaced nested conditionals with guard clauses
- Extracted one function per game state and removed duplication
- Introduced a `Player` value object
- Replaced conditionals with `ScoringRule` polymorphism
- Added characterization tests; external behaviour unchanged
