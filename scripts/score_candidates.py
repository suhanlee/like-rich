#!/usr/bin/env python3
"""Score like-rich company cards and emit ranked JSON or Markdown."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


WEIGHTS = {
    "business_quality": 0.20,
    "management_incentives": 0.12,
    "financial_strength": 0.15,
    "growth_runway": 0.15,
    "valuation_downside": 0.18,
    "catalyst_reflexivity": 0.10,
    "evidence_quant": 0.10,
}


def classify(score: float) -> str:
    if score >= 4.3:
        return "elite opportunity candidate"
    if score >= 3.8:
        return "strong watchlist or deep-dive candidate"
    if score >= 3.2:
        return "interesting only with valuation, catalyst, or edge"
    if score >= 2.5:
        return "weak watchlist"
    return "reject"


def score_card(card: dict) -> dict:
    scores = card.get("scores", {})
    missing = [key for key in WEIGHTS if key not in scores]
    if missing:
        raise ValueError(f"{card.get('ticker', '<unknown>')} missing scores: {', '.join(missing)}")
    composite = sum(float(scores[key]) * weight for key, weight in WEIGHTS.items())
    current_price = card.get("current_price")
    intrinsic_value = card.get("intrinsic_value")
    if isinstance(current_price, (int, float)) and current_price and isinstance(intrinsic_value, (int, float)):
        card["upside_downside_pct"] = (intrinsic_value / current_price - 1.0) * 100.0
    else:
        card["upside_downside_pct"] = None
    card["composite_score"] = round(composite, 2)
    card["classification"] = classify(composite)
    return card


def render_markdown(cards: list[dict]) -> str:
    lines = [
        "| Rank | Ticker | Company | Price | Fair/Intrinsic | Buy Below | Upside/Downside | Lenses | Score | Classification | Thesis | Main Risk |",
        "|---:|---|---|---:|---:|---:|---:|---|---:|---|---|---|",
    ]
    for idx, card in enumerate(cards, 1):
        upside = card.get("upside_downside_pct")
        upside_text = "n/a" if upside is None else f"{upside:.1f}%"
        lenses = ", ".join(card.get("model_tags", []))
        lines.append(
            "| {rank} | {ticker} | {company} | {price} | {iv} | {buy} | {upside} | {lenses} | {score:.2f} | {classification} | {thesis} | {risk} |".format(
                rank=idx,
                ticker=card.get("ticker", ""),
                company=card.get("company", ""),
                price=card.get("current_price", "n/a"),
                iv=card.get("intrinsic_value", "n/a"),
                buy=card.get("buy_below", "n/a"),
                upside=upside_text,
                lenses=lenses,
                score=card["composite_score"],
                classification=card["classification"],
                thesis=str(card.get("thesis", "")).replace("|", "/"),
                risk=str(card.get("main_risk", "")).replace("|", "/"),
            )
        )
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Score and rank like-rich company cards.")
    parser.add_argument("input", type=Path, help="JSON file containing a list of company cards")
    parser.add_argument("--format", choices=["json", "markdown"], default="json")
    args = parser.parse_args()

    cards = json.loads(args.input.read_text())
    if not isinstance(cards, list):
        raise SystemExit("Input must be a JSON list of company cards.")
    ranked = sorted((score_card(dict(card)) for card in cards), key=lambda card: card["composite_score"], reverse=True)
    if args.format == "markdown":
        print(render_markdown(ranked))
    else:
        print(json.dumps(ranked, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        print(f"error: {exc}", file=sys.stderr)
        raise SystemExit(1)
