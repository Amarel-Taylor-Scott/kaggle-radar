"""kaggle-radar — rank Kaggle competitions (official + community) into an inspiration digest."""

from __future__ import annotations

from .__version__ import __version__
from .model import Competition, from_json, load, parse_listing, parse_prize, to_dict
from .rank import DEFAULT_INTERESTS, rank, score
from .render import to_json, to_markdown

__all__ = [
    "__version__",
    "Competition", "parse_listing", "from_json", "load", "parse_prize", "to_dict",
    "rank", "score", "DEFAULT_INTERESTS",
    "to_markdown", "to_json",
]
