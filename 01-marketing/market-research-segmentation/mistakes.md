---
title: Mistakes and failure modes in market research and segmentation
domain: marketing
type: market-research-segmentation
angle: mistakes
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [local-market-sizing.md, demographic-data-sources.md, customer-surveys-and-interviews.md, customer-segmentation.md, personas-and-jobs-to-be-done.md, site-and-territory-selection.md, ../competitive-analysis/competitor-audit.md, ../experimentation-testing/small-sample-testing.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Mistakes and failure modes

Sixteen errors, grouped by where they occur, each with the cost and the fix.

## Sizing mistakes

**1. Multiplying population by a pet rate.** Ownership rates are per household, not per person. A ZIP of 30,000 people is roughly 11,500-12,500 households (unsourced estimate at about 2.5 people each), not 30,000 prospects. *Fix:* start from ACS household counts.

**2. Using the highest published rate.** APPA reports 53% of households with a dog ([APPA](https://americanpetproducts.org/news/americas-dog-owners-are-becoming-smarter-spenders)); the Census housing survey found 38% ([source and splits](../../08-industry-data/pet-population-and-breeds/census-american-housing-survey-pets.md)). Picking the larger inflates every later number by 39%. *Fix:* base case on Census, by owner and renter; show AVMA's 42.6% as the high case.

**3. Assuming every dog is a grooming customer.** About half of dog owners groom at home (51% in APPA's 2025 data, same release), and short-coated dogs rarely need a paid groom. *Fix:* apply a professional-use rate of 30-40% and run the low case.

**4. No top-down check.** In the worked example in [local-market-sizing.md](local-market-sizing.md), the bottom-up base case came out near $1.4 million while spending data supported about $0.8 to $1.0 million. *Fix:* always compare with APPA or BLS spending per household, and leave the gap visible. Changing an input until the two agree hides the warning.

**5. Treating ZCTAs as ZIP codes, and small-area ACS estimates as exact.** ZCTAs do not map one-to-one to ZIPs ([Census Bureau](https://www.census.gov/programs-surveys/geography/guidance/geo-areas/zctas.html)), and small-area ACS estimates carry margins of error that can be large relative to the estimate ([worked example](demographic-data-sources.md)). *Fix:* check the ZCTA boundary on a map; combine several ZCTAs before reading narrow categories.

**6. Counting competitors from employer statistics or one Google search.** 84% of pet care businesses had no employees in 2017 ([Census Bureau](https://www.census.gov/library/stories/2020/02/spending-on-pet-care-services-doubled-in-last-decade.html)). Home-based and mobile groomers often have no storefront listing. *Fix:* sweep Maps, Facebook, Nextdoor and vet referral lists, and count groomers, not businesses.

**7. Sizing by a radius.** A 5-mile circle ignores rivers, highways and traffic. *Fix:* use drive time, and confirm with your client address map.

## Research mistakes

**8. Asking people what they would do.** "Would you use a mobile groomer?" gets a polite yes. *Fix:* ask what they did last time, and test with deposits or a waitlist.

**9. Asking "how much would you pay?"** People say they would pay about 21% more than they really do, on average across 77 studies (per search summary of [Schmidt and Bijmolt, 2020](https://link.springer.com/article/10.1007/s11747-019-00666-6)). *Fix:* test a real price on real inquiries ([../experimentation-testing/price-testing.md](../experimentation-testing/price-testing.md)).

**10. Surveying only happy regulars.** The clients at pickup love you; the ones who left hold the information. *Fix:* include lapsed and one-time clients in every study, and phone a few non-responders.

**11. Reading precision into 30 responses.** With 30 answers a percentage has a margin of error of about 18 points. *Fix:* treat small surveys as directional ([../experimentation-testing/small-sample-testing.md](../experimentation-testing/small-sample-testing.md)).

**12. Research with no decision attached.** A 25-question survey "to learn about our customers" produces a file nobody opens and trains clients to ignore the next one. *Fix:* write the decision first; five questions.

## Segmentation and persona mistakes

**13. Segmenting by demographics alone.** "Women 35-54 with household income over $100,000" describes buyers of almost everything. It does not tell you which dog, which cadence or which anxiety. *Fix:* segment by coat, cadence and value; use demographics only to find those people geographically.

**14. Invented personas.** A persona written in an afternoon without interviews is a guess with a name. It can steer copy and offers in the wrong direction with false confidence. *Fix:* every line traces to a quote or a number; mark hypotheses as hypotheses.

**15. Segments that change nothing.** Five segments that all receive the same reminders, prices and slots are a reporting exercise. *Fix:* for each segment write one thing you will do differently; if you cannot, merge it.

**16. Chasing the biggest segment instead of the best one.** Short-coat bath dogs may be the largest group locally and the lowest in annual value. *Fix:* rank by annual revenue per client and revenue per groomer hour ([customer-segmentation.md](customer-segmentation.md), [frameworks.md](frameworks.md)).

## Site and territory mistakes

- **Choosing the lease first and the market second.** Cheap rent in a low-visibility unit is paid back in advertising every month. Score the site before negotiating ([site-and-territory-selection.md](site-and-territory-selection.md)).
- **Mobile territory with no edges.** Accepting any stop within 25 miles can cost up to one groom a day in the hypothetical example in the territory file, $13,200 to $26,400 a year if you have the requests to fill it.
- **Second location inside the first one's ring.** Revenue moves instead of growing.
- **Skipping zoning and HOA checks for a home salon.** A complaint can end the business after the marketing money is spent. Rules are local: get the city's, landlord's and insurer's yes in writing first. New York City bars paid grooming in a lived-in home.

## Process mistakes

- **One-time research.** Neighborhoods change, competitors open and close, and your client mix drifts. Refresh quarterly in an hour ([playbook.md](playbook.md)).
- **Not capturing the data at intake.** Without breed, coat, ZIP and source on every client, none of the segmentation in this folder is possible.
- **Uploading raw client lists to free online tools.** Strip names and contact details first.
- **Research as procrastination.** Three weeks of spreadsheets to avoid making ten phone calls. Set the 14-day limit and decide.

## Quick self-audit

| Question | If "no" |
|---|---|
| Do I know how many dog households are in my trade area? | [local-market-sizing.md](local-market-sizing.md) |
| Do I know my penetration by ZIP? | [metrics.md](metrics.md) |
| Can I name my top segment and its annual value per client? | [customer-segmentation.md](customer-segmentation.md) |
| Have I interviewed a client in the last six months? | [customer-surveys-and-interviews.md](customer-surveys-and-interviews.md) |
| Do I know the top reason first-timers do not return? | Non-return survey in [client-survey-kit.md](client-survey-kit.md) |
| Does my homepage use customers' own words? | [personas-and-jobs-to-be-done.md](personas-and-jobs-to-be-done.md) |

## How a groomer makes money with this

- Re-run any existing business plan with the low-case inputs. If it still works, proceed; if it only works with APPA's rate and every dog as a customer, renegotiate or walk away before the lease costs you.
- Add lapsed and one-time clients to the next feedback request (text only those with written consent to marketing texts, phone the others); the fix for one recurring complaint can recover more revenue than a month of ads.
- Delete any segment or persona that does not change an action, and put the saved attention on the top value segment.
- Mobile owners: draw the territory edge this week and set a travel fee beyond it. New clients pay it now; existing clients get 30 to 60 days' notice and must agree in writing.
