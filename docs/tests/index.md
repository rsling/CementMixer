# Test descriptions

One page per module or class: what its tests cover and how they are built. The rules for tests are in `CONTRIBUTING.md`, section 6.

All tests are run with `pytest`. Integration tests carry the marker `integration` and are left out with `pytest -m "not integration"`.

Every directory under `tests/` contains an `__init__.py`. Without it, mypy rejects two test files that have the same name in different directories.

```{toctree}
:maxdepth: 1

cli
```
