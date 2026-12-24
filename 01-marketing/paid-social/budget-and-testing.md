---
title: Budget and Testing for Small Paid Social Accounts
domain: marketing
type: paid-social
angle: budget-and-testing
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [frameworks.md, metrics.md, creative.md, meta-ads-local-setup.md, nextdoor-and-tiktok-ads.md, ../marketing-budgeting-planning/budget-sizing.md, ../marketing-budgeting-planning/channel-allocation.md, ../experimentation-testing/small-sample-testing.md, ../experimentation-testing/test-log-template.md, ../paid-search/budget-and-bidding.md, ../customer-lifetime-value-unit-economics/allowable-acquisition-cost.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Budget and Testing

Most advice on ad testing assumes thousands of dollars a week. A groomer has $10 to $40 a day. This file is about what is knowable at that scale.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## How much to spend

Work from capacity, not from a percentage of revenue.

```
Monthly budget = new clients wanted × target cost per kept first appointment
```

| Open slots to fill per month | Target cost each | Budget |
|---|---|---|
| 4 | $85 | $340 |
| 8 | $85 | $680 |
| 15 | $85 | $1,275 |

Then check the floor and the ceiling.

**Floor.** Below about $10 a day on a cold lead campaign you may get two or three leads a week, too few to judge anything within a month (unsourced). Meta's technical minimum is far lower (table below). If you cannot fund $300 for a month, run only retargeting and lapsed-list ads.

**Ceiling.** Audience size. Once most of the radius has seen the ad three or four times in a week, extra dollars buy repetition. For a typical single-shop radius that point is somewhere around $40 to $60 a day (unsourced; watch frequency).

How paid social fits the whole marketing budget: [../marketing-budgeting-planning/channel-allocation.md](../marketing-budgeting-planning/channel-allocation.md).

## Platform minimums

| Platform | Minimum | Source |
|---|---|---|
| Meta | US accounts, automatic bidding: $1 a day when charged for impressions, $5 when charged for clicks. Lead campaigns are normally charged for impressions (platform knowledge). A bid cap raises the minimum | [Meta API reference](https://developers.facebook.com/documentation/ads-commerce/marketing-api/reference/ad-campaign.md), read Dec 24, 2026. It lists $0.50 and $2.50, doubled for US accounts |
| Nextdoor (Business Page ads) | No published minimum. Suggested plans were $3, $5 and $10 a day, charged a month up front | [Nextdoor, April 2022](https://business.nextdoor.com/en-us/blog/tips-for-selecting-a-budget-for-nextdoor-ads); [CO Consulting, Dec 2026](https://christopholivierconsulting.com/nextdoor-ads-cost/) |
| TikTok | Daily budgets: over $50 per campaign, over $20 per ad group. Lifetime budgets: over $50 per campaign; $20 × scheduled days per ad group | [TikTok help](https://ads.tiktok.com/help/article/budget?lang=en), updated July 2026 |

## Learning-phase arithmetic

Meta's guidance is about 50 optimization events per ad set within seven days; in an October 2026 post it wrote of ad sets under that level, "Below that the system is guessing," and gave a formula: weekly budget ÷ (cost per result × 50) = number of ad sets the budget supports (as reported by [PPC Land](https://ppc.land/meta-says-ad-sets-under-50-weekly-conversions-cost-28-more-per-purchase/), which also notes Meta published no method for its claim that under-threshold ad sets cost about 28% more per purchase).

| Daily budget | Weekly | Leads a week at $20 | Ad sets supported by Meta's formula |
|---|---|---|---|
| $10 | $70 | 3.5 | 0.07 |
| $20 | $140 | 7 | 0.14 |
| $40 | $280 | 14 | 0.28 |
| $145 | $1,015 | 50 | 1.0 |

No single-location groomer reaches 1.0. What follows from that:

1. **One ad set.** Splitting makes a bad situation worse.
2. **Optimize for leads**, the most frequent useful event. Optimizing for "booked appointment" at two a week gives the system almost nothing.
3. **Accept "learning limited".** It is a description, not a penalty you can fix.
4. **Edit rarely.** Batch changes into one session per week or two so learning restarts once. Third-party guides say budget changes above roughly 20% count as significant edits on Meta (not verified against Meta); TikTok's own documentation says to keep increases under 40% during learning and 30% after, no more often than every two days ([TikTok help](https://ads.tiktok.com/help/article/budget?lang=en)).

## Daily or lifetime budget

- **Daily**: default. Meta can exceed it by up to 25% on a given day ([Meta developer docs](https://developers.facebook.com/documentation/ads-commerce/marketing-api/bidding/overview/budgets.md)), so $20 a day can be $25 on a Tuesday.
- **Lifetime**: for a fixed promotion (two-week win-back, grand opening). The platform paces the total across the dates, and Meta says it will not charge more than the lifetime amount ([Meta developer docs](https://developers.facebook.com/documentation/ads-commerce/marketing-api/bidding/overview/budgets.md)). That makes it a hard cap for a first test.
- TikTok does not allow switching between the two after launch ([TikTok help](https://ads.tiktok.com/help/article/budget?lang=en)).

## Scaling

- Raise 20% at a time, wait 4 to 7 days, check CPL and frequency, repeat (practitioner convention, unsourced).
- Scale only while open slots exist and cost per kept appointment is under the allowable figure.
- When CPL rises with budget, the audience is saturating: add new creative concepts or widen geography slightly before adding dollars.
- Scale down the same week the book fills.

## What you can and cannot test

At 7 leads a week, a formal A/B test between two ads needs months to separate a 20% difference from chance (statistical reasoning; see [../experimentation-testing/small-sample-testing.md](../experimentation-testing/small-sample-testing.md)). So do not try to test small things.

| Worth testing (big, structural) | Not worth testing (too small to detect) |
|---|---|
| Offer: free add-on vs $ off vs none | Button color, emoji, headline word swaps |
| Destination: instant form vs booking page vs message | Two near-identical photos |
| Concept: transformation vs meet-the-groomer vs review | Posting time |
| Geography: 5-mile radius vs top-four ZIPs | Age bands split into 5-year slices |
| Follow-up: 5-minute text vs same-day | Interest lists |

## Method for tiny budgets

**Creative: let delivery choose.** Put 4 to 6 different concepts in one ad set. The system shifts spend to what earns responses. Your job is pruning:

| Rule | Action |
|---|---|
| An ad has spent 2× your max CPL with zero leads | Turn off |
| An ad has spent 3× max CPL and its CPL is more than double the best ad | Turn off |
| An ad gets almost no spend after two weeks | Leave it or replace it; it lost the internal auction |
| Fewer than three ads still active | Add one or two new concepts |

(Thresholds are author's working rules, unsourced.)

**Structural questions: sequential tests.** Run version A for three to four weeks, then version B for the same length, change one thing only, avoid holiday weeks, and compare cost per kept first appointment. This is weaker than a split test because the weeks differ, but it measures the outcome you care about with all of your budget behind each arm.

**Decision threshold.** Adopt B only if it is better by a wide margin, about 30% or more on cost per kept appointment, with at least 8 to 10 kept appointments in each arm (unsourced rule of thumb). Smaller gaps are noise; stay with what you have and test something bigger.

**Log every test** with date, change, result and decision ([../experimentation-testing/test-log-template.md](../experimentation-testing/test-log-template.md)).

## A 90-day test calendar

Start with the capped test in [first-small-test.md](first-small-test.md). Use this calendar only if it passes.

| Weeks | Test | Measure |
|---|---|---|
| 1-4 | Baseline: instant form, first-visit add-on offer, 5 concepts | Cost per kept first appointment |
| 5-8 | Destination: switch to booking page or message | Same |
| 9-12 | Offer: winner of above with a different offer, or no offer | Same, plus second-visit rate later |
| Ongoing | Add 1 to 2 new creative concepts monthly | Which ads take spend |

## Budget across platforms and temperatures

For a shop spending $600 a month (author's suggested split, unsourced):

| Line | Monthly | Share |
|---|---|---|
| Meta cold lead campaign | $450 | 75% |
| Meta warm retargeting | $100 | 17% |
| Meta lapsed-client burst (two weeks) | $50 | 8% |
| Nextdoor | $0 until Meta is proven; then $150 added | n/a |
| TikTok | $0 for a single location | n/a |

## Kill criteria

**Pause cold ads at 60 days, or sooner at the cap in [first-small-test.md](first-small-test.md), if cost per kept first appointment is above your allowable cost.** If replies were slow or few ads were tried, fix that while paused, then run one more capped test. Stop for good, keep warm ads, and move the money to search, referrals or win-back when all three are true:

1. Median lead reply time has been under 15 minutes.
2. At least three distinct creative concepts and two destinations have been tried.
3. Cost per kept first appointment is still more than 1.5 times allowable acquisition cost.

## How a groomer makes money with this

- Set the budget from open slots and a target cost per client, and revisit it every Monday.
- Run one ad set with several concepts; prune by the spend rules instead of guessing winners from a handful of leads.
- Test only large things, one at a time, for three to four weeks each, and judge by kept appointments.
- Write the kill criteria down before launching so the decision to stop or continue, at the first-test cap or at 60 days, whichever comes first, is already made.
