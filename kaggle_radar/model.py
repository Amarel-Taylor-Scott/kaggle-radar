"""Competition model + a parser for the Kaggle listing text format.

Kaggle's public API covers *official* competitions, but the newer **Community**
competitions aren't exposed there. The most reliable way to capture both is to
paste/save the listing text (exactly what you see on the competitions page) and
parse it — which is what ``parse_listing`` does, fully offline.

A listing record looks like::

    <title>
    <description ...> Community · <N> Teams · [Invitation Only · ] <deadline>
    $<prize>
"""

from __future__ import annotations

import json
import re
from dataclasses import asdict, dataclass, field

# Known Kaggle competition "kinds" (host categories), longest first.
_KINDS = [
    "Getting Started", "Code Competition", "Community", "Featured", "Research",
    "Playground", "Analytics", "Recruitment", "Simulations",
]

_TEAMS = re.compile(r"(\d[\d,]*)\s+Teams?\b", re.IGNORECASE)
_PRIZE = re.compile(r"\$\s*([\d,]+)")


@dataclass
class Competition:
    title: str
    description: str = ""
    kind: str = "Community"
    prize: str = ""
    prize_value: int = 0
    teams: int = 0
    deadline: str = ""
    ended: bool = False
    invitation_only: bool = False
    url: str = ""
    tags: tuple[str, ...] = field(default_factory=tuple)


def parse_prize(text: str) -> int:
    m = _PRIZE.search(text or "")
    return int(m.group(1).replace(",", "")) if m else 0


def _is_meta(line: str) -> bool:
    return ("·" in line) and bool(_TEAMS.search(line))


def _parse_meta_line(line: str) -> tuple[str, str, int, str, bool]:
    """Return (description, kind, teams, deadline, invitation_only)."""
    teams = int(_TEAMS.search(line).group(1).replace(",", ""))
    segs = [s.strip() for s in line.split("·")]
    head = segs[0]
    kind, desc = "Community", head
    for k in _KINDS:
        if head.endswith(k):
            kind = k
            desc = head[: -len(k)].strip()
            break
    deadline = segs[-1] if len(segs) > 1 else ""
    invitation = any("invitation only" in s.lower() for s in segs)
    return desc, kind, teams, deadline, invitation


def parse_listing(text: str) -> list[Competition]:
    lines = [ln.strip() for ln in text.splitlines() if ln.strip()]
    comps: list[Competition] = []
    for i, line in enumerate(lines):
        if not _is_meta(line):
            continue
        desc, kind, teams, deadline, invitation = _parse_meta_line(line)
        prev = lines[i - 1] if i >= 1 else ""
        title = prev if (prev and not prev.startswith("$") and not _is_meta(prev)) else ""
        nxt = lines[i + 1] if i + 1 < len(lines) else ""
        prize = nxt if nxt.startswith("$") else ""
        comps.append(Competition(
            title=title or "(untitled)",
            description=desc,
            kind=kind,
            prize=prize,
            prize_value=parse_prize(prize),
            teams=teams,
            deadline=deadline,
            ended="ago" in deadline.lower(),
            invitation_only=invitation,
        ))
    return comps


def from_json(text: str) -> list[Competition]:
    data = json.loads(text)
    items = data["competitions"] if isinstance(data, dict) and "competitions" in data else data
    out: list[Competition] = []
    for it in items:
        prize = str(it.get("prize", it.get("reward", "")))
        out.append(Competition(
            title=str(it.get("title", "(untitled)")),
            description=str(it.get("description", "")),
            kind=str(it.get("kind", it.get("category", "Community"))),
            prize=prize,
            prize_value=int(it.get("prize_value", parse_prize(prize))),
            teams=int(it.get("teams", it.get("teamCount", 0)) or 0),
            deadline=str(it.get("deadline", "")),
            ended=bool(it.get("ended", "ago" in str(it.get("deadline", "")).lower())),
            invitation_only=bool(it.get("invitation_only", False)),
            url=str(it.get("url", "")),
        ))
    return out


def load(text: str) -> list[Competition]:
    return from_json(text) if text.lstrip()[:1] in "[{" else parse_listing(text)


def to_dict(c: Competition) -> dict:
    d = asdict(c)
    d["tags"] = list(c.tags)
    return d
