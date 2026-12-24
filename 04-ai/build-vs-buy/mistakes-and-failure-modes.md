---
title: Build-vs-buy mistakes, failure modes and the metrics that catch them
domain: ai
type: build-vs-buy
angle: mistakes-and-failure-modes
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: cost
related: [_overview.md, decision-framework.md, total-cost-comparison.md, hiring-an-ai-agency-or-freelancer.md, vendor-lock-in-and-data-portability.md, prompts-and-templates.md, ../tools-landscape/mistakes-and-failure-modes.md, ../cost-and-roi/mistakes-and-failure-modes.md, ../no-code-workflows/troubleshooting-and-maintenance.md, ../adoption-roadmap/mistakes-and-failure-modes.md, ../risks-and-compliance/hallucination-and-brand-risk.md, ../../02-pet-grooming/unit-economics/unit-economics-mistakes.md, ../../01-marketing/marketing-automation-crm/automation-map.md, ../../05-lead-conversion/general/conversion-automation-and-ai/human-handoff-rules.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Build-vs-buy mistakes, failure modes and metrics

Mistakes here are about choosing the wrong rung of the [ladder](decision-framework.md), not about choosing the wrong product (that list is in [tools-landscape mistakes](../tools-landscape/mistakes-and-failure-modes.md)) or about ROI arithmetic ([cost-and-roi mistakes](../cost-and-roi/mistakes-and-failure-modes.md)). The dollar figures use this folder's standard salon: 3 groomers, $35,000 a month, 440 grooms at $80, $34 contribution a groom. Everything is from experience and reasoning (model knowledge); the costs are illustrations, not survey data.

## The twelve mistakes

### Going too high on the ladder

**1. Buying or building what the grooming software already does.**
The most common and most expensive error in aggregate. A salon pays $49 a month for a review tool while the review-request toggle in its grooming software is off. Cost: $588 a year, plus double messages to clients if someone later turns the toggle on. Fix: the 20-minute settings audit before any purchase ([grooming-software.md](../tools-landscape/grooming-software.md)) and the feature email in [prompts-and-templates.md](prompts-and-templates.md).

**2. Building a voice agent yourself to save the subscription.**
The sticker gap between a $129 product and a $49 self-build is $80 a month. Once your 128 hours over three years are counted the gap is about $35 ([total-cost-comparison.md](total-cost-comparison.md)), and you now answer for every dropped call. Fix: buy the product; build only glue.

**3. Signing an agency retainer at single-location scale.**
$500-1,500 a month is 1.4-4.3% of this salon's revenue for one job. At 36 missed new callers a month no retainer breaks even on first visits. Fix: fixed-price build, in your accounts, with handover.

**4. Commissioning custom software for a solved problem.**
A custom booking app or chatbot quote of $5,000-35,000 against a product at $30-150 a month. Fix: the five conditions in [custom-development-and-ai-built-apps.md](custom-development-and-ai-built-apps.md).

**5. Solving a problem that was never measured.**
"We must be missing calls" becomes a $226-a-month true cost. Then the call log shows 12 missed calls a month, 4 from new callers. Fix: the leak sentence, with a number and a method.

### Going too low, or staying too long

**6. Refusing to pay for anything.**
The opposite error. An owner spends three hours a week hand-typing reminder texts to avoid a $70 plan upgrade. Three hours x 4.3 weeks x $40 = $516 a month of time to save $70. Fix: price your hours.

**7. Keeping a build after the software ships the feature.**
A no-code rebooking reminder built in 2025 keeps running after the grooming software adds the same thing; clients get two texts. Fix: the quarterly review; read release notes.

**8. Staying on a broken workaround.**
A workflow that parses notification emails fails every time the email layout changes. After the second failure in 90 days, the honest options are a product or doing it by hand.

### Building badly

**9. No owner.**
A manager builds three automations and leaves. Nobody knows the logins. Eight months later the lead-form text still says the old price. Fix: a one-page system record per build, a shared business login, a named successor.

**10. Silent failure.**
A workflow stops when a connected account's password changes. Nobody notices for three weeks. At 60 leads a month and a reply that was worth 3 bookings, that is about 2 lost bookings, roughly $70 of contribution, plus the leads who never heard back. The cost is small per incident and constant in aggregate. Fix: every build sends a failure alert and a weekly count ("14 leads handled this week"). Zero is an alarm. See [troubleshooting and maintenance](../no-code-workflows/troubleshooting-and-maintenance.md).

**11. Automating a judgment call.**
Firm price quotes for matted coats, accepting aggressive dogs, answering "is this lump normal", handling a complaint. These need a person. A bot that quotes $65 for a pelted doodle creates an argument at the counter or a $60 loss on the ticket. Fix: ranges and handoff rules: [human handoff rules](../../05-lead-conversion/general/conversion-automation-and-ai/human-handoff-rules.md), [hallucination and brand risk](../risks-and-compliance/hallucination-and-brand-risk.md).

**12. Stacking builds on a closed system.**
Five workflows all fed by a manual weekly export that someone forgets in week three. Fix: if your software will not release data automatically, keep builds to those that genuinely work from a weekly file, and put the export in the calendar.

### Hiring and lock-in (short list; detail in the linked files)

| Mistake | Typical cost | Detail |
|---|---|---|
| System built in the freelancer's or agency's accounts | A rebuild at about half the original price, or a hostage retainer | [hiring guide](hiring-an-ai-agency-or-freelancer.md) |
| No written scope or tests | Paying for "done" that does not work | [project brief](prompts-and-templates.md) |
| Annual contract before a pilot | $399 (example quote) x 12 = $4,788 | [lock-in](vendor-lock-in-and-data-portability.md) |
| Publishing a vendor-issued phone number | Lost calls on exit | same |
| Never exporting your data | A switch that loses notes and next-due dates | same |

## How each option tends to fail

| Option | Typical failure | First sign | Time to notice if unmonitored |
|---|---|---|---|
| Built-in | Feature off, or on with default wording nobody edited | Clients mention odd messages; reminder rate lower than expected | Months |
| Off-the-shelf | Wrong answers about your prices, hours or area; cannot book | A client quotes the bot back to you | Days to weeks |
| No-code | Stops after an app or password change | Weekly count drops to zero | Weeks |
| Freelancer build | Works until the first change, then nobody can alter it | A price or hour change is not reflected | Months |
| Agency | Works; nobody checks whether it earns its fee | Invoice continues; no bookings report | A year |
| Custom | Late and over budget; then unmaintained | Missed milestone | Obvious, but too late |

## Metrics: is the rung you chose working?

Track these monthly on one sheet. They are specific to the build-vs-buy decision; general AI adoption metrics are in [adoption-roadmap metrics](../adoption-roadmap/metrics.md) and measurement method in [cost-and-roi](../cost-and-roi/measurement-plan.md).

| Metric | How to calculate | Healthy | Act when |
|---|---|---|---|
| Tool spend as % of revenue | All AI and marketing tool subscriptions and usage / revenue | 0.5-1.5% | Above 1.5% without a named, measured reason |
| True cost per system | Subscription + usage + (hours x your rate) + amortised build | Known for every system | Unknown for any system |
| Value-to-cost ratio | Tagged bookings x contribution margin / true cost, over 60 days | 3x or more | Under 1x at day 60: kill. 1-3x: fix or move down a rung |
| Maintenance hours | Hours spent on tools per month, all systems | Under 4 for a single location | Rising month on month |
| Built-in utilisation | Features switched on / features available on your plan | Above 80% of those relevant to you | Reminders are off, or review requests or rebook texts are off although they can be run properly (same review link to every client; rebook texts only to opted-in clients) |
| Silent-failure days | Days between a failure and someone noticing | Under 1 | Any incident over 3 days |
| Systems without an owner | Count | 0 | 1 or more |
| Exit readiness | Days since last full data export; number of the eight key accounts you can log into | Under 90 days; 8 of 8 | Over 90 days or any account missing |
| Duplicate coverage | Jobs done by two tools | 0 | Any |
| Contract exposure | Sum of remaining payments on non-cancellable terms | $0 for a single location | More than one month's tool budget |

### Worked scorecard

The standard salon after one year of unplanned buying:

| System | Rung | True cost per month | Tagged bookings (60 days) | Value per month | Ratio | Decision |
|---|---|---|---|---|---|---|
| Reminders and review requests | 1 | $10 | not tagged; no-show rate down from 8% to 5% | about $220 (13 fewer no-shows, half of which would have been refilled anyway, x $34) | 22x | Keep |
| General assistant | 2 | $25 | n/a; saves about 5 hours a month | $0 cash; the hours count only if they become grooms or cut paid time | n/a | Keep while it is used weekly |
| AI receptionist | 2 | $226 | 14 | $238 | 1.1x | Fix script; re-check in 30 days; first-visit value only |
| Standalone review tool | 2 | $55 | 0 beyond built-in | $0 | 0 | Kill (duplicate of rung 1) |
| Lead-form workflow | 3 | $43 | 7 | $119 | 2.8x on first visits | Keep; well over 3x once repeat visits count (3.5 clients x $156 = $546 of first-year value a month) |
| Agency-run "AI follow-up" retainer | 4 | $520 | 5 | $85 | 0.2x | Kill; replace with the lead-form workflow |
| **Total** | | **$879 (2.5% of revenue)** | | | | |

Arithmetic: 440 grooms x 3 percentage points = 13 fewer no-shows x half x $34 = about $220; 14 bookings over 60 days = 7 a month x $34 = $238; 7 lead-form bookings over 60 days = 3.5 a month x $34 = $119; 5 over 60 days = 2.5 x $34 = $85. At $156 of first-year value the agency's 2.5 clients are still only $390 against $520. All figures illustrative (unsourced).

After the two kills: $304 a month, 0.9% of revenue. At worst 2.5 bookings a month go with the agency, and the lead-form workflow should catch most of them. Saving: $575 a month, $6,900 a year, equal to the contribution on 203 grooms.

## A pre-commitment checklist

Before any purchase, build or hire above $50 a month or $300 one-time:

- [ ] Leak sentence written with a measured number
- [ ] Grooming software settings checked and vendor asked in writing
- [ ] True monthly cost calculated, including my hours
- [ ] Value at least 3 times true cost
- [ ] One named owner with the hours
- [ ] Failure alert and weekly count designed in
- [ ] Human handoff for prices, health, behavior and complaints
- [ ] Accounts in the business's name; data export confirmed
- [ ] Monthly terms, or a pilot before any annual term
- [ ] Review date in the calendar at day 60

Ten ticks to proceed. Eight or nine: proceed only on monthly terms.

## How a groomer makes money with this

- **Run the worked scorecard on your own tools this month.** List each system, its rung, true cost and tagged bookings. In the example it finds $575 a month.
- **Kill duplicates first.** Any job covered by both your grooming software and a paid tool is the easiest saving available. Before you switch a tool that sends texts off, copy its opt-out list into the one you keep.
- **Add a weekly count to every automation.** A zero you see on Monday costs a few leads; a zero nobody sees costs a month of them.
- **Tag bookings by source** in your grooming software so the value-to-cost ratio is a count, not a feeling.
- **Use the pre-commitment checklist as a gate.** It takes five minutes and blocks eleven of the twelve mistakes above; the twelfth, refusing to spend at all, is cured by pricing your own hours.
