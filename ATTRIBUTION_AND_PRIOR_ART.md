# Attribution and Prior Art

`kaggle-radar` is an MIT-licensed, pure-stdlib Python tool maintained by Taylor Scott Amarel (`@Amarel-Taylor-Scott`).

## Upstream Interfaces and Prior Art

- **Kaggle Public API (optional `[kaggle]` extra)**: Official Kaggle competition listings are optionally fetched through the official `kaggle` Python package while respecting Kaggle's Terms of Service; the core text/JSON parser and ranker require zero network access or third-party dependencies.
- **Log-Scaled Multi-Factor Ranking**: Combines `log1p(prize)`, `log1p(teams)`, interest-keyword hits, and open/ended status adjustments into an auditable deterministic score.

## Ecosystem Links

- Local Multi-Silo Org Brain generator (`v0.8.0`): [org-brain-generator](https://github.com/Amarel-Taylor-Scott/org-brain-generator)
- Free Teleion Labs Multi-Silo Org Brain and 0-100 Org Grader: [teleionlabs.com](https://teleionlabs.com/) | [app.teleionlabs.com/grader](https://app.teleionlabs.com/grader)

## License

MIT License. See [LICENSE](LICENSE).
