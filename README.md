# DataDiff

A Python toolkit for comparing CSV snapshots and identifying record changes, schema drift, duplicate keys and missing values.

## Quick start
Requires Python 3.10+.

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python -m datadiff.cli compare --old examples/baseline.csv --new examples/current.csv --key customer_id --out reports
```

Open `reports/report.html` in a browser.

## Features
- Added, removed, changed and unchanged record counts
- Schema change detection
- Missing-value and duplicate-key checks
- HTML report and JSON summary
- Synthetic sample datasets and automated tests

This is an initial release. It supports CSV input; Excel support and configurable rules are planned. Duplicate keys stop record-level comparison rather than being silently deduplicated.

## Project structure
See the `datadiff/`, `examples/` and `tests/` directories.

## Responsible use
Use synthetic or authorised data only. Do not commit confidential, personal or proprietary datasets. Review findings with the data owner.

## Contributing
Bug reports and pull requests are welcome. Include tests and reproducible examples.

## License
MIT.
