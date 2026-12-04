# Source Map — where overseas demand signals actually live

> Rule: a source is only as good as what it can **prove**. Match the source to the claim.

## 1. Tier S — money, deadlines, and commitments

These are the strongest because someone already spent money or committed to a date.

| Source | What to search | What it proves | Access / caveats |
|---|---|---|---|
| **SAM.gov** (US federal) | `accessibility audit`, `section 508`, `WCAG`, NAICS code | federal demand, contract size, incumbent | free; some notices need login for full docs |
| **TED — Tenders Electronic Daily** (EU) | `accessibility`, `WCAG`, `audit` | EU public demand, budget, deadlines | free; multilingual |
| **Contracts Finder** (UK) | `accessibility audit`, `digital audit` | UK public demand | free |
| **State / local procurement portals** | `[state] accessibility RFP` | US state/local demand | fragmented; search by state |
| **Company pricing pages** | `pricing`, `partner program`, `white label` | real prices, scope, turnaround, margins | public; archive snapshots with date |
| **Job posts** (LinkedIn, Indeed, company careers) | `accessibility specialist`, `WCAG auditor`, `QA accessibility` | capability gap, salary budget, seniority | public; do not scrape personal profiles |
| **Earnings calls / investor decks** | `accessibility`, `compliance`, `audit costs` | budget priorities at scale | public filings |
| **Regulatory fines / settlements** | DOJ, state AGs, EU authorities | legal risk, industry targets | official sources only |
| **Contract awards** | `award notice`, `vendor name` | who is already being paid | public procurement sites |

**Use for**: market size from the bottom up, price anchors, trigger events, incumbent weaknesses.

**Do not use for**: buyer feelings, internal pain, switching intent.

## 2. Tier A — first-hand pain and switching intent

| Source | Best subreddits / sections | Query patterns | What it proves |
|---|---|---|---|
| **Reddit** | r/agency, r/webdev, r/SEO, r/accessibility, r/WordPress, r/Shopify, r/msp, r/smallbusiness, r/Entrepreneur, r/SaaS | `"white label" [service]`, `"client asked" WCAG`, `"[competitor]" alternative`, `"any recommendations" [service]` | pain, alternatives, switching |
| **Hacker News** | `hn.algolia.com` | `accessibility audit`, `WCAG`, `white label`, `compliance` | technical buyer pain |
| **IndieHackers** | product / growth sections | `agency`, `white label`, `compliance` | small founder pain |
| **G2** | competitor pages, 1–3 star reviews | `[competitor] reviews`, `switch`, `implementation` | product gaps, switching reasons |
| **Capterra** | same | same | SMB voice |
| **Trustpilot** | service providers | `delivery`, `support`, `refund` | service failures |
| **App Store** | widget/accessibility apps | 1–3 star reviews | end-user complaints |
| **Chrome Web Store** | accessibility widgets | 1–3 star reviews | breakage, site speed, complaints |
| **Discord / Slack communities** | agency, Shopify, WordPress, a11y | read pinned rules first | real-time pain, peer recommendations |
| **YouTube comments** | tutorial and review videos | `doesn't work`, `alternative`, `price` | practitioner reactions |

**Use for**: pain language, current alternatives, objections, switching intent.

**Do not use for**: market size, budget, purchase authority.

## 3. Tier B — context only

- Industry reports (Gartner, Forrester, Statista, IBISWorld)
- Trade association reports
- News articles
- Newsletters
- Vendor blogs

**Use for**: generating search terms, understanding terminology, spotting macro trends.

**Do not use for**: specific prices, demand claims, or "X% of companies are buying" without the original methodology.

## 4. Tier C — never cite as evidence

- AI-generated summaries
- "According to reports..." with no link
- Second-hand retellings of a Reddit post
- Screenshots without URL
- Vendor claims about their own market size

**Use for**: leads to chase, nothing else.

## 5. Query patterns that work

### Demand exists

```
"[service]" "looking for" site:reddit.com
"[service]" "any recommendations" site:reddit.com
"who do you use for [service]"
"need a [service] vendor"
"[service]" "white label" agency
```

### Switching

```
"[competitor]" alternative
"switching from [competitor]"
"[competitor]" "not worth it"
"[competitor]" refund
"[competitor]" "support is terrible"
"[competitor]" "too expensive"
```

### Money

```
"[service]" pricing
"[service]" cost per page
"[service]" retainer
"[service]" RFP
"[service]" contract award
"[role]" salary [city]
```

### Deadline

```
"[regulation]" deadline [year]
"[regulation]" compliance date
"[standard]" "by [date]"
site:gov.uk "[service]"
site:sam.gov "[service]"
```

### Alternatives

```
"[service]" DIY
"[service]" axe lighthouse
"[service]" "we do it in-house"
"[service]" freelancer
"[service]" template
```

## 6. Source quality checklist

Before a card enters the evidence base:

- [ ] URL resolves (or archived snapshot exists)
- [ ] Publication date is visible
- [ ] Quote is verbatim, not paraphrased
- [ ] Author context is known (role, company size, market)
- [ ] It is first-hand, not a retelling
- [ ] It is not a vendor's own marketing claim
- [ ] It does not contain personal data
- [ ] It is not older than 24 months for pricing/regulation claims

## 7. Refresh cadence

| Source type | Refresh | Why |
|---|---|---|
| Pricing pages | monthly | competitors change packaging |
| Regulations / deadlines | quarterly | deadlines get extended (see ADA Title II, 2026) |
| Community sentiment | monthly | trends move |
| Procurement notices | weekly | windows close fast |
| Job posts | monthly | hiring signals shift |

## 8. Ethics and access

- Read and follow each community's rules. Contribute before promoting.
- Never scrape private profiles, emails, or paid communities.
- Never bypass logins, paywalls, CAPTCHAs, or robots.txt.
- Do not quote a person's name or employer without a public source.
- Do not present a single angry post as a trend.
- When in doubt, ask the community moderator or use the platform's official API.
