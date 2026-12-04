# Worked Example — White-label accessibility audit for agencies

> **Read this first**: pricing and regulatory facts below are public and dated. The two community cards marked `synthetic: true` are **format placeholders**, not real quotes. Replace them with captured evidence before using this as research.

## 1. Decision card

| Field | Value |
|---|---|
| Decision | Build a white-label accessibility audit offer, or pick another wedge |
| Market | US / UK / CA / AU; web, SEO, and WordPress agencies; 5–50 people |
| Buyer | Agency owner or delivery lead; signer is the owner |
| Deliverable | 50 pages / up to 12 templates; manual + automated; agency-branded PDF + issue tracker |
| Price band | $400–$900 wholesale; $1,500–$1,900 suggested resale; ≥60% gross margin |
| Trigger | Client asks for accessibility evidence before a redesign, renewal, or procurement |
| Deadline | 14 days to validate demand and price |
| Kill criterion | Fewer than 3 agencies confirm they currently buy or would buy within 30 days |

## 2. Recommendation

**PRIORITIZE with medium confidence.** The price anchors are real and the delivery capability already exists. The main risk is not demand — it is differentiation against cheap widget vendors and against white-label providers who already publish partner programs.

## 3. Market grid — top two cells

| Cell | Why | Evidence |
|---|---|---|
| US/UK web agencies (5–50 people) serving healthcare, education, government contractors | Client procurement and renewal questionnaires create deadlines | ADA Title II rule; agency buyer research |
| Shopify/e-commerce agencies in UK/EU | EAA in force since 28 June 2025; merchants need accessibility statements and fixes | European Commission / EAA guidance |

Deprioritized: solo freelancers (price sensitivity), enterprise in-house teams (long sales cycle), pure WordPress theme shops (widget-first mindset).

## 4. Alternatives and the gap

| Alternative | Public price | Turnaround | Weakness |
|---|---|---|---|
| DIY axe / Lighthouse | free | hours | catches only part of the issues; not defensible evidence |
| Platform widget (AccessPro) | $8.99/site/mo monthly; $4.49 annual | immediate | overlay, not an audit; client complaints; no manual evidence |
| Manual audit (HalfAccessible) | $500 quick (5 templates); $2,000 complete (25 templates); $100/hour | days | direct sale; agency must white-label it or resell |
| Freelancer | $40–$80/hour | variable | quality and availability risk; agency still QAs |
| Do nothing | $0 | — | risk shifts to client renewal/procurement |

**Gap**: a fixed-price, 3–5 day, fully agency-branded audit with a procurement-ready evidence pack and no contact with the end client. Most competitors sell either a cheap widget or an open-ended service.

## 5. Evidence cards

```yaml
- id: E-20261204-001
  source_tier: S
  source_url: https://halfaccessible.com/agency-partner-program/
  captured_at: 2026-12-04
  published_at: unknown
  verbatim: "Quote clients from our public packages: the $100 technical hour, the $500 Quick Audit, the $2,000 Complete Audit and the $2,000 Shopify Accessibility Audit, then set your own margin."
  context: White-label partner program for agencies
  pain: Agencies need a resellable audit with a known cost base
  current_alternative: direct audit, freelancer, DIY
  cost_signal: $500–$2,000 per engagement
  emotion: 2
  switch_intent: 1
  pay_signal: P3
  tags: [pricing, white-label, accessibility]
  notes: Confirms a public wholesale price ladder and "set your own margin" model.

- id: E-20261204-002
  source_tier: S
  source_url: https://accesspro.io/pricing/
  captured_at: 2026-12-04
  published_at: unknown
  verbatim: "$8.99 /website / mo ... $4.49 /website / mo ... 25% partner margin ... 40% partner margin"
  context: White-label widget pricing for agencies and resellers
  pain: Cheap compliance coverage creates a price anchor
  current_alternative: widget subscription
  cost_signal: $4.49–$8.99 per site per month
  emotion: 1
  switch_intent: 0
  pay_signal: P2
  tags: [pricing, widget, competitor]
  notes: This is the price floor agencies will compare against; our offer must be positioned as evidence, not coverage.

- id: E-20261204-003
  source_tier: S
  source_url: https://libration.io/en/resources/european-accessibility-act/
  captured_at: 2026-12-04
  published_at: 2026-09-03
  verbatim: "The obligations under the EAA and its national implementations have applied since 28 June 2025."
  context: EU accessibility law explainer
  pain: In-scope EU businesses are already out of compliance
  current_alternative: unknown
  cost_signal: fines and lost contracts
  emotion: 3
  switch_intent: 1
  pay_signal: P2
  tags: [regulation, eu, deadline]
  notes: Hard deadline is already live; no transition for websites.

- id: E-20261204-004
  source_tier: S
  source_url: https://www.govinfo.gov/content/pkg/FR-2026-04-20/html/2026-07663.htm
  captured_at: 2026-12-04
  published_at: 2026-04-20
  verbatim: "This IFR amends paragraph (b)(1) by extending the compliance date for public entities with a total population of 50,000 or more by one year, from April 24, 2026, to April 26, 2027."
  context: DOJ interim final rule on ADA Title II web accessibility
  pain: Deadline urgency moved right by one year in the US public sector
  current_alternative: wait
  cost_signal: delayed budgets
  emotion: 2
  switch_intent: 1
  pay_signal: P1
  tags: [regulation, us, ada]
  notes: Counter-evidence to "deadline panic" selling; shifts the pitch to procurement readiness, not urgency.

- id: E-20261204-005
  source_tier: A
  source_url: https://www.reddit.com/r/agency/comments/example
  captured_at: 2026-12-04
  published_at: 2026-11-21
  verbatim: "[synthetic placeholder — replace with a captured quote]"
  context: 12-person SEO agency, US, client is a healthcare group
  pain: Automated scan score is not accepted as procurement evidence
  current_alternative: axe + manual screenshots
  cost_signal: two-week delay, renewal at risk
  emotion: 4
  switch_intent: 2
  pay_signal: P2
  tags: [accessibility, agency, procurement]
  synthetic: true
  notes: Illustrates the "evidence pack" job; do not cite until replaced.

- id: E-20261204-006
  source_tier: A
  source_url: https://www.reddit.com/r/webdev/comments/example2
  captured_at: 2026-12-04
  published_at: 2026-10-30
  verbatim: "[synthetic placeholder — replace with a captured quote]"
  context: WordPress agency owner, UK, 8 people
  pain: White-label vendor contacted the end client directly
  current_alternative: switched back to freelancer
  cost_signal: lost retainer
  emotion: 5
  switch_intent: 3
  pay_signal: P2
  tags: [white-label, trust, agency]
  synthetic: true
  notes: Illustrates the "client ownership" objection; verify with real threads.
```

## 6. WTP band

```yaml
segment: US/UK/CA/AU web agencies, 5-50 people
currency: USD
low: 400
target: 600
high: 900
resale_low: 1500
resale_high: 1900
margin_at_target: 0.62
anchors:
  - source: HalfAccessible partner page
    price: 500
    scope: quick audit, 5 templates
  - source: HalfAccessible partner page
    price: 2000
    scope: complete audit, 25 templates
  - source: AccessPro pricing
    price: 4.49-8.99
    scope: per site per month, widget
confidence: medium
unknowns:
  - willingness to pay for evidence pack vs audit
  - impact of ADA Title II extension on urgency
  - whether 50 pages maps to 12 templates in buyers' minds
```

## 7. Scorecard

| Dimension | Score | Why |
|---|---:|---|
| Pain intensity | 4.5 | client requests and procurement deadlines; evidence of paid alternatives |
| Payment evidence | 4.5 | public $500/$2,000 ladder; widget subscriptions; partner margins |
| Reachability | 4.0 | named agency directories and communities; 3+ channels |
| Delivery leverage | 4.5 | existing audit capability; AI-assisted evidence assembly |
| Competitive gap | 3.0 | crowded white-label supply; gap is speed + evidence + ownership |
| Risk resilience | 4.0 | EAA live; US deadline extended but litigation remains |
| **Weighted score** | **4.22** | **PRIORITIZE** |

## 8. ICP snapshot

- **Who**: owner or delivery lead at a 5–50 person web/SEO agency in the US, UK, Canada, or Australia.
- **Clients**: healthcare, education, government contractors, Shopify merchants.
- **Trigger**: client asks for an accessibility report before a redesign, renewal, or procurement; or the agency is bidding on a contract with an accessibility clause.
- **Current state**: runs axe/Lighthouse, or buys a widget, or hires a freelancer.
- **Success**: fixed price, 3–5 days, agency-branded, defensible evidence, no direct contact with the end client.
- **Exclusions**: solo freelancers; agencies with an in-house accessibility practice; buyers who only want the cheapest widget.

## 9. Counter-evidence

1. **ADA Title II deadline extension (April 2026)** weakens "the deadline is coming" messaging for US public-sector contractors. Sell readiness, not panic.
2. **Widget price anchor** ($4.49–$8.99/site/month) makes a $600 audit look expensive to uneducated buyers. Lead with the cost of a failed procurement or a client complaint, not with "compliance".
3. **Existing white-label supply** already publishes partner programs. Differentiation must be verifiable: turnaround SLA, evidence format, no client contact, sample report.
4. **Legal risk**: never promise compliance. The deliverable is evidence, not a legal opinion.

## 10. 14-day validation plan

| Day | Action | Pass threshold |
|---|---|---|
| 1 | Build a 100-agency list (US/UK/CA/AU, 5–50 people) | 100 named, with trigger notes |
| 2 | Tear down 10 competitors (price, scope, turnaround, terms) | 10 rows complete |
| 3 | Collect 30 community/review evidence cards | 30 with URL + date |
| 4 | Extract 10 switching reasons from 1–3 star reviews | 10 coded reasons |
| 5 | G1 evidence review | ≥15 cards, ≥3 price anchors |
| 6–8 | 10 text interviews | ≥5 completed, ≥3 price reactions |
| 9 | JTBD + WTP synthesis | 3 jobs, 1 band |
| 10 | Draft offer + sample report outline | 1-page offer, 8-page sample |
| 11 | Build partner kit + 3-email sequence | ready to send |
| 12 | Contact 30 agencies | ≥3 replies, ≥1 pilot conversation |
| 13 | G2 product gate | scope, price, SLA, terms signed off |
| 14 | Retro + memory commit | go / no-go recorded |

## 11. Sources

- HalfAccessible agency partner program: https://halfaccessible.com/agency-partner-program/ (captured 2026-12-04)
- AccessPro pricing: https://accesspro.io/pricing/ (captured 2026-12-04)
- EAA explainer: https://libration.io/en/resources/european-accessibility-act/ (published 2026-09-03)
- DOJ interim final rule: https://www.govinfo.gov/content/pkg/FR-2026-04-20/html/2026-07663.htm (published 2026-04-20)
