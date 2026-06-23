# Contributing

Thanks for helping improve **kaggle-radar**!

## Dev setup

```bash
pip install -e ".[dev]"      # core + pytest/ruff (no network needed)
pytest -q                    # the suite runs fully offline on the bundled fixture
```

## Where things live

- **Listing parsing** → `kaggle_radar/model.py` (`parse_listing`, `from_json`).
- **Ranking** → `kaggle_radar/rank.py` (`score`, interest profile).
- **Rendering** → `kaggle_radar/render.py` (Markdown / JSON).
- **Kaggle API** → `kaggle_radar/fetch.py` (optional dependency only).

Keep the core dependency-free; the Kaggle API stays an optional extra so tests
and CI run offline.

## Quality bar

- Add/extend tests in `tests/` against the bundled listing fixture.
- `pytest -q` passes and `python -m compileall kaggle_radar` is clean.
