"""kaggle-radar CLI — rank Kaggle competitions into an inspiration digest."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .__version__ import __version__
from .model import load
from .rank import DEFAULT_INTERESTS, rank
from .render import to_json, to_markdown


def _interests(arg: str) -> tuple[str, ...]:
    if not arg:
        return DEFAULT_INTERESTS
    return tuple(s.strip().lower() for s in arg.split(",") if s.strip())


def _emit(ranked, as_json: bool, out: str, title: str) -> int:
    text = to_json(ranked) if as_json else to_markdown(ranked, title=title)
    if out:
        Path(out).write_text(text + "\n", encoding="utf-8")
        print(f"Wrote {out} ({len(ranked)} competitions)")
    else:
        print(text)
    return 0


def cmd_from_file(args: argparse.Namespace) -> int:
    text = sys.stdin.read() if args.path == "-" else Path(args.path).read_text(encoding="utf-8")
    comps = load(text)
    ranked = rank(comps, _interests(args.interests), top=args.top,
                  min_prize=args.min_prize, include_ended=args.include_ended)
    return _emit(ranked, args.json, args.out, args.title)


def cmd_from_api(args: argparse.Namespace) -> int:
    from .fetch import fetch_official
    try:
        comps = fetch_official(search=args.search, category=args.category)
    except RuntimeError as exc:
        print(str(exc), file=sys.stderr)
        return 2
    ranked = rank(comps, _interests(args.interests), top=args.top,
                  min_prize=args.min_prize, include_ended=args.include_ended)
    return _emit(ranked, args.json, args.out, args.title)


def cmd_version(_: argparse.Namespace) -> int:
    print(f"kaggle-radar {__version__}")
    return 0


def _add_common(p: argparse.ArgumentParser) -> None:
    p.add_argument("--interests", default="", help="Comma-separated keywords (default: built-in AI set)")
    p.add_argument("--top", type=int, default=None, help="Keep only the top N")
    p.add_argument("--min-prize", type=int, default=0, help="Drop competitions below this prize (USD)")
    p.add_argument("--include-ended", action="store_true", help="Include competitions that already ended")
    p.add_argument("--title", default="Kaggle inspiration digest", help="Digest title")
    p.add_argument("--json", action="store_true", help="Emit JSON instead of Markdown")
    p.add_argument("--out", default="", help="Write output to this path")


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="kaggle-radar",
                                description="Rank Kaggle competitions (official + community) into an inspiration digest")
    p.add_argument("-V", "--version", action="version", version=f"%(prog)s {__version__}")
    sub = p.add_subparsers(dest="command")

    pf = sub.add_parser("from-file", help="Parse a pasted/saved listing (text) or JSON dump; '-' for stdin")
    pf.add_argument("path")
    _add_common(pf)
    pf.set_defaults(func=cmd_from_file)

    pa = sub.add_parser("from-api", help="Fetch OFFICIAL competitions via the Kaggle API (needs [kaggle] extra)")
    pa.add_argument("--search", default="", help="Search term")
    pa.add_argument("--category", default="", help="Kaggle category filter")
    _add_common(pa)
    pa.set_defaults(func=cmd_from_api)

    sub.add_parser("version", help="Print version").set_defaults(func=cmd_version)
    return p


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    if not getattr(args, "command", None):
        parser.print_help()
        sys.exit(0)
    sys.exit(args.func(args))


if __name__ == "__main__":
    main()
