#!/usr/bin/env python3
"""Build a Markdown like-rich report from scored company cards."""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path


SCRIPT_DIR = Path(__file__).resolve().parent
SCORE_SCRIPT = SCRIPT_DIR / "score_candidates.py"


def load_scored_cards(path: Path) -> list[dict]:
    result = subprocess.run(
        [sys.executable, str(SCORE_SCRIPT), str(path), "--format", "json"],
        check=True,
        capture_output=True,
        text=True,
    )
    return json.loads(result.stdout)


def money(value: object, currency: str) -> str:
    if not isinstance(value, (int, float)):
        return "n/a"
    if currency.upper() in {"KRW", "JPY"}:
        return f"{currency} {value:,.0f}"
    return f"{currency} {value:,.2f}"


def build_report(cards: list[dict], title: str) -> str:
    lines = [
        f"# {title}",
        "",
        "This report is research support only, not investment advice.",
        "",
        "## Ranked Candidates",
        "",
        "| Rank | Ticker | Company | Current Price | Fair/Intrinsic Value | Buy Below | Upside/Downside | Best Lenses | Score | Thesis | Main Risk |",
        "|---:|---|---|---:|---:|---:|---:|---|---:|---|---|",
    ]
    for idx, card in enumerate(cards, 1):
        currency = card.get("currency", "")
        upside = card.get("upside_downside_pct")
        upside_text = "n/a" if upside is None else f"{upside:.1f}%"
        lenses = ", ".join(card.get("model_tags", []))
        lines.append(
            "| {rank} | {ticker} | {company} | {price} | {iv} | {buy} | {upside} | {lenses} | {score:.2f} | {thesis} | {risk} |".format(
                rank=idx,
                ticker=card.get("ticker", ""),
                company=card.get("company", ""),
                price=money(card.get("current_price"), currency),
                iv=money(card.get("intrinsic_value"), currency),
                buy=money(card.get("buy_below"), currency),
                upside=upside_text,
                lenses=lenses,
                score=card["composite_score"],
                thesis=str(card.get("thesis", "")).replace("|", "/"),
                risk=str(card.get("main_risk", "")).replace("|", "/"),
            )
        )

    lines.extend(["", "## Company Notes", ""])
    for card in cards:
        currency = card.get("currency", "")
        lines.extend(
            [
                f"### {card.get('company', '')} ({card.get('ticker', '')})",
                "",
                f"- Classification: {card.get('classification', '')}",
                f"- Best lenses: {', '.join(card.get('model_tags', [])) or 'n/a'}",
                f"- Valuation method: {card.get('valuation_method', 'n/a')} ({card.get('valuation_confidence', 'n/a')} confidence)",
                f"- Current price: {money(card.get('current_price'), currency)}",
                f"- Fair/intrinsic value: {money(card.get('intrinsic_value'), currency)}",
                f"- Buy-below price: {money(card.get('buy_below'), currency)}",
                f"- Thesis: {card.get('thesis', '')}",
                f"- Main risk: {card.get('main_risk', '')}",
                "",
            ]
        )

    lines.extend(["## Sources", ""])
    seen = set()
    for card in cards:
        for source in card.get("sources", []):
            key = (source.get("name"), source.get("url"))
            if key in seen:
                continue
            seen.add(key)
            url = source.get("url")
            access_date = source.get("access_date", "unknown date")
            if url:
                lines.append(f"- [{source.get('name', 'Source')}]({url}) (accessed {access_date})")
            else:
                lines.append(f"- {source.get('name', 'Source')} (accessed {access_date})")
    return "\n".join(lines).rstrip() + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description="Build a like-rich Markdown report from company cards.")
    parser.add_argument("input", type=Path, help="JSON file containing company cards")
    parser.add_argument("--title", default="Like Rich Investment Research Report")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    report = build_report(load_scored_cards(args.input), args.title)
    if args.output:
        args.output.write_text(report)
    else:
        print(report)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
