---
name: overseas-demand-mining
description: Turn public overseas demand signals into evidence-backed pain points, willingness-to-pay estimates, and a ranked opportunity list. Use when the user wants to research a new overseas market, validate a white-label service, mine Reddit/G2/review/community complaints, estimate what buyers already pay, or decide which niche to sell into next. Do not use for scraping personal data, bypassing paywalls, outbound spam, or legal/tax advice.
license: MIT
metadata:
  author: 49-team
  version: "1.1.1"
  updated: "2026-12-04"
---

# Overseas Demand Mining

A research workflow that produces **evidence, not market-size theater**.

It answers one question: *which overseas buyers are already paying to solve a painful problem, and what should we sell them first?*

## What you get

1. **Evidence cards** — verbatim quotes with URL and date, graded by source quality.
2. **Pain map** — functional, emotional, social, and economic pain, scored 0–5.
3. **Willingness-to-pay (WTP) estimate** — anchored to public prices and real alternatives, never invented.
4. **Opportunity scorecard** — six weighted dimensions, ranked.
5. **One-page decision brief** — recommendation, counter-evidence, unknowns.
6. **14-day validation plan** — exactly what to verify next, with pass/fail thresholds.
7. **Channel test card** — a 7-day reachability test so you don't scale cold email into a void.

## When to use

Use this skill when the user asks to:

- research a new overseas market, country, or vertical;
- validate a white-label service or productized service;
- mine Reddit, Hacker News, IndieHackers, G2, Capterra, Trustpilot, App Store, or Chrome Web Store for demand;
- estimate what overseas buyers already pay for a service;
- decide which niche or offer to prioritize;
- build an ICP, interview guide, or opportunity scorecard.

Typical triggers: "海外市场调研", "挖海外客户痛点", "白标服务", "验证这个方向", "他们愿意付多少钱", "Reddit 上有没有人抱怨", "帮我排优先级".

## When not to use

- **Legal, tax, or compliance advice** — point to official sources and a qualified professional.
- **Personal data collection** — no emails, phone numbers, profiles, or private groups.
- **Bypassing paywalls, logins, CAPTCHAs, or robots.txt**.
- **Outbound spam** — do not generate mass DMs or scraped email lists.
- **Pure copywriting, translation, or technical SEO audits** — use a different skill.
- **Already-validated offer needing delivery SOP** — use an operations skill.

## Operating principles

1. **Evidence before opinion.** No URL + date = no claim. Label `verified`, `unverified`, or `inferred`.
2. **Only five buy signals count.** Already paying, already hiring, already DIY-ing, hard deadline, public complaint. Everything else is noise.
3. **Price anchors, not guesses.** Find at least three public prices or real quote reactions before recommending a price.
4. **Unknown is a valid output.** Write "insufficient evidence" instead of filling gaps with plausible numbers.
5. **Public sources only.** No PII, no private groups, no bypassing access controls.
6. **Separate the quote from the interpretation.** `verbatim` is sacred; `notes` is yours.

## Workflow

### Step 0 — Write the decision question

Bad research starts with a bad question. Force one sentence:

> In **[country/region]**, do **[buyer role]** at **[company size]** in **[vertical]** pay **[price band]** for **[deliverable]** to solve **[pain]** triggered by **[event]**?

If the user cannot answer one slot, ask. Do not start searching until the question is answerable.

Output a **decision card**:

| Field | Value |
|---|---|
| Decision | build / skip / choose between |
| Market | country + vertical + company size |
| Buyer | role + who signs |
| Deliverable | concrete scope |
| Price band | wholesale + resale + margin floor |
| Trigger | event that creates urgency |
| Deadline | what must be answered in 14 days |
| Kill criterion | evidence that would make us stop |

### Step 1 — Build the market grid

Do not treat "overseas" as one market. Split into:

```
country × vertical × buyer size × trigger event
```

Score each cell on five dimensions (1–5): payment capacity, English serviceability, timezone fit, compliance difficulty (inverse), reachability.

Output the top 2 cells to validate, not a 40-page landscape.

### Step 2 — Sweep sources by tier

| Tier | Sources | Proves | Does not prove |
|---|---|---|---|
| S | procurement notices, regulatory fines, earnings calls, public pricing pages, job posts | money already spent, hard deadlines | buyer feelings |
| A | Reddit, HN, IndieHackers, G2/Capterra 1–3 star, Trustpilot, App Store, Chrome Web Store | pain, alternatives, switching intent | market size |
| B | industry reports, news, blogs, newsletters | context, trends | specific willingness to pay |
| C | AI summaries, unsourced quotes, second-hand retellings | leads only | **never cite as evidence** |

**Minimum sweep per cell**: 8 query groups, at least 15 A/S-tier evidence cards.

See `references/source-map.md` for exact sources, query patterns, and access notes.

### Step 3 — Write evidence cards

Use this schema exactly:

```yaml
id: E-YYYYMMDD-NNN
source_tier: S | A | B | C
source_url: https://...
captured_at: YYYY-MM-DD
published_at: YYYY-MM-DD
verbatim: "exact words, never paraphrased"
context: who said it, company size, role, situation
pain: one-sentence summary
current_alternative: what they do now
cost_signal: time / money / risk, quantified if possible
emotion: 1-5
switch_intent: 0-3   # 0 none, 1 complaining, 2 looking, 3 already switching
pay_signal: P0-P3
tags: [...]
notes: your interpretation, separate from the quote
```

Hard rules:

- `verbatim` must be word-for-word. If you only have a paraphrase, mark `unverified` and do not use it as evidence.
- No `source_url` or `published_at` → not evidence.
- One quote reposted in five places counts as **one** card, tagged `syndicated`.
- `notes` may infer; `verbatim` may not.

### Step 4 — Convert pain into JTBD and WTP

For every pain card that scores ≥4/5, answer four questions:

1. **Trigger** — what event made them start looking?
2. **Job** — what are they trying to accomplish (functional / emotional / social)?
3. **Status quo** — what do they do now, and why is it insufficient?
4. **Success** — how do they judge "worth the money"?

Then anchor price with at least three of:

- public competitor pricing (unit, scope, turnaround, terms);
- total cost of the current alternative (tools + hours + risk);
- hiring cost for the same capability;
- real quote reactions from interviews (record the comparison they make, not just "too expensive");
- resale math: what an agency can charge its client, minus target margin.

Never output a single price. Output a band with the assumptions behind it.

### Step 5 — Score the opportunity

Six dimensions, each 0–5:

| Dimension | Weight | 5 means |
|---|---|---|
| Pain intensity | 25% | already paying, hiring, or being pushed by a client/deadline |
| Payment evidence | 25% | paid alternative + budget + price reaction |
| Reachability | 15% | 100 named prospects + 3 channels |
| Delivery leverage | 15% | existing capability, low marginal cost |
| Competitive gap | 10% | nobody combines fixed price + speed + white-label + evidence |
| Risk resilience | 10% | not killed by one regulation/platform/currency shock |

Run:

```bash
python3 scripts/score.py --input templates/pain-scorecard.csv
```

Verdicts:

- **PRIORITIZE** ≥ 4.0
- **WATCH** 3.2–3.99
- **DROP** < 3.2
- **INSUFFICIENT_EVIDENCE** if `evidence_count` < 5 — caps the verdict regardless of score.

### Step 6 — Deliver the decision brief

Use this structure, max 8 pages:

1. Decision question and recommendation
2. Market grid and why these two cells
3. Alternatives and the gap
4. Price evidence and WTP band
5. ICP draft
6. Channels and first actions
7. Counter-evidence and unknowns
8. 14-day validation plan with pass/fail thresholds

Every factual sentence gets a source URL and date. If a sentence has no source, rewrite it as a hypothesis and label it.

### Step 7 — Validate one channel before outreach

Cold email is not a channel. Pick **one** channel and run a 7-day test:

- 10 effective touches (community answers, directory submissions, email replies only; never initiate email).
- Track replies, conversations, qualified conversations, and hours.
- **Kill** at 20 touches / 0 conversations. **Scale** at 10 touches / ≥1 qualified conversation.
- Produce a channel test card (see `references/channel-reachability.md`).

If the user has no proof assets (sample report, method page, partner kit), build those first. Without them, outreach becomes "cold email 2.0".

## Output contract

**Markdown brief** — sections above, with a "What would change our mind" section.

**CSV scorecard** — columns:

```
id,name,pain,wtp,reach,leverage,gap,risk,evidence_count,score,verdict,notes
```

**Evidence JSONL** — one card per line, schema above.

**Channel test card** — one per channel:

```yaml
channel:
entry_rule:
first_action:
touches:
replies:
conversations:
qualified:
time_hours:
verdict: kill | iterate | scale
next:
```

## Stop rules

Stop and report instead of guessing when:

- fewer than 5 evidence cards for the niche;
- fewer than 3 price anchors;
- only P0 payment signals;
- no channel test has been run, but the user wants to scale outreach;
- the user asks for personal data, private groups, or bypassing access controls;
- the user asks for a legal conclusion;
- the "market size" is the only argument.

Say: *"Insufficient evidence to recommend. Here is what to collect next."*

## Failure modes to avoid

| Failure | Symptom | Fix |
|---|---|---|
| Market-size theater | starts with "$X billion TAM" | start with "who pays, when, how much" |
| Quote laundering | "users say..." with no link | require verbatim + URL |
| Single-source trend | one angry post becomes a "trend" | require ≥5 independent sources |
| Price hallucination | a neat $99/$499/$999 ladder with no anchor | anchor to public prices or quote reactions |
| Interest = demand | "they sounded excited" | downgrade to P0 until money/deadline appears |
| Channel blindness | "post on LinkedIn" | name the community, read its rules, contribute first |
| Cold-email fantasy | 500 sends, 0 replies, blames the copy | test 10 compliant touches in one channel; kill or scale |

## Files

- `references/source-map.md` — where to look, what each source proves, access rules.
- `references/pain-taxonomy.md` — four pain layers, severity rubric, examples.
- `references/wtp-signals.md` — 12 payment signals, how to verify, strength.
- `references/channel-reachability.md` — why cold email fails, channel tests, kill/scale rules.
- `templates/icp.md` — ICP card.
- `templates/interview-guide.md` — 20-minute text interview.
- `templates/pain-scorecard.csv` — scoring template.
- `scripts/score.py` — weighted scoring CLI.
- `evals/cases.md`, `evals/rubric.md` — quality bar.
- `examples/sample-output.md` — a filled example.

## Quickstart

Ask the agent:

> Use overseas-demand-mining. Decision question: can we sell a fixed-price white-label accessibility audit (50 pages, 3–5 days) to 5–50 person web agencies in the US/UK/CA/AU at $600–$900 wholesale? Run the source sweep, produce 15 evidence cards, an ICP, a WTP band, and a scorecard.

Expected first output: decision card + source plan, **not** a market-size number. Then run one 7-day channel test before any outreach at scale.
