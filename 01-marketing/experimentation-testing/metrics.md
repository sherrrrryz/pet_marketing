---
title: Test Metrics — Decision Measures, Guardrails and Program Health
domain: marketing
type: experimentation-testing
angle: metrics
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [mistakes.md, test-log-template.md, ../marketing-analytics-attribution/metrics.md, ../customer-lifetime-value-unit-economics/contribution-margin.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Test Metrics

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## Choosing the decision metric

Pick the measure closest to money that still happens often enough to count. Write one decision metric and one guardrail on every card.

| Touchpoint | Decision metric | Guardrail |
|---|---|---|
| Checkout ask | Kept rebookings per 100 checkouts | Complaints, tips |
| Add-on offer | Add-on dollars per groom | Appointment overrun minutes |
| Win-back | Margin per client assigned | Opt-outs |
| First-visit offer | 120-day contribution per new client | Displaced regulars |
| Reminder | No-show and late-cancel rate | Replies asking to stop |
| Missed-call text-back | Bookings per missed call | Staff time |
| Price change | Weekly contribution | Rebook rate |
| Channel pause | Total new clients per week, all sources | Revenue per open hour |

Weak decision metrics: email opens, likes, impressions, page views. They move without money moving.

## Formulas

- **Rate:** successes / eligible (everyone assigned).
- **Lift in points:** rate B minus rate A. **Relative lift:** points / rate A.
- **Incremental bookings from a holdout:** (treated rate - holdout rate) x number treated.
- **Contribution:** price paid minus direct cost, groomer pay included; see [contribution margin](../customer-lifetime-value-unit-economics/contribution-margin.md).
- **Monthly value of a win:** points of lift x monthly volume x share truly incremental x contribution.
- **Value of the test itself:** what your decision earns now, minus what you would have earned from the choice you would have made without the test. If you would have made the same choice, it is $0 ([revenue-impact.md](revenue-impact.md)).

Holdout example (hypothetical): 400 lapsed clients with written marketing-text consent, 320 of them texted, 38 book (11.9%); 80 held out, 4 book (5%). Incremental = 6.9% x 320 = about 22 bookings. At $33.89 contribution per visit after groomer pay, and with open slots, that is about $745 per send before message cost. The holdout is small: the true figure could be anywhere from about zero (or slightly below) to 38 bookings, so repeat the test before relying on it.

## Which time window

| Metric | Read after |
|---|---|
| Rebook at checkout | Test end, then kept rate after one grooming cycle |
| No-shows | Test end |
| Win-back | 30 days after the last send |
| Second visit | 10 to 12 weeks after the first |
| Price change | 12 to 16 weeks |

## Is the testing habit working?

Review quarterly:

- **Tests finished** (target 1 to 2 per quarter for one location).
- **Finished as planned** (early stops signal poor planning).
- **Wins adopted**, and how many survived the re-check.
- **Dollar value of changed decisions**, using the re-check figure, not the test figure.
- **Waste cancelled:** monthly spend switched off after a holdout or pause test.

## How a groomer makes money with this

- Add "kept" to any booking metric. It costs nothing and stops you paying for phantom wins.
- Convert each result to monthly contribution before deciding; a 5-point lift on 320 checkouts matters, the same lift on 25 new clients may not.
- Put the dollar value of changed decisions on the December review and drop testing on touchpoints that never pay.
