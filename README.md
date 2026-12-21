# 📡 kaggle-radar

[![CI](https://github.com/Amarel-Taylor-Scott/kaggle-radar/actions/workflows/ci.yml/badge.svg)](https://github.com/Amarel-Taylor-Scott/kaggle-radar/actions/workflows/ci.yml)
![python](https://img.shields.io/badge/python-3.10%2B-blue)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

**Surface the most interesting Kaggle competitions — official *and* community — as
a ranked Markdown inspiration digest.**

Kaggle's public API lists *official* competitions but **not** the newer
**Community** ones. `kaggle-radar` handles both: paste/save the competitions
listing (community) or pull from the API (official), and it parses, **ranks by an
inspiration score** (prize, popularity, time-left, and your interest keywords),
and renders a clean digest.

Pure-stdlib core — parsing, ranking, and rendering run with **no dependencies and
no network**. The Kaggle API is an optional extra.

## Install

```bash
pip install -e .                  # core (stdlib only)
pip install -e '.[kaggle]'        # add official-competition fetching
```

## Quick start

```bash
# Community comps: copy the listing from kaggle.com/competitions into a file…
kaggle-radar from-file listing.txt --interests agent,llm,health,vision --top 15

# …or pipe it in:
pbpaste | kaggle-radar from-file - --min-prize 1000

# Official comps via the API (needs the [kaggle] extra + credentials):
kaggle-radar from-api --search "image" --top 10

# Structured output:
kaggle-radar from-file listing.txt --json --out digest.json
```

Example (`kaggle-radar from-file examples/community_listing.txt --top 5`):

```markdown
| # | Competition | Kind | Prize | Teams | Deadline | Score |
|---|-------------|------|-------|-------|----------|-------|
| 1 | BenchFlow - Agent Skill Lift | Community | $20,000 | 73 | 2mo to go | 18.9 |
| 2 | The FREUID Challenge 2026 - IJCAI-ECAI | Community | $6,000 | 109 | 21d to go | 18.0 |
| 3 | Hyperspectral Object Tracking Challenge 2026 | Community | $3,526 | 41 | 3mo to go | 14.8 |
```

## What it parses

The `from-file` parser reads the **exact text** you see on the Kaggle
competitions page, e.g.:

```
BenchFlow - Agent Skill Lift
Evaluate AI agent skill effectiveness ... Community · 73 Teams · 2mo to go
$20,000
```

…extracting title, description, kind, prize, team count, deadline,
invitation-only, and ended status. JSON dumps (`[{title, prize, teams, …}]`) work
too.

## How ranking works

`score = log1p(prize) + 0.7·log1p(teams) + 2·(interest keyword hits) + open-bonus − penalties`

Open competitions are boosted; ended and invitation-only ones are nudged down.
Tune it with `--interests`, `--min-prize`, `--top`, and `--include-ended`.

## Use it as a library

```python
from kaggle_radar import parse_listing, rank, to_markdown

comps = parse_listing(open("listing.txt", encoding="utf-8").read())
ranked = rank(comps, ("agent", "health", "vision"), top=10)
print(to_markdown(ranked))
```

## Analog 0-100 Calibration and Multi-Silo Org Brain Integration

- **Continuous calibration**: Pair `kaggle-radar`'s transparent prize, team, and keyword scores with continuous `0-100` analog confidence calibration (`70%` default usable confidence floor) when deciding which competitions merit full experiment sprints.
- **Agent discovery files**: Machine-readable agent metadata lives in [SKILL.md](SKILL.md), [llms.txt](llms.txt), and [ATTRIBUTION_AND_PRIOR_ART.md](ATTRIBUTION_AND_PRIOR_ART.md).
- **Multi-Silo Org Brain**: Track saved competition digests alongside benchmark notebooks and team decisions with [org-brain-generator](https://github.com/Amarel-Taylor-Scott/org-brain-generator) (`v0.8.0`), or try the free Multi-Silo Org Brain and 0-100 Org Grader at [teleionlabs.com](https://teleionlabs.com/) and [app.teleionlabs.com/grader](https://app.teleionlabs.com/grader).

## License

[MIT](LICENSE) © Amarel Taylor Scott. Respect Kaggle's Terms of Service when
collecting listings.
