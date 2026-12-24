---
title: Revenue impact, benchmarks and metrics for health observation with AI
domain: ai
type: pet-health-and-skin-detection
angle: revenue-impact-and-metrics
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [_overview.md, wellness-check-upsell.md, vet-referral-workflow.md, liability.md, ../../cost-and-roi/_overview.md, ../../../02-pet-grooming/unit-economics/_overview.md, ../../../02-pet-grooming/add-ons-upsells/attach-rate-benchmarks-and-targets.md, ../../../03-pet-marketing/rebooking-and-retention/_overview.md, ../../../01-marketing/customer-lifetime-value-unit-economics/_overview.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Revenue impact, benchmarks and metrics

This file merges the numbers-and-benchmarks, metrics and revenue-impact angles. The short version: a documented health-observation habit adds roughly 1-6% to revenue for a small grooming business, but after groomer pay and check time a salon keeps about 0-3%, mostly through retention and referrals. The AI part (writing the reports) is what makes it cheap enough to do on every dog. It is not a big new revenue line, and anyone selling it as one is overselling.

No published study was found that measures the revenue effect of grooming health checks. Every business-impact figure below is a model built on stated assumptions; replace them with your own numbers.

## Benchmarks that are sourced

| Fact | Figure | Source |
|---|---|---|
| Dogs classed overweight or obese by vets | 59% (2022) | [APOP](https://www.petobesityprevention.org/2022) |
| Dog owners who consider their own pet overweight | 39% (2021 owner survey) | [APOP](https://www.petobesityprevention.org/articlesandnews/2022/8/31/1lvn0o85r9w6em21pgjchshqce57pg) |
| Dogs over three with some periodontal disease | 80-90% in studies cited by Cornell | [Cornell Riney Canine Health Center](https://www.vet.cornell.edu/departments/riney-canine-health-center/canine-health-information/periodontal-disease) |
| Most common dog insurance claim | Skin allergies, 15th year running | [Nationwide](https://news.nationwide.com/chronic-conditions-dominate-this-years-list-of-most-common-and-expensive-pet-health-problems/) |
| Canine skin lumps seen by an average vet | About 13 a week; 38% get further diagnostics (vendor-sponsored survey of 240+ vets) | [AAHA Trends](https://www.aaha.org/trends-magazine/publications/survey-reveals-that-the-majority-of-canine-lumps-go-undiagnosed-in-us-veterinary-clinics/) |
| Owners who have used AI for pet care | 36% of US dog and cat owners (HABRI / Chewy Health, 2,008 owners, fielded May 2026, released Nov 2026) | [dvm360](https://www.dvm360.com/view/how-pet-owners-are-using-ai-and-why-veterinary-teams-should-welcome-it) |
| Chain price for teeth brushing or ear cleaning add-on | About $12 | [Petco](https://www.petco.com/shop/en/petcostore/c/dog-ear-cleaning); [CareCredit](https://www.carecredit.com/well-u/pet-care/dog-grooming-cost/) |
| Share of grooming clients who say a groomer first spotted a health problem | Not found. Do not quote a number | — |

Reading across the first five rows: on an ordinary day most adult dogs on your table have at least one thing worth writing down, and most owners have not noticed it.

## Planning assumptions (unsourced estimates; change them)

| Assumption | Value used | How to get your real number |
|---|---|---|
| Share of grooms with a reportable finding (yellow tier or above) | 10% | Count for one month |
| Share of grooms with any note at all, including weight and nails | 60%+ | Count |
| Time for the check | 3 minutes | Time ten dogs |
| Time for the report with voice note + LLM | Under 1 minute | Time ten reports |
| Time for the report typed by hand | 4-5 minutes | Time ten |
| Annual visits per active client | 8 salon / 9 mobile / 8 home | Software report |
| Annual client churn without the system | 30% | Clients active last year not seen in 6 months |
| Churn reduction among clients who receive regular documented reports | 2 percentage points | Compare cohorts after 6 months |
| New clients from a vet partner | 2 a month salon / 1 a month mobile / 0.5 home | Ask "who referred you?" |

## Model 1: 3-groomer salon, about $35,000 a month

About 440 grooms a month at $80; about 660 active clients (440 x 12 / 8); client worth about $640 a year.

| Lever | Calculation | Monthly |
|---|---|---|
| Retention: 2 points less churn | 660 clients x 2% = 13 clients a year x $640 = $8,320 a year | $693 |
| Vet partner referrals | 2 new clients a month, each worth $640 in year one; average first-year revenue recognised evenly | About $690 in the first year, rising as the base builds (2 x $640 x 6.5 average months remaining / 12) |
| Paid documentation upgrade (optional) | 20% x 440 x $12 | $1,056 |
| Add-on lift from observations | +5 points teeth-brushing attach: 22 x $12 | $264 |
| Vet-directed baths | 3 x $65 | $195 |
| Disputes avoided | 2 a year x $500 | $83 |
| **Total without the paid upgrade** | | **About $1,925** |
| **Total with the paid upgrade** | | **About $2,980** |

Costs:

| Cost | Calculation | Monthly |
|---|---|---|
| Check time | 440 x 3 min = 22 hours x $30 | $660 |
| Report time with AI | 440 x 1 min = 7.3 hours x $18 (desk) | $132 |
| Assistant subscription | 1 seat (unverified — check vendor site) | $20 |
| **Total** | | **About $812** |

The totals above are revenue. A commission salon keeps about 43% of it (disputes avoided count in full): about $880 a month without the paid upgrade and $1,330 with it.

The retention and referral lines need open slots; in a full book, count neither.

**Net: about $65 a month without the paid upgrade, about $520 with it.** That is 0-1.5% of revenue. Much of the 22 hours of "check time" is work a careful groomer already does while brushing out; if you pay nothing extra for it, the net is about $725 and $1,180, or 2-3%. The conservative version is shown. Without AI, report time would be about 440 x 4.5 minutes = 33 hours, or $594 at desk rates; the LLM saves roughly $460 a month in labour and is the difference between the system being sustainable and being dropped in week three.

A cautious reader should halve the retention and referral lines. With all check time costed the result is then about -$230 a month without the upgrade and +$220 with it.

## Model 2: solo mobile van

132 grooms a month at $110; about 176 active clients at 9 visits a year; client worth about $990 a year.

| Lever | Calculation | Monthly |
|---|---|---|
| Retention: 2 points | 176 x 2% = 3.5 clients x $990 = $3,465 a year | $289 |
| Vet partner: 1 new client a month | 1 x $990 x 6.5/12 in year one | $536 |
| Price support: $3 of the next increase attributed to the report | 132 x $3 | $396 |
| Disputes avoided | 1 a year x $500 | $42 |
| **Total** | | **About $1,260** |

That is revenue. After fuel, supplies and card fees about $1,140 a month is left. The cash cost is a $20 subscription. **Net about $1,120 a month before paying yourself, if the van has room and the check fits inside work you already do.** A full van cannot place the referred clients, so drop that line: about $660. If the 132 x 4 minutes = 8.8 hours push out paying grooms, take off a further $440 (about $50 an hour of van capacity). For a full van, do the check during work you are already doing and keep the dictation to one minute; otherwise the time cost eats the gain.

## Model 3: home-based solo

100 grooms a month at $70; about 150 active clients; client worth about $560 a year.

| Lever | Calculation | Monthly |
|---|---|---|
| Retention: 2 points | 150 x 2% = 3 clients x $560 | $140 |
| Referrals (owner word of mouth and vet): 0.5 a month | 0.5 x $560 x 6.5/12 | $152 |
| Add-on lift | +5 points nail-grind or brushing: 5 x $10 | $50 |
| Disputes avoided | 1 a year x $400 | $33 |
| **Total** | | **About $375 of revenue, $350 kept before paying yourself** |

Cost: a free assistant tier and about 6 hours of time. **Worth doing for protection and reputation; not a meaningful income line.** Say so plainly when planning.

## Where AI is and is not paying

| AI use | Monthly value, salon model | Verdict |
|---|---|---|
| LLM writes reports from voice notes | About $460 of labour saved; enables everything else | Worth it |
| LLM checks wording and audits reports | Hard to price; prevents the expensive mistake | Worth it |
| LLM compares records visit to visit | Raises the quality of findings | Worth it; 5 minutes a day |
| Health-detection app or device bought for the shop | $0 revenue, added liability | Not worth it |
| "AI health scan" as a paid service | Possible short-term sales, open-ended risk | Do not |

Wider cost and ROI method: [cost-and-roi](../../cost-and-roi/_overview.md).

## The six metrics

| # | Metric | Formula | Target | Check |
|---|---|---|---|---|
| 1 | **Check completion rate** | Grooms with a completed check and report / total full grooms | 95%+ | Weekly |
| 2 | **Finding rate** | Grooms with a yellow-or-above finding / grooms checked | Expect roughly 5-15% (unsourced). Near 0% means nobody is looking; above 30%, check that green items are not being logged as yellow. Never tell staff to report less | Monthly |
| 3 | **Owner-notified-in-writing rate** | Findings with a same-day text or email / findings | 100% | Weekly |
| 4 | **Clean report rate** | Audited reports with no diagnosis, reassurance or treatment language / reports audited (10 a month) | 100%; coach anything less | Monthly |
| 5 | **Vet follow-through rate** | Findings where the owner later reports a vet visit / orange + yellow findings | Track only; 40-60% is plausible (unsourced) | Quarterly |
| 6 | **Retention gap** | 6-month rebook rate of clients who received a finding minus rate of those who did not | Positive. If negative, your delivery is frightening people; review scripts | Twice a year |

Supporting counts: new clients naming a vet as referral source; vet-directed baths sold; add-on attach rate before and after ([attach-rate benchmarks](../../../02-pet-grooming/add-ons-upsells/attach-rate-benchmarks-and-targets.md)); disputes where a photo record was used.

**How to collect them without new software.** Add three tags or checkbox fields to the appointment note in your grooming software: `check done`, `finding: none / yellow / orange / red`, `owner texted`. Export monthly to a spreadsheet. An assistant can compute the six metrics from the export; do not paste owner contact details into it ([privacy-and-client-data.md](../../risks-and-compliance/privacy-and-client-data.md)).

## A 90-day test

| Period | Action | Decision |
|---|---|---|
| Days 1-30 | Run the check on every groom; measure metrics 1-4 and time per dog | If completion is under 80%, simplify the checklist before going on |
| Days 31-60 | Add the vet partner and the day-14 follow-up text | Count referral notes sent and replies |
| Days 61-90 | Trial the paid upgrade (salon only); count attach | Keep it if attach is above 10% and nobody asks whether the free version hides findings |
| Day 180 | Compute the retention gap | Positive: keep and bundle into the next price increase. Flat: keep for liability protection, drop the upgrade |

## How a groomer makes money with this

- Expect about 0-3% of revenue after groomer pay, not a windfall; budget your effort accordingly and use AI to keep report time under a minute a dog.
- Put most of the effort where the model shows the money: same-day written reports (retention) and one vet partner (referrals).
- Add the three tags to your software today so you have a baseline before you change anything.
- Measure the retention gap at six months; it is the one number that tells you whether the habit is paying.
- Use the report as the stated reason for $3-$5 of your next price increase; this is the most reliable way to capture the value.
- Spend nothing on detection apps, devices or "scan" services.
