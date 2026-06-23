"""Rank competitions by an "inspiration score".

Deterministic and tunable: prize size and team count (popularity) are
log-scaled, your interest keywords add weight, still-open competitions are
boosted and ended ones penalized, and invitation-only ones nudged down.
"""

from __future__ import annotations

import math

from .model import Competition

# A starting interest profile aimed at "interesting AI/ML" inspiration.
DEFAULT_INTERESTS: tuple[str, ...] = (
    "agent", "llm", "ai", "model", "vision", "image", "health", "medical",
    "robot", "fraud", "audio", "speech", "time-series", "timeseries",
    "simulation", "edge", "safety", "benchmark", "hyperspectral", "reasoning",
    "multimodal", "forecast", "detection", "tracking", "generative",
)


def score(c: Competition, interests: tuple[str, ...] = DEFAULT_INTERESTS) -> float:
    text = f"{c.title} {c.description}".lower()
    hits = sum(1 for k in interests if k in text)
    s = math.log1p(c.prize_value) + 0.7 * math.log1p(c.teams) + 2.0 * hits
    s += 2.0 if not c.ended else -3.0
    if c.invitation_only:
        s -= 1.0
    return round(s, 3)


def rank(
    comps: list[Competition],
    interests: tuple[str, ...] = DEFAULT_INTERESTS,
    *,
    top: int | None = None,
    min_prize: int = 0,
    include_ended: bool = False,
) -> list[tuple[Competition, float]]:
    pool = [c for c in comps
            if c.prize_value >= min_prize and (include_ended or not c.ended)]
    scored = sorted(((c, score(c, interests)) for c in pool),
                    key=lambda x: x[1], reverse=True)
    return scored[:top] if top else scored
