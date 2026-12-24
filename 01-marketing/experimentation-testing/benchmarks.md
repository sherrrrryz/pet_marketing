---
title: Testing Benchmarks — Sample Sizes, Detectable Lifts and Normal Noise
domain: marketing
type: experimentation-testing
angle: benchmarks
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [small-sample-testing.md, fundamentals.md, frameworks.md, tools-and-vendors.md, ../marketing-analytics-attribution/benchmarks.md, ../booking-funnel/benchmarks.md, ../email-sms-marketing/benchmarks.md, ../website-conversion-optimization/benchmarks.md, ../../03-pet-marketing/marketing-metrics-and-benchmarks/benchmarks.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Testing Benchmarks

These are lookup tables, not industry statistics. The author calculated the sample sizes with the standard two-proportion formula (pooled variance) and rechecked them by script in December 2026. The simpler 16 x p x (1 - p) / δ² rule from [Evan Miller](https://www.evanmiller.org/how-not-to-run-an-ab-test.html) lands within about 30% of these, and runs low when a small rate doubles. Baseline rates are illustrative, unsourced estimates; substitute your own. Real benchmarks for each rate live in the owning folders ([booking funnel](../booking-funnel/benchmarks.md), [email and SMS](../email-sms-marketing/benchmarks.md), [website](../website-conversion-optimization/benchmarks.md)).

**Settings for Tables 1 to 3**

| Setting | Value | In plain words |
|---|---|---|
| Significance level | 5% (95% confidence) | If the change does nothing, you see a false "difference" 1 time in 20 |
| Sides | Two-sided | The test looks for better *or* worse |
| Power | 80% | If the change truly works this well, you catch it 4 times in 5 |
| Relaxed column | 20% two-sided (the same as 10% one-sided), 80% power | Fooled 1 time in 5, or 1 in 10 in B's favor. Fine for free changes you can undo |

**How to use them.** Find the line closest to your current rate. "Needed per group" is how many clients must get the old way, and how many must get the new way. Double it for the total. Then divide by how many you see in a month.

## Table 1: observations needed per group

| Touchpoint and baseline | Target | Lift | Needed per group | Relaxed standard (80% confidence) |
|---|---|---|---|---|
| Website booking rate 5% | 6% | +20% | 8,158 | 4,686 |
| | 7.5% | +50% | 1,471 | 845 |
| | 10% | +100% | 435 | 250 |
| Email click rate 3% | 3.6% | +20% | 13,914 | 7,991 |
| | 4.5% | +50% | 2,518 | 1,446 |
| | 6% | +100% | 749 | 430 |
| Win-back text booking rate 8% | 12% | +50% | 882 | 507 |
| | 16% | +100% | 258 | 148 |
| Add-on attach rate 15% | 20% | +33% | 906 | 520 |
| | 25% | +67% | 250 | 144 |
| | 30% | +100% | 121 | 69 |
| Inquiry-to-booking 40% | 50% | +25% | 388 | 223 |
| | 60% | +50% | 97 | 56 |
| New-client second visit 50% | 60% | +20% | 388 | 223 |
| | 70% | +40% | 93 | 54 |
| Rebook before leaving 60% | 66% | +10% | 1,016 | 583 |
| | 70% | +17% | 356 | 205 |
| | 75% | +25% | 152 | 88 |

Reading it: high baseline rates (rebooking, inquiry conversion) need far fewer observations for the same relative lift than low ones (website, email clicks). That is why the checkout is the best laboratory in the shop.

## Table 2: how long that takes

Hypothetical two-groomer salon: 320 checkouts, 600 website visitors, 60 inquiries, 25 new clients a month; 900-person email list sent twice a month.

| Test | Needed in total | Monthly volume | Time |
|---|---|---|---|
| Rebook 60% to 75% | 304 | 320 | 4 to 5 weeks |
| Rebook 60% to 70% | 712 | 320 | About 10 weeks |
| Add-on attach 15% to 25% | 500 | 320 | About 7 weeks |
| Add-on attach 15% to 30% | 242 | 320 | About 3 weeks |
| Inquiry-to-booking 40% to 60% | 194 | 60 | About 3 months |
| Website 5% to 10% | 870 | 600 | 6 weeks |
| Website 5% to 6% | 16,316 | 600 | 27 months |
| Second visit 50% to 70% | 186 | 25 | 7 months plus the return window |
| Email click 3% to 4.5% | 5,036 | 1,800 sends | About 3 months of every send |

The email row is optimistic: it counts the same 900 people again at each send, and repeat sends to one person are not fresh evidence.

These totals assume two equal groups. A 20% holdout needs about 56% more people in total.

## Table 3: smallest lift you can reliably detect

Given what you have, what is the smallest true improvement a test would catch 80% of the time? (95% confidence, two-sided.)

Example: with 150 checkouts on each script and a 60% rebook rate, the new script must truly reach about 75% before you can count on seeing it. If it reaches 66%, you will probably see "no clear difference," even though it works.

| Baseline | Per group | Detectable target | Relative lift |
|---|---|---|---|
| Rebook 60% | 75 | 81% | +35% |
| | 150 | 75% | +25% |
| | 300 | 71% | +18% |
| Second visit 50% | 25 | 86% | +72% |
| | 50 | 77% | +53% |
| | 75 | 72% | +44% |
| Add-on attach 15% | 150 | 28% | +88% |
| | 300 | 24% | +60% |
| Inquiry-to-booking 40% | 30 | 75% | +88% |
| | 60 | 65% | +63% |
| Win-back text 8% | 200 | 17% | +116% |
| | 400 | 14% | +78% |
| Website 5% | 300 | 11% | +125% |
| | 600 | 9% | +83% |
| | 1,800 | 7.2% | +45% |

If your honest expectation for an idea is below the "relative lift" column for your volume, a clean test is not available. Choose a bigger swing or accept a weaker design and a tie-break rule ([frameworks.md](frameworks.md)).

## Table 4: month-to-month noise in counts

For a count that averages the figure on the left with nothing changing (count statistics; real shops are somewhat noisier):

| Monthly average | Normal range (19 months in 20) | As a percentage | Chance next month is 20%+ higher by luck |
|---|---|---|---|
| 10 | 4 to 16 | ±62% | About 35% |
| 15 | 7 to 23 | ±51% | About 32% |
| 25 | 15 to 35 | ±39% | About 27% |
| 40 | 28 to 52 | ±31% | About 21% |
| 60 | 45 to 75 | ±25% | About 16% |
| 100 | 80 to 120 | ±20% | About 10% |

The last column is calculated from the same count statistics (chance that one month is at least 20% above the month before). At 25 new clients a month, a "20% jump" after a change appears by pure chance in roughly one comparison out of four.

## Table 5: reading alternating-week pairs

If B truly makes no difference, each pair is a coin flip (simple probability):

| Result | Luck alone, B does this well or better (one-sided) | Luck alone, either version does (two-sided) | Read as |
|---|---|---|---|
| B wins 4 of 4 | 6% | 12.5% | Leaning; fine for free, reversible changes |
| B wins 5 of 5 | 3% | 6% | Likely real; just misses the strict two-sided bar |
| B wins 6 of 6 | 1.6% | 3% | Real by the usual standard |
| B wins 5 of 6 | 11% | 22% | Leaning |
| B wins 7 of 8 | 3.5% | 7% | Likely real; just misses the strict two-sided bar |
| B wins 6 of 8 | 14.5% | 29% | Weak lean |
| B wins 3 of 4 | 31% | 62.5% | Cannot tell |

Use the first column if you only ever planned to adopt B when it wins. Use the second if you would have acted on a sweep either way. Also check the pooled totals, because pair wins ignore how big each win was.

## Table 6: zero events

When something has not happened yet, the "rule of three" (standard statistics, 95% confidence, one-sided) says the true rate could still be as high as about 3 ÷ n:

| Observed | True rate could be up to |
|---|---|
| 0 complaints from 30 clients quoted the new price | 10% |
| 0 from 60 | 5% |
| 0 from 100 | 3% |
| 0 from 300 | 1% |

Useful for price tests and policy changes: thirty quiet clients are not proof of no resistance.

## Outside reference points

- **How often tests win.** Bing's research leadership wrote that fewer than a third of experiments move their target metric, and fewer still in an already optimized product ([Bing blog, 2013](https://blogs.bing.com/search-quality-insights/2013/08/08/large-scale-experimentation-at-bing)). Plan on about one win in three; a shop with obvious unfixed leaks may do better (unsourced judgment).
- **Vendor minimums.** Mailchimp recommends 5,000 subscribers per variation and requires at least 10% of the list in the test ([Mailchimp](https://mailchimp.com/solutions/email-marketing-platform/email-ab-testing/)). Klaviyo will not label a campaign test at all unless every variation has more than 50 deliveries, and calls a result significant at a win probability above 90% ([Klaviyo help](https://help.klaviyo.com/hc/en-us/articles/360052793012)). See [tools-and-vendors.md](tools-and-vendors.md).
- **Peeking.** Stopping the first time a result looks significant raised the false-positive rate from 5% to 26.1% in Evan Miller's example ([Evan Miller](https://www.evanmiller.org/how-not-to-run-an-ab-test.html)).

## How a groomer makes money with this

- Find your row in Table 3 before any test. If the detectable lift is beyond what the idea could plausibly deliver, save the eight weeks and either adopt the idea on judgment or pick a different one.
- Use Table 2 to schedule: one checkout test per quarter fits comfortably; website tests fit only as large redesigns.
- Use Table 4 at the monthly review ([KPI dashboard](../marketing-analytics-attribution/kpi-dashboard.md)): do not change spend because of a swing that sits inside the normal range. Wait for two months in a row outside it, or compare 8-week blocks.
- Use Table 6 before declaring a price increase "accepted," and keep counting until you have at least 60 quoted clients.
