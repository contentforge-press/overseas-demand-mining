#!/usr/bin/env python3
"""Score overseas business opportunities on six weighted dimensions.

Input CSV columns:
    id,name,pain,wtp,reach,leverage,gap,risk,evidence_count,notes

Each dimension is 0-5. Weights:
    pain 25%, wtp 25%, reach 15%, leverage 15%, gap 10%, risk 10%

Verdicts:
    PRIORITIZE              score >= 4.0 and evidence_count >= 5
    WATCH                   3.2 <= score < 4.0 and evidence_count >= 5
    DROP                    score < 3.2 and evidence_count >= 5
    INSUFFICIENT_EVIDENCE   evidence_count < 5 (caps the verdict)
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path

WEIGHTS = {
    "pain": 0.25,
    "wtp": 0.25,
    "reach": 0.15,
    "leverage": 0.15,
    "gap": 0.10,
    "risk": 0.10,
}

REQUIRED = ["id", "name", *WEIGHTS.keys(), "evidence_count"]
MIN_EVIDENCE_DEFAULT = 5
PRIORITIZE = 4.0
WATCH = 3.2


def _num(value: str, field: str, row_no: int) -> float:
    try:
        number = float(value)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"row {row_no}: {field} must be a number, got {value!r}") from exc
    if not 0 <= number <= 5:
        raise ValueError(f"row {row_no}: {field} must be between 0 and 5, got {number}")
    return number


def score_row(row: dict, row_no: int, min_evidence: int) -> dict:
    dims = {field: _num(row.get(field, ""), field, row_no) for field in WEIGHTS}
    evidence_raw = row.get("evidence_count", "")
    try:
        evidence = int(float(evidence_raw))
    except (TypeError, ValueError) as exc:
        raise ValueError(f"row {row_no}: evidence_count must be an integer, got {evidence_raw!r}") from exc

    weighted = sum(dims[field] * WEIGHTS[field] for field in WEIGHTS)
    score = round(weighted, 2)

    if evidence < min_evidence:
        verdict = "INSUFFICIENT_EVIDENCE"
    elif score >= PRIORITIZE:
        verdict = "PRIORITIZE"
    elif score >= WATCH:
        verdict = "WATCH"
    else:
        verdict = "DROP"

    return {
        "id": str(row.get("id", "")).strip(),
        "name": str(row.get("name", "")).strip(),
        **{field: dims[field] for field in WEIGHTS},
        "evidence_count": evidence,
        "score": score,
        "verdict": verdict,
        "notes": str(row.get("notes", "")).strip(),
    }


def load(path: Path) -> list[dict]:
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames is None:
            raise ValueError("input CSV has no header")
        missing = [field for field in REQUIRED if field not in reader.fieldnames]
        if missing:
            raise ValueError(f"missing required columns: {', '.join(missing)}")
        return list(reader)


def render_markdown(rows: list[dict], source: str) -> str:
    lines = [
        "# Opportunity ranking",
        "",
        f"Source: `{source}`",
        "",
        "| Rank | ID | Opportunity | Score | Verdict | Evidence | Notes |",
        "|---:|---|---|---:|---|---:|---|",
    ]
    for index, row in enumerate(rows, start=1):
        notes = row["notes"].replace("|", "/")
        lines.append(
            f"| {index} | {row['id']} | {row['name']} | {row['score']:.2f} | "
            f"{row['verdict']} | {row['evidence_count']} | {notes} |"
        )

    lines += [
        "",
        "## How to read this",
        "",
        "- `PRIORITIZE` (>= 4.00): run the 14-day validation now.",
        "- `WATCH` (3.20-3.99): collect missing evidence before spending.",
        "- `DROP` (< 3.20): do not build; record the reason.",
        "- `INSUFFICIENT_EVIDENCE` (< 5 cards): score is informational only; the verdict is capped.",
        "",
        "Weights: pain 25%, willingness-to-pay 25%, reachability 15%, delivery leverage 15%, competitive gap 10%, risk resilience 10%.",
        "",
    ]
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Score overseas opportunities.")
    parser.add_argument("--input", required=True, type=Path, help="input CSV path")
    parser.add_argument("--out", type=Path, help="optional output CSV path")
    parser.add_argument("--json", action="store_true", help="print JSON instead of markdown")
    parser.add_argument(
        "--min-evidence",
        type=int,
        default=MIN_EVIDENCE_DEFAULT,
        help=f"minimum evidence cards (default {MIN_EVIDENCE_DEFAULT})",
    )
    args = parser.parse_args(argv)

    if not args.input.exists():
        print(f"error: input not found: {args.input}", file=sys.stderr)
        return 2

    try:
        raw_rows = load(args.input)
        rows = [score_row(row, i, args.min_evidence) for i, row in enumerate(raw_rows, start=2)]
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if not rows:
        print("error: input CSV has no data rows", file=sys.stderr)
        return 2

    rows.sort(key=lambda item: (item["verdict"] == "INSUFFICIENT_EVIDENCE", -item["score"]))

    if args.json:
        print(json.dumps(rows, ensure_ascii=False, indent=2))
    else:
        print(render_markdown(rows, str(args.input)))

    if args.out:
        fieldnames = ["id", "name", *WEIGHTS.keys(), "evidence_count", "score", "verdict", "notes"]
        with args.out.open("w", encoding="utf-8", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(rows)
        print(f"\nWrote {args.out}", file=sys.stderr)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
