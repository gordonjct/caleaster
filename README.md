# caleaster

`caleaster` is a small Easter date utility.

It includes:

- `src/easter_dates.py`, a dependency-free Python script that prints Western and Orthodox Easter Sunday for the current year or a year you provide
- `easter.sh`, the original shell example that uses `ncal`
- `tests/test_easter_dates.py`, a small `unittest` suite

## Requirements

- Python 3

## Usage

Run for the current year:

```bash
python3 src/easter_dates.py
```

Run for a specific year:

```bash
python3 src/easter_dates.py 2026
```

Example output:

```text
Christian Easter Sunday: 5th April 2026
Orthodox Easter Sunday:  12th April 2026
```

## Tests

```bash
python3 -m unittest discover -s tests
```
