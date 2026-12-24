---
title: Revenue impact and metrics — what multi-location AI is worth for a 5-salon chain
domain: ai
type: ai-multi-location-and-franchise-ops
angle: revenue-impact
applies_to: [multi-location]
revenue_lever: capacity
related: [_overview.md, location-benchmarking.md, centralized-ai-contact-center.md, local-pages-at-scale.md, tools-and-vendors.md, ../../cost-and-roi/_overview.md, ../ai-receptionist-and-phone/measuring-recovered-revenue.md, ../../../02-pet-grooming/unit-economics/levers-ranked-by-profit-impact.md, ../../../02-pet-grooming/unit-economics/break-even-and-contribution-margin.md, ../../../05-lead-conversion/general/funnel-metrics-and-benchmarks/_overview.md, ../../../01-marketing/customer-lifetime-value-unit-economics/_overview.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Revenue impact and metrics

This file merges the `revenue-impact`, `metrics` and `numbers-and-benchmarks` angles. It adds up the worked examples from the rest of the folder into one model, states plainly where the money is and is not, and lists the numbers to track. Nearly every input is an assumption; the few sourced figures are vendor-reported. Replace them with your own before deciding anything.

## The chain

Five salons, each 18 dogs a day at $80, $34 contribution per dog, 300 days: 27,000 visits, $2,160,000 revenue, $918,000 contribution before fixed costs (rent, managers, owner pay). Baselines from [../../../02-pet-grooming/unit-economics/_overview.md](../../../02-pet-grooming/unit-economics/_overview.md).

## Four levers, three cases

| Lever | Low | Base | High | What separates the cases |
|---|---|---|---|---|
| Benchmarking: closing visible gaps ([location-benchmarking.md](location-benchmarking.md)) | $3,000 | $6,000 | $12,000 | Share of the $12,000 identified gap actually closed: 25%, 50%, 100% |
| Local pages and profiles ([local-pages-at-scale.md](local-pages-at-scale.md)) | $8,200 | $16,300 | $24,500 | Extra new clients per location per month: 1, 2, 3, each worth $136 in year one |
| Central phone agent ([centralized-ai-contact-center.md](centralized-ai-contact-center.md)) | $13,900 | $27,800 | $55,500 | High = 20% missed calls, capacity for every recovered booking, and nobody who would have rung back anyway. Base = half of that for any one of these reasons. Low = halved again |
| Brand governance ([brand-governance.md](brand-governance.md)) | $0 | $0 | $0 | Avoided cost and saved editing time; not counted |
| **Gross contribution gain** | **$25,100** | **$50,100** | **$92,000** | |

All figures annual contribution, rounded, unsourced estimates built on the stated assumptions. All of it needs open slots. A new client who finds a page and then calls is counted under pages, not again under the phone agent.

## Costs

| Item | Annual | Note |
|---|---|---|
| Assistant team plan, 6 users | $2,000 | planning figure (unverified — check vendor site) |
| Automation platform | $500 | planning figure |
| Owner / ops lead time: 3 h a week x 50 weeks at $40/h | $6,000 | your hourly value may differ |
| **Subtotal without phone agent** | **$8,500** | |
| Multi-location voice agent | $24,000 | midpoint of an $18,000-30,000 planning range (unverified) |
| **Total with phone agent** | **$32,500** | |

## Net result

| | Low | Base | High |
|---|---|---|---|
| Without phone agent (benchmarking + pages) | +$2,700 | +$13,800 | +$28,000 |
| With phone agent (all levers) | -$7,400 | +$17,600 | +$59,500 |
| Phone agent on its own (gain minus $24,000) | -$10,100 | +$3,800 | +$31,500 |

What this says, plainly:

1. **The cheap levers carry a low risk and a modest return.** Base case $13,800 is 1.5% of the chain's $918,000 contribution. Useful, and it compounds because retained clients and fixed habits persist, but it is not a transformation.
2. **The phone agent is a bet on two measurable facts**: your real missed-call rate and your open capacity. At the base case it barely pays. At a 20% miss rate with open tables it is the largest lever. At a 10% miss rate with full books it loses about $10,000 a year. Measure both before signing. This is why [playbook.md](playbook.md) puts two weeks of call counting first.
3. **Governance earns nothing on this sheet** and is still worth doing, as inexpensive protection against a rare expensive event.

Compare with non-AI levers before spending. A $3 price increase across 27,000 visits is $81,000 of revenue, about $38,000 after commission, payroll burden and card fees, with no software at all, less whatever attrition it causes. Levers ranked by profit impact: [../../../02-pet-grooming/unit-economics/levers-ranked-by-profit-impact.md](../../../02-pet-grooming/unit-economics/levers-ranked-by-profit-impact.md). AI for chains is a second-order lever after pricing, staffing and no-show policy.

## Scaling the model to other sizes

| Chain | Benchmarking + pages, base, net of ~$8,500 fixed-ish cost | Phone agent verdict |
|---|---|---|
| 2 salons | (2/5 x $22,300) - about $5,000 of cost and time = about +$3,900 | Per-location AI receptionist only if answer rate is poor; see [../ai-receptionist-and-phone/missed-call-economics.md](../ai-receptionist-and-phone/missed-call-economics.md) |
| 3 salons | (3/5 x $22,300) - $6,000 = about +$7,400 | Same |
| 5 salons | +$13,800 | Marginal at base; test |
| 10 salons | (2 x $22,300) - $12,000 = about +$32,600 | Cross-location overflow becomes valuable: more shops, more chance one has an opening nearby |
| Mobile fleet, 5 vans | Use $109 contribution per dog and 5 dogs a day per van. Each recovered booking is worth 3.2x a salon booking, but vans are usually full; value is in route density, not volume | Text-back usually beats voice for mobile; [../ai-receptionist-and-phone/voice-vs-text-back.md](../ai-receptionist-and-phone/voice-vs-text-back.md) |

For 2 to 5 shops on small per-shop AI plans, and for the cost of a central person, see [central person cost](central-person-cost.md).

Cost does not scale linearly: the owner's weekly hour and the brand file are the same at 3 shops or 10. That is why the per-location return improves with size and why 2-location owners should do only the near-free parts.

## Reference numbers found in research

Use as context, not as targets. All are vendor-reported or trade-press figures from other industries.

| Figure | Value | Source and caveat |
|---|---|---|
| Calls missed at peak, hair salon franchisees | 18-25% | [CallSphere](https://callsphere.ai/blog/vw6a-salon-franchise-voice-ai-sport-clips-great-clips-2026), vendor blog, no method given |
| Missed calls converted to bookings by an AI agent | 33% | [Zenoti case study](https://www.zenoti.com/resources/buff-wax-spot), one wax/detailing business, vendor-reported |
| AI agent conversion rate, same case | 47% over 30 days | Same source; "conversion" not defined in the summary |
| Voice agent containment across a waxing franchise | 56% | [PolyAI](https://poly.ai/blog/hello-sugar-partners-with-polyai-to-automate-voice-calls), vendor announcement |
| Franchisors using AI in franchise development | 58% | [Franchising.com](https://www.franchising.com/articles/20260811_how_franchises_are_using_ai.html), survey of franchisors; about selling franchises, not unit operations |
| Franchise technology fee, one pet brand | $675/month | [1851 Franchise](https://1851franchise.com/scenthound-franchise-costs-fees-profit-and-data-2730438) summary of Scenthound's 2026 FDD |

No pet-grooming-chain benchmark for any of these was found. Grooming funnel figures from non-AI sources are in [../../../05-lead-conversion/pet-industry-specifics/grooming-funnel-benchmarks/_overview.md](../../../05-lead-conversion/pet-industry-specifics/grooming-funnel-benchmarks/_overview.md).

## Metrics to track

Track per location, 4-week rolling, reviewed weekly.

### Outcome metrics (did money move)

| Metric | Formula | Starting target |
|---|---|---|
| Best-to-worst spread, add-on attach | best location % minus worst % | Narrow by a third in 90 days |
| Best-to-worst spread, rebook rate | same | Narrow by a third in 90 days |
| Recovered bookings | bookings made by the agent on calls that would have gone unanswered (after-hours + overflow) | Count; multiply by $34 |
| Cross-location bookings | new clients booked at a location other than the one they called | Count; each is one that would likely have been lost |
| New clients by source by location | first visits tagged website / Google profile / phone / referral | Pages should lift the first two |
| Net contribution from programme | recovered and added contribution minus tool and time cost | At least 3x tool cost by day 90 |

### Process metrics (is the system healthy)

| Metric | Target | Why |
|---|---|---|
| Call answer rate (human + agent) | 95%+ | The reason the agent exists |
| Agent containment | 35-50% for grooming (my planning range) | Much higher may mean callers are giving up, not being served |
| Transfer-then-abandon rate | Under 10% of transfers | Transfers that reach nobody are worse than voicemail |
| Wrong-location or wrong-price incidents | 0 per month | One is a knowledge-sheet failure; fix same day |
| Knowledge-sheet freshness | Every location confirmed within 30 days | Stale facts cause most agent errors |
| Brand-check violations per location | Falling month over month | Shows the brand file is being used |
| Location pages with 10+ fields filled | 100% | Uniqueness gate |
| Scorecard shipped on Monday | 100% of weeks | The routine is the product |

### Guardrail metrics (did we break something)

| Metric | Watch for |
|---|---|
| Google rating and review count per location | Drop after agent goes live |
| Complaints mentioning "robot", "AI", "couldn't reach a person" | More than 1-2 a month per location |
| Existing-client retention at pilot shops | Any decline vs non-pilot shops |
| Opt-outs from texts | Spike after a central campaign |
| Groomer turnover at benchmarked locations | Scorecards used as a stick |

## How to attribute honestly

- Keep one or two locations as late adopters for the first 60 days. Their trend is your control.
- Count recovered bookings only from calls that hit the agent after 3 unanswered rings or after hours. Bookings the agent took that staff would have answered are convenience, not revenue.
- For pages, compare new-client counts by source for 90 days before and after, per location, and note seasonality: spring and pre-holiday weeks run high regardless.
- Subtract cannibalization. A cross-location booking for an existing client is a transfer, not a gain.

General ROI method: [../../cost-and-roi/_overview.md](../../cost-and-roi/_overview.md).

## When not to spend

- All locations booked 2+ weeks out with a waitlist: more demand capture has no value. Spend on hiring and pricing.
- Locations on different software: integrate first.
- No one owns the weekly review: stop at the brand file.
- Two locations and a good front desk: the scorecard and brand file only.
- Franchisee without franchisor permission to add tools.

## How a groomer makes money with this

1. Put your own numbers into the four-lever table: your visits, your contribution per dog, your measured missed-call rate, your open slots per week.
2. Do the two near-free levers first. Base case for 5 salons is about $13,800 a year net; expect proportionally less with fewer shops.
3. Decide on a phone agent only after two weeks of call counting. Above roughly 15% missed with open capacity, pilot. Below 10% or with full books, do not.
4. Track the six outcome metrics weekly and the guardrails monthly. Hold a control location for 60 days.
5. Re-run the model at day 90 with actuals and apply the [keep-or-cancel rule](../../adoption-roadmap/metrics.md): keep at 3x its cost, one 30-day fix at 1-3x, cancel below 1x.
6. Before any of it, check that a simple price increase or deposit policy would not earn more for less effort.
