# Willingness-to-Pay Signals — 12 things that separate interest from money

> Rule: "interested" is not a signal. Money already spent, budget already allocated, or a deadline already fixed is.

## 1. The 12 signals

| # | Signal | What it looks like | Where to find it | Strength |
|---|---|---|---|---|
| 1 | **Paying for a substitute** | subscription, audit invoice, consultant retainer | pricing pages, reviews, interviews | P3 |
| 2 | **Hiring for the capability** | job post for the exact skill | LinkedIn, Indeed, careers page | P3 |
| 3 | **Outsourcing today** | freelancer, white-label vendor, agency partner | vendor pages, case studies, job posts | P3 |
| 4 | **Budget line in procurement** | RFP with a stated budget or contract value | SAM.gov, TED, Contracts Finder | P3 |
| 5 | **Hard deadline** | regulation, client launch, bid submission, renewal | official sources, procurement docs | P3 |
| 6 | **Renewal / rebid cycle** | contract expiring, annual review | procurement awards, interviews | P2 |
| 7 | **Client is demanding it** | agency's client asks for a report/questionnaire | Reddit, interviews, sales calls | P2 |
| 8 | **Switching from incumbent** | "we're leaving X", "looking for an alternative" | G2/Capterra reviews, Reddit | P2 |
| 9 | **Asking for a quote** | "how much for...", "send pricing" | DMs, email replies, forms | P2 |
| 10 | **Asking about turnaround / SLA** | "can you do it by Friday?", "what's the lead time?" | conversations | P2 |
| 11 | **Paying for an adjacent service** | buys SEO audits, design, QA, compliance | invoices, vendor lists | P1 |
| 12 | **Accepting a paid pilot** | agrees to a small paid test | conversation | P1 |

## 2. Strength definitions

| Level | Definition | What you can conclude |
|---|---|---|
| **P3** | Money already spent + budget + deadline | A real market; price and scope can be tested now |
| **P2** | Money already spent, or a named budget, or a live switch | Likely buyer; needs one more proof |
| **P1** | Actively looking, with a cost signal | Warm lead; do not build a product on this alone |
| **P0** | Interest, praise, "sounds cool" | Nothing. Follow up, do not forecast. |

**Entry threshold for productization**: ≥2 P1 with at least 1 P2, or 1 P3.

## 3. How to verify without a sales call

Text-only, no phone:

1. **Ask about the last purchase**: "When did you last pay for something like this, and what did it cost?"
2. **Ask for the comparison**: "What else did you compare it to?"
3. **Ask about the trigger**: "What made you look at this now?"
4. **Ask about the approver**: "Who signs off on this kind of spend?"
5. **Offer a small paid step**: "I can do a 10-page sample for $X; want to test it?"
6. **Watch for a date**: "When do you need it by?" A real date is worth more than a compliment.

## 4. False signals

| False signal | Why it misleads | What to do |
|---|---|---|
| "This is exactly what we need" | politeness | ask what they paid last time |
| "Send me more info" | low effort | ask a qualifying question |
| "We have budget next quarter" | no commitment | ask for the budget owner and date |
| "I'd definitely use it" | hypothetical | ask for a paid pilot |
| A large email list | not demand | check engagement and purchase history |
| A big TAM report | not demand | find one buyer who paid |

## 5. Price-reaction questions

Do not ask "what would you pay?" Ask:

- "What did you pay last time?"
- "What's the range you'd expect for this scope?"
- "If I quoted $X, what would you compare it to?"
- "What would make $X feel too cheap / too expensive?"
- "What would you charge your client for this?"

Record the **comparison**, not just the number. The comparison reveals the anchor.

## 6. WTP band output format

```yaml
segment: US 5-50 person web agencies
currency: USD
low: 400        # below this, quality is doubted
target: 600     # expected wholesale price
high: 900       # above this, needs proof / larger scope
resale_low: 1200
resale_high: 2500
margin_at_target: 0.62
anchors:
  - source: competitor pricing page
    url: https://...
    price: 500
    scope: 5 templates
  - source: interview #3
    price: 750
    note: compares to freelancer at $70/hr x 12h
confidence: medium
unknowns:
  - willingness to pay for evidence pack vs audit
  - effect of 2026 ADA deadline extension on urgency
```

**Never output a single price without the anchors and the confidence level.**
