# seatplan

Create a reproducible seating assignment from a roster.

![Workflow](assets/flow.svg)

## Run

Python 3.9+, standard library only.

```bash
python3 main.py sample.csv
python3 main.py sample.csv --output report.json
python3 -m unittest discover -s tests -v
```

## CSV schema

Required columns: `name`.

```csv
name
Ada
Lin
Grace
```

The input is read-only. Invalid dates, values or required columns produce a clear error and non-zero exit status. Reports are JSON and can be redirected or saved with `--output`.

## Layout

- `main.py` — CLI and domain logic
- `tests/test_main.py` — regression test
- `sample.csv` — example input
- `assets/flow.svg` — workflow illustration

MIT licensed. Contributions with focused tests are welcome.
