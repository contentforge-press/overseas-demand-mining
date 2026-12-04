# Overseas Demand Mining

**Turn public demand signals into evidence-backed pain points, price bands, and a ranked list of what to sell overseas next.**

Most "market research" is market-size theater. This skill does the opposite: it collects verbatim evidence, grades it, and tells you what to do next — including when the honest answer is *"not enough evidence."*

---

## What it produces

| Output | Why it matters |
|---|---|
| **Evidence cards** | Verbatim quotes with URL + date, graded S/A/B/C |
| **Pain map** | Functional, economic, emotional, social pain, scored 0–5 |
| **WTP band** | Anchored to public prices and real alternatives — not invented |
| **Opportunity scorecard** | Six weighted dimensions, ranked |
| **Decision brief** | Recommendation + counter-evidence + unknowns |
| **14-day plan** | What to verify next, with pass/fail thresholds |
| **Channel test card** | 7-day reachability test: kill or scale before you spam |

## Quickstart

```bash
git clone https://github.com/contentforge-press/overseas-demand-mining.git
cd overseas-demand-mining
python3 scripts/score.py --input templates/pain-scorecard.csv
```

Expected output:

```
| Rank | ID | Opportunity | Score | Verdict | Evidence |
| 1 | A | White-label accessibility audit | 4.22 | PRIORITIZE | 18 |
| 2 | B | GEO / AI search visibility audit | 3.65 | WATCH | 11 |
```

Then ask your agent:

> Use `overseas-demand-mining`. Decision question: can we sell a fixed-price white-label accessibility audit (50 pages, 3–5 days) to 5–50 person web agencies in the US/UK/CA/AU at $600–$900 wholesale? Run the source sweep, produce 15 evidence cards, an ICP, a WTP band, and a scorecard.

The first output should be a **decision card + source plan**, not a market-size number.

## Install as an agent skill

Copy the folder into your agent's skills directory:

```bash
cp -r overseas-demand-mining ~/.your-agent/skills/
```

The entry point is `SKILL.md`. It is written for progressive disclosure: the core workflow is short; deep references load only when needed.

## How it works

```
Decision question
      ↓
Market grid (country × vertical × buyer size × trigger)
      ↓
Tiered source sweep (S = money/deadlines, A = first-hand pain)
      ↓
Evidence cards (verbatim + URL + date)
      ↓
Pain → JTBD → WTP band
      ↓
Six-dimension scorecard
      ↓
Decision brief + 14-day validation plan
      ↓
7-day channel test (10 touches, kill/scale)
```

### The six dimensions

| Dimension | Weight | 5 means |
|---|---:|---|
| Pain intensity | 25% | already paying, hiring, or pushed by a client/deadline |
| Payment evidence | 25% | paid alternative + budget + price reaction |
| Reachability | 15% | 100 named prospects + 3 channels |
| Delivery leverage | 15% | existing capability, low marginal cost |
| Competitive gap | 10% | nobody combines fixed price + speed + white-label + evidence |
| Risk resilience | 10% | not killed by one regulation or platform change |

Verdicts: `PRIORITIZE` ≥4.0, `WATCH` 3.2–3.99, `DROP` <3.2, `INSUFFICIENT_EVIDENCE` if fewer than 5 cards.

## Design principles

1. **Evidence before opinion** — no URL + date, no claim.
2. **Five buy signals only** — already paying, hiring, DIY-ing, hard deadline, public complaint.
3. **Price anchors, not guesses** — at least three before recommending a price.
4. **Unknown is a valid output** — "insufficient evidence" beats a plausible number.
5. **Public sources only** — no PII, no paywall bypass, no private groups.
6. **Quote ≠ interpretation** — `verbatim` is sacred; `notes` is yours.
7. **Test channels before scaling** — never initiate email; 10 compliant inbound touches, then kill or scale.

## Repository layout

```
SKILL.md                     # agent entry point
README.md                    # this file
README.zh-CN.md              # 中文说明
references/
  source-map.md              # where to look, what each source proves
  pain-taxonomy.md           # four pain layers + severity rubric
  wtp-signals.md             # 12 payment signals
  channel-reachability.md    # why cold email fails + channel tests
templates/
  icp.md
  interview-guide.md
  pain-scorecard.csv
scripts/
  score.py                   # weighted scoring CLI
examples/
  sample-output.md           # filled worked example
evals/
  cases.md                   # 10 eval cases, 3 adversarial
  rubric.md                  # 100-point quality bar
tests/
  test_score.py
```

## Limitations

- **Not a market-size tool.** It deliberately refuses top-down TAM claims without a bottom-up check.
- **Not a lead scraper.** It does not collect emails, profiles, or private data.
- **Not an outreach tool.** It tests channel reachability and produces a card; you still have to show up and contribute.
- **Not legal advice.** Compliance conclusions require a qualified professional.
- **English-first.** The method transfers, but source coverage and query patterns are optimized for US/UK/CA/AU markets.
- **Price data ages fast.** Re-check pricing pages monthly; regulations quarterly.

## Quality bar

Every release runs 10 eval cases (3 adversarial: fake quote, single-post trend, prompt injection) and must score **≥80/100**, with **evidence traceability ≥24/30**. See `evals/`.

## Contributing

1. Open an issue describing the source or method gap.
2. Add an eval case first — show what "good" looks like.
3. Keep `SKILL.md` under 500 lines; put depth in `references/`.
4. Never include real client data, secrets, or personal information.
5. Run `python3 -m unittest discover -s tests` before opening a PR.

## License

MIT. See `LICENSE`.
