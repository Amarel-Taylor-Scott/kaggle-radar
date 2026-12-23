# Security Policy

`kaggle-radar` parses competition listings and (optionally) calls the Kaggle API.

- The core does **no network access**; only the optional `[kaggle]` extra makes
  outbound requests (and needs your Kaggle credentials).
- Respect Kaggle's Terms of Service when collecting listing text.

## Reporting

Use [GitHub's private report form](https://github.com/Amarel-Taylor-Scott/kaggle-radar/security/advisories/new) for any security concern rather than opening a
public issue.
