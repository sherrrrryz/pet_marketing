---
title: Booking Funnel Benchmarks
domain: marketing
type: booking-funnel
angle: benchmarks
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [./metrics.md, ./funnel-map-and-leak-audit.md, ./revenue-impact.md, ./examples.md, ../marketing-analytics-attribution/kpi-dashboard.md, ../customer-lifetime-value-unit-economics/worked-models.md, ../../02-pet-grooming/, ../../03-pet-marketing/]
sourcing: web-researched
last_updated: 2026-12-24
---

# Booking Funnel Benchmarks

**Read this first.** Almost no independent research exists on grooming booking funnels. The numbers below come from (a) software and telecom vendors describing their own customers, (b) consumer surveys, and (c) healthcare appointment research. Each row says which. Use them to judge whether you have a problem, then replace them with your own trailing three-month averages ([metrics.md](./metrics.md)).

## Inquiry and contact

| Metric | Benchmark | Source and caveat |
|---|---|---|
| Small-business calls not answered live | 47% | [Quo](https://www.quo.com/blog/business-call-answer-rate/): 38.9M calls, Aug-Oct 2026, one vendor's customers |
| Calls answered by a person, businesses using call tracking | 56% | [Invoca 2026](https://www.invoca.com/reports/the-invoca-lead-conversion-benchmarks-report-2026): ~70M conversations, mostly larger firms |
| Missed callers who leave a voicemail | 15% (call data); 42% (self-reported) | [Quo](https://www.quo.com/blog/business-call-answer-rate/); [CallRail survey, n=1,000, 2025](https://www.callrail.com/blog/missed-calls-cost-businesses-more-than-ever). Surveys overstate |
| Missed callers who try again | 18% of first-time callers, 27% of returning | [Quo](https://www.quo.com/blog/business-call-answer-rate/) |
| Businesses that return a missed call | 31% | [Quo](https://www.quo.com/blog/business-call-answer-rate/) |
| Consumers who say they have abandoned a business after an unanswered call | 78% | [CallRail](https://www.callrail.com/blog/missed-calls-cost-businesses-more-than-ever) |
| Consumers who immediately call another business | 21% | [CallRail](https://www.callrail.com/blog/missed-calls-cost-businesses-more-than-ever) |
| Callers who hang up after 1-2 minutes on hold | 41% | [CallRail](https://www.callrail.com/blog/missed-calls-cost-businesses-more-than-ever) |
| Answered calls that are qualified leads; share converting on the call | 38%; 42% | [Invoca 2026](https://www.invoca.com/reports/the-invoca-lead-conversion-benchmarks-report-2026), cross-industry |
| Odds of reaching a web lead, called in 5 vs 30 minutes | ~100x | [InsideSales.com with an MIT researcher, 2007](https://www.mortech.com/hs-fs/hub/25649/file-13535879-pdf/docs/mit_study.pdf): six companies, 15,000+ web leads. Vendor study; it "did not address close ratios" |
| Odds of qualifying a web lead, 5 vs 30 minutes | ~21x | Same study |
| Average first response to a web lead | 42 hours | Oldroyd et al., HBR 2011 ([record](https://scholarsarchive.byu.edu/facpub/9711)); article is gated, figure from secondary summaries |
| Qualification odds, contact within 1 hour vs the next hour | ~7x | Same article, same caveat |

## Online booking

| Metric | Benchmark | Source and caveat |
|---|---|---|
| Appointments booked while the business is closed | 46% (salons, 2019); 42-48% (medical) | [Phorest data from 5,000+ salons, via Salon Today](https://www.salontoday.com/603348/data-confirms-demand-for-online-booking); [Zocdoc](https://thescript.zocdoc.com/why-not-offering-after-hours-booking-is-driving-away-patients/). Other platforms report 32-52% ([comparison](../../08-industry-data/technology-and-software-benchmarks/after-hours-booking-datasets.md)) |
| No-show rate, online vs offline bookings | 3.21% vs 6.49% | Phorest help article that [no longer opens](https://support.phorest.com/hc/en-us/articles/360016298679-Overview-of-Online-Booking); figures survive only in search results. No sample, date or method, and Phorest itself credits the card taken online. **Do not plan on it** |
| Average form fields in an e-commerce checkout | 11.3 (2024) | [Baymard](https://baymard.com/blog/checkout-flow-average-form-fields); proxy only |
| Shoppers abandoning because checkout was too long/complicated | 17% | [Baymard](https://baymard.com/blog/checkout-flow-average-form-fields); proxy only |
| Booking-page start → completed booking | 40-60% target | Unsourced estimate; measure your own |

## No-shows and cancellations

| Metric | Benchmark | Source and caveat |
|---|---|---|
| **Grooming no-show rate** | **None published. Measure yours** | "8-15% without systems, under 5% with" is a vendor's estimate, no data shown ([MoeGo](https://www.moego.pet/blog/reduce-no-shows-pet-grooming)). Its three example shops imply about 3.5-6% (my arithmetic at 26 days a month) |
| No-shows at hair, nail and barber businesses | 1-4% (2025) | [Zenoti](https://www.zenoti.com/thecheckin/no-show-revenue-calculator) platform data; late cancels not included |
| Hair/beauty salons: appointments cancelled or no-showed | ~1 in 10 | [Kitomba](https://www.kitomba.com/blog/deposits-vs-cancellation-fees-salons/): vendor data |
| Service businesses generally | 10-15% | [Booksy](https://biz.booksy.com/en-us/blog/no-show-policy-tips): vendor statement, no data shown |
| Grooming average ticket in vendor examples | ~$93 (salon), ~$97 (multi-location), ~$159 (mobile) | [MoeGo](https://www.moego.pet/blog/reduce-no-shows-pet-grooming) illustrative scenarios |

## Effect sizes of interventions

| Intervention | Effect | Source and caveat |
|---|---|---|
| Automated reminders (SMS/voice) | −29% non-attendance, relative | [Hasvold & Wootton 2011](https://pmc.ncbi.nlm.nih.gov/articles/PMC3188816/): 29 healthcare studies |
| Manual phone reminders | −39% relative | Same review |
| Reminder timing (day before vs week before) | No clear difference | Same review |
| Text reminders vs none | Attendance 78.6% vs 67.8% (RR 1.14, CI 1.03-1.26) | [Cochrane 2013](https://doi.org/10.1002/14651858.cd007458.pub3): 7 randomized trials, 5,841 patients |
| Text vs phone reminder | No real difference (RR 0.99, CI 0.95-1.02) | Same; 3 trials, 2,509 patients |
| Text notifications vs none | No-shows 15% vs 21% (RR 0.75) | [BMJ Open 2016](https://bmjopen.bmj.com/content/6/10/e012116.full), abstract: 21 studies pooled |
| SMS reminders, pooled RCTs | Odds of attending ×1.62 (1.35-1.94) | [Springer 2016 meta-analysis](https://link.springer.com/10.1007/s10916-016-0452-2), 13 trials |
| Two reminders vs one | Missed 4.4% (3 days + 1 day) vs 5.8% and 5.3% | [Kaiser Permanente trial, 2018](https://www.ajmc.com/view/optimizing-number-and-timing-of-appointment-reminders-a-randomized-trial), 54,066 patients |
| Wording that stresses the cost to others | No-shows 14.2% vs 21.1% for the standard text | [Berliner Senderey et al. 2020](https://doi.org/10.1371/journal.pone.0234817): 161,587 patients, 14 hospitals, Israel |
| A fine for not attending | **No effect**: about 4% missed either way | [Danish trial, 2018](https://pmc.ncbi.nlm.nih.gov/articles/PMC5988103), 6,746 hospital appointments, €34 fine, abstract read |
| 100% deposits vs none (salons) | −29% cancellations + no-shows | [Kitomba](https://www.kitomba.com/blog/deposits-vs-cancellation-fees-salons/): vendor, no sample or method; not a controlled comparison |
| Cancellation fee with card on file | 20% fewer cancellations | [Booksy](https://biz.booksy.com/en-us/features/no-show-protection): average usage data, "results will vary" |
| "A few simple booking policies" plus software | up to −40% no-shows | [Gingr](https://www.gingrapp.com/blog/reduce-no-shows-with-these-simple-pet-care-booking-policies): marketing claim, no method |
| Automated waitlist: offered slots filled | 38.8%, high performers only | [JMIR 2026](https://www.jmir.org/2026/1/e90091), abstract: US health systems |
| Missed-appointment rate, waitlist-booked vs all | 3.1% vs 6.6% | Same study |

## Deposit norms

| Item | Norm | Source |
|---|---|---|
| Pet-care deposit | ~20-25% of service price | [DaySmart Pet](https://www.daysmart.com/pet/blog/the-benefits-of-using-deposits-at-your-pet-care-business/) |
| Hair appointment deposit | ~50% | [Vagaro](https://www.vagaro.com/learn/deposits-for-hair-appointment-service) |

## Price and frequency anchors for dollar math

| Item | Figure | Source |
|---|---|---|
| Advertised full groom, median | Small $65.50, large $95 | [Groomer Locator, Dec 2026](https://groomerlocator.com/prices/) |
| Average US dog grooming price | $85 | [Bark, 2025](https://www.bark.com/en/us/pet-grooming/dog-grooming-price-guide-us): estimate, no method stated |
| Marketplace quotes (pros' estimates, not actual tickets) | $95-$160 | [Thumbtack](https://thumbtack.com/p/dog-grooming-prices) |
| Repeat cycle | 4-8 weeks | [MoeGo](https://www.moego.pet/blog/reduce-no-shows-pet-grooming) |

Worked examples in this folder use an $85 ticket and the [standard assumptions](../../05-lead-conversion/general/funnel-metrics-and-benchmarks/standard-assumptions.md) unless stated: a kept new client brings $365.50 in year one, a booked one about $322, and the owner keeps about 42% with commission groomers.

## Working targets for a small grooming business

These are judgment-based targets (unsourced):

| Metric | Minimum | Good | Excellent |
|---|---|---|---|
| Calls answered live in open hours | 60% | 85% | 95% |
| Missed calls responded to within 5 min | 50% | 80% | 100% (automated) |
| Median first reply, text/DM, open hours | 60 min | 15 min | 5 min |
| New inquiries → booked | 40% | 60% | 75% |
| Lost slots (no-show + late cancel), all clients | 10% | 5% | 3% |
| Lost slots, new clients | 15% | 8% | 5% |
| Appointments confirmed by reply | 60% | 80% | 90% |
| Cancelled slots refilled | 20% | 40% | 60% |
| Share of bookings made online | 20% | 40% | 60% |

## How a groomer makes money with this

- Compare your audit numbers with the first three tables; then rank what you find by dollars, because there is no true industry average to beat.
- Use the effect-size table to estimate the payoff before acting: your own lost-slot rate × relative reduction × monthly appointments × ticket × your share after groomer pay ([revenue-impact.md](./revenue-impact.md)).
- Do not quote vendor numbers as guarantees to yourself or staff; set a 90-day target one column to the right of where you are in the working-targets table.
- Record your own numbers monthly. After three months your shop's history is a better benchmark than anything here.
