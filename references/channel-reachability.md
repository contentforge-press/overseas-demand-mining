# Channel Reachability — test before you scale

> Cold email is not a channel. It is a lottery with a domain-reputation bill.

## Why cold email fails for agency buyers

- A new domain has no sending reputation; most messages land in spam.
- Agency owners receive dozens of "we help agencies" pitches per day.
- There is no shared context, no proof, and no signal that they are buying now.
- A mass send burns the domain for the few targets that might have replied.

Do not initiate email. Use email only to reply after an **inbound signal** (the buyer contacted you, replied in a community, requested a sample, or was introduced). Never as a channel.

## Channel portfolio

| Priority | Channel | Why it works | Time to signal |
|---|---|---|---|
| 1 | Community contribution (Reddit, IndieHackers, Slack, Discord) | Buyers are already asking; value first builds trust | 1–4 weeks |
| 2 | Search content (method page, sample report) | Captures existing intent | 1–3 months |
| 3 | Complementary partners (web design, hosting, SEO, plugins) | They have clients, lack delivery capacity | 2–6 weeks |
| 4 | Directories and listings | Passive leads, borrowed trust | 2–8 weeks |
| 5 | Referrals (freelancers, consultants) | Overflow work, warm handoff | 2–6 weeks |
| 6 | LinkedIn content + thoughtful comments | Decision-makers are there; slow compounding | 4–8 weeks |
| 7 | Email replies only (never initiate) | High reply rate, protects domain | immediate |
| — | Cold mass email | Deliverability + trust problem | **do not use** |

## What counts as a touch

A touch is a compliant action that gives the buyer a chance to see you and respond.

| Action | Counts? | Note |
|---|---|---|
| Thoughtful answer in a community | yes | profile/signature makes you findable |
| Hard ad in a community | no | removed or banned; negative |
| Reply to an inbound email | yes | the buyer contacted you first |
| Proactive one-to-one email | no | project rule: zero active email |
| 500-email blast | no | spam; damages domain |
| Approved directory listing | yes (passive) | long-lived |
| Partner referral | yes | their client sees you |
| LinkedIn like | no | no information |
| LinkedIn comment + follow-up DM | yes | context exists |

## Reachability test: 7 days / 10 touches

For each channel, write a test card:

```yaml
channel: r/agency
entry_rule: read rules; account age; resource posts only on allowed days; no DM pitch
first_action: answer 10 real accessibility/audit questions over 5 days
touches: 10
window: 7 days
metrics:
  delivered: 10
  replies: 0
  conversations: 0
  qualified: 0
  time_hours: 3
verdict: kill | iterate | scale
next: change angle / change subreddit / drop
```

### Metrics

| Metric | Definition | Target |
|---|---|---|
| Effective touches | compliant, visible, response-possible actions | 10 per channel per week |
| Replies | public or private response | ≥2 |
| Conversations | at least 2 back-and-forth messages | ≥1 |
| Qualified conversations | has a client, a need, and willingness to continue | ≥1 per 20 touches |
| Cost per conversation | hours / qualified conversations | as low as possible |

### Kill / scale rules

- **Kill**: 20 effective touches, 0 conversations → stop or change angle.
- **Iterate**: replies but no conversations → change opener, target, or value proposition; run 10 more.
- **Scale**: 10 touches produce ≥1 qualified conversation → expand to 30, document the script, copy to similar channels.
- **Never**: double the volume when the data is bad. That is accelerated failure.

## Channel playbooks

### Communities

1. Pick 3: r/agency, r/webdev, IndieHackers (or one Slack/Discord).
2. Read the rules; write an allow/forbid list.
3. Answer 2 real questions per day for a week; no links, no pitch.
4. Watch who asks about audits, WCAG, client requests, recommendations.
5. Post one resource (method + sample) only where and when allowed.
6. Move to DM only when they ask.

Opening line:

> I've been doing WCAG audits for agencies and wrote up the method plus a sample report. Happy to share if useful — no pitch.

### Search content

Five pages first:

```
white label accessibility audit
accessibility audit for agencies
WCAG audit sample report
shopify accessibility audit
section 508 audit vendor
```

Pages: method, sample report, pricing, widget-vs-manual comparison, FAQ.

30-day metrics: 5 pages indexed, impressions, clicks, ≥1 demo request.

### Complementary partners

Targets: WordPress maintenance/hosting agencies, Shopify agencies, SEO agencies, independent accessibility consultants, CMS/plugin vendors.

Message:

> Do your clients ever ask about accessibility? We run white-label audits, 3–5 days, under your brand, and we never contact your client. 20–30% revenue share or a fixed wholesale price. Want to see a sample?

Metrics: 20 partners → ≥2 sample requests → ≥1 pilot.

### Directories

Clutch, DesignRush, GoodFirms, white-label directories, accessibility service lists, Shopify/WordPress ecosystem directories.

Rules: check listing requirements, free first, no fake reviews, state "white-label only".

### Referrals

10 independent consultants/freelancers:

> If you have audit work you can't take, send it over. White-label delivery, you keep the client, fixed revenue share.

Metrics: 10 touches → 2 backups → 1 referral.

### LinkedIn

- 3 posts per week: sample excerpts, method breakdowns, common mistakes.
- 10 thoughtful comments per day on agency owners' posts; no pitch.
- Connection requests with a specific reason, not a template.
- DM only after a reply.

### Email replies only

Only after the buyer contacts you first: community reply, sample request, pricing question, partner intro. Never initiate.

Three lines:

1. Context: you mentioned X in Y.
2. Value: we do Z, 3–5 days, under your brand.
3. Small ask: want the 8-page sample? No reply needed.

## Zero-asset launch order

Build proof before outreach:

1. Sample report (8 pages, marked SAMPLE).
2. Method page (what you test, what you don't).
3. Checklist (low-cost value).
4. Partner kit (offer + price + terms + sample).
5. Profiles and directory listings.
6. Channel tests.

Without 1–4, do not start 5–6. Otherwise it is "cold email 2.0".

## Output contract

Produce a **channel test card** per channel and a one-page reachability report:

```yaml
channel:
entry_rule:
first_action:
touches:
replies:
conversations:
qualified:
time_hours:
verdict:
next:
```

## Compliance

- Read and follow community rules; ask a moderator when unsure.
- No mass sends, purchased lists, fake identities, or engagement farming.
- No personal data collection.
- No "guaranteed compliance / guaranteed ranking / guaranteed revenue" claims.
- Do not poach in a competitor's thread or run negative comparisons.
