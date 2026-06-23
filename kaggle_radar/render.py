"""Render a ranked list of competitions as a Markdown digest or JSON."""

from __future__ import annotations

import json

from .model import Competition, to_dict


def to_markdown(ranked: list[tuple[Competition, float]], *,
                title: str = "Kaggle inspiration digest") -> str:
    out: list[str] = []
    out.append(f"# 📡 {title}\n")
    out.append(f"{len(ranked)} competitions, ranked by inspiration score.\n")
    out.append("| # | Competition | Kind | Prize | Teams | Deadline | Score |")
    out.append("|---|-------------|------|-------|-------|----------|-------|")
    for i, (c, s) in enumerate(ranked, 1):
        out.append(f"| {i} | {c.title} | {c.kind} | {c.prize or '—'} | {c.teams} | "
                   f"{c.deadline or '—'} | {s} |")
    out.append("")
    out.append("## Details\n")
    for i, (c, s) in enumerate(ranked, 1):
        out.append(f"### {i}. {c.title}  ·  score {s}")
        meta = [c.kind, c.prize or "no prize", f"{c.teams} teams", c.deadline or "—"]
        if c.invitation_only:
            meta.append("invitation only")
        if c.ended:
            meta.append("ended")
        out.append("_" + " · ".join(meta) + "_\n")
        if c.description:
            out.append(c.description + "\n")
        if c.url:
            out.append(f"<{c.url}>\n")
    return "\n".join(out)


def to_json(ranked: list[tuple[Competition, float]]) -> str:
    rows = [{**to_dict(c), "score": s} for c, s in ranked]
    return json.dumps(rows, indent=2, ensure_ascii=False)
