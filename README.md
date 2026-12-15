# unitkit

A tiny, synthetic Python package for demoing a coding agent. No real data, no dependencies.

## Contributing rules (the Dev Agent follows these)
- Standard library only. Python 3.10 or newer.
- Every behaviour change ships with a `unittest` test in `tests/`.
- Run the checks with `python -m unittest discover -s tests -t .`
- Branches are named `dev-agent/issue-<number>-<short-slug>`; never commit to `main`.
- Pull request titles are at most 72 characters; the body ends with `Closes #<number>`.
- Do not edit `.github/` or CI configuration.

## Usage
```python
from unitkit import celsius_to_fahrenheit, km_to_miles
celsius_to_fahrenheit(100)  # 212.0
km_to_miles(10)             # 6
```
