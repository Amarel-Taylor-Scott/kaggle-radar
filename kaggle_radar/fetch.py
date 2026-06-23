"""Optional: fetch OFFICIAL competitions from the Kaggle API.

Requires the ``kaggle`` extra and valid Kaggle credentials:

    pip install 'kaggle-radar[kaggle]'
    # set ~/.kaggle/kaggle.json or KAGGLE_USERNAME / KAGGLE_KEY

Note: Kaggle's API does **not** list *Community* competitions — for those, save
or paste the listing text and use ``from-file`` / ``parse_listing``.
"""

from __future__ import annotations

from .model import Competition, parse_prize


def fetch_official(*, search: str = "", category: str = "", page: int = 1) -> list[Competition]:
    try:
        from kaggle.api.kaggle_api_extended import KaggleApi
    except Exception as exc:  # pragma: no cover - requires optional dep
        raise RuntimeError(
            "kaggle is not installed. Run: pip install 'kaggle-radar[kaggle]' and set "
            "Kaggle credentials. Community competitions aren't in the API — use from-file "
            "with a saved/pasted listing instead."
        ) from exc
    api = KaggleApi()  # pragma: no cover - requires creds/network
    api.authenticate()
    raw = api.competitions_list(search=search or None, category=category or None, page=page)
    out: list[Competition] = []
    for c in raw:
        reward = str(getattr(c, "reward", "") or "")
        ref = str(getattr(c, "ref", "") or "")
        out.append(Competition(
            title=str(getattr(c, "title", "") or ""),
            description=str(getattr(c, "description", "") or ""),
            kind=str(getattr(c, "category", "Featured") or "Featured"),
            prize=reward,
            prize_value=parse_prize(reward),
            teams=int(getattr(c, "teamCount", 0) or 0),
            deadline=str(getattr(c, "deadline", "") or ""),
            url=f"https://www.kaggle.com/competitions/{ref}" if ref else "",
        ))
    return out
