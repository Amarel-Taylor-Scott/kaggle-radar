"""Offline tests — parse the real listing format, rank, render. No network."""

from __future__ import annotations

import json
from pathlib import Path

from kaggle_radar import (Competition, from_json, load, parse_listing,
                          parse_prize, rank, score, to_json, to_markdown)

LISTING = (Path(__file__).resolve().parent.parent / "examples" / "community_listing.txt").read_text(encoding="utf-8")


def test_parse_prize():
    assert parse_prize("$10,000") == 10000
    assert parse_prize("$1") == 1
    assert parse_prize("$3,526") == 3526
    assert parse_prize("no prize") == 0


def test_parse_listing_counts():
    comps = parse_listing(LISTING)
    assert len(comps) == 9  # nine records in the fixture


def test_parse_listing_fields():
    comps = {c.title: c for c in parse_listing(LISTING)}
    bench = comps["BenchFlow - Agent Skill Lift"]
    assert bench.prize_value == 20000
    assert bench.teams == 73
    assert bench.kind == "Community"
    assert bench.ended is False
    assert "agent" in bench.description.lower()


def test_parse_invitation_only_and_ended():
    comps = {c.title: c for c in parse_listing(LISTING)}
    kse = comps["KSE - Prozorro. Predict Auction Participation"]
    assert kse.invitation_only is True
    assert kse.ended is False
    ds = comps["DSCubed Kaggle Competition 2026 S1"]
    assert ds.invitation_only is True
    assert ds.ended is True  # "1mo ago"


def test_singular_team_parses():
    comps = {c.title: c for c in parse_listing(LISTING)}
    assert comps["Battlesnake Blackout 2026"].teams == 1


def test_unicode_title_survives():
    comps = parse_listing(LISTING)
    assert any("игристое" in c.title for c in comps)


def test_rank_prefers_high_value_open_relevant():
    comps = parse_listing(LISTING)
    ranked = rank(comps, ("agent", "ai", "fraud", "tracking"))
    top_titles = [c.title for c, _ in ranked[:3]]
    # BenchFlow ($20k, 73 teams, "agent ... safety") should rank near the top
    assert "BenchFlow - Agent Skill Lift" in top_titles
    # ended competitions are excluded by default
    assert all(not c.ended for c, _ in ranked)


def test_rank_filters():
    comps = parse_listing(LISTING)
    ranked = rank(comps, min_prize=5000)
    assert all(c.prize_value >= 5000 for c, _ in ranked)
    ranked_top = rank(comps, top=2)
    assert len(ranked_top) == 2


def test_rank_include_ended():
    comps = parse_listing(LISTING)
    ranked = rank(comps, include_ended=True)
    assert any(c.ended for c, _ in ranked)


def test_from_json_roundtrip():
    comps = parse_listing(LISTING)
    payload = json.dumps([{"title": c.title, "prize": c.prize, "teams": c.teams,
                           "description": c.description, "deadline": c.deadline}
                          for c in comps], ensure_ascii=False)
    back = from_json(payload)
    assert len(back) == len(comps)
    assert back[4].prize_value == 20000


def test_load_dispatch():
    assert len(load(LISTING)) == 9
    assert len(load("[]")) == 0


def test_render_markdown_and_json():
    comps = parse_listing(LISTING)
    ranked = rank(comps, top=5)
    md = to_markdown(ranked, title="Test digest")
    assert "# 📡 Test digest" in md
    assert "| # | Competition |" in md
    data = json.loads(to_json(ranked))
    assert len(data) == 5
    assert "score" in data[0]
