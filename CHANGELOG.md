# Changelog

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/)
and this project adheres to [Semantic Versioning](https://semver.org/).

## [0.1.0] - 2026-06-22

### Added
- Parser for the Kaggle competitions listing text format (title / description +
  `Kind · N Teams · deadline` / `$prize`), plus a JSON-dump loader.
- Inspiration ranking (log-scaled prize & popularity, interest-keyword weighting,
  open-bonus, invitation/ended penalties) with `--interests`/`--min-prize`/`--top`.
- Markdown digest + JSON output.
- Optional official-competition fetching via the `[kaggle]` extra.
- `kaggle-radar` CLI: `from-file`, `from-api`, `version`.
- Offline test suite (12 tests on a real listing fixture) + CI.
