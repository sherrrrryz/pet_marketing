---
title: Build vs buy decision framework for grooming AI - the five-rung ladder and the six questions
domain: ai
type: build-vs-buy
angle: decision-framework
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: cost
related: [_overview.md, option-comparison.md, total-cost-comparison.md, hiring-an-ai-agency-or-freelancer.md, vendor-lock-in-and-data-portability.md, by-business-type.md, prompts-and-templates.md, ../tools-landscape/recommended-stacks-by-budget.md, ../tools-landscape/grooming-software.md, ../no-code-workflows/_overview.md, ../cost-and-roi/_overview.md, ../../02-pet-grooming/unit-economics/levers-ranked-by-profit-impact.md, ../../02-pet-grooming/software-booking-systems/vendor-comparison.md, ../../01-marketing/marketing-automation-crm/booking-software-as-crm.md, ../../05-lead-conversion/general/funnel-leak-diagnosis/]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Build vs buy decision framework for grooming AI

"Build or buy" for a grooming business is not one choice between two things. It is a ladder with five rungs, and the rule is to stand on the lowest rung that fixes the leak. This file gives the ladder, six questions that place any job on it, a scoring sheet, and four worked decisions. Prices are in [total-cost-comparison.md](total-cost-comparison.md); the options are described side by side in [option-comparison.md](option-comparison.md).

Everything here is my own framework (model knowledge). The dollar thresholds are working rules, not research findings.

## The five rungs

| Rung | What it is | Example | Who maintains it |
|---|---|---|---|
| 1. Built-in | AI or automation already inside software you pay for | Your grooming software's reminders, review requests, rebook prompts, AI message drafts | The vendor |
| 2. Off-the-shelf | A separate subscription that does one job out of the box | A $20 assistant, an AI receptionist, a DM bot | The vendor; you configure |
| 3. No-code build | You connect tools yourself with Zapier, Make or a saved assistant | Lead form to instant text; new review to drafted reply | You |
| 4. Freelancer or agency | Someone else builds rung 3 (or a voice agent) for you, and may run it | A contractor wires a voice agent to your calendar | Them, for a fee, or you after handover |
| 5. Custom development | Software written for your business | A client app, a custom booking engine, a group-wide data warehouse | You, forever |

Each step up the ladder buys more fit and costs more money, more hours and more things that can break. Most single-location groomers should never leave rungs 1-3. The reasons are in the numbers: a 3-groomer salon at $35,000 a month has a tool budget of roughly $175-525 a month ([sizing rule](../tools-landscape/recommended-stacks-by-budget.md)), and the cheapest agency retainers found in a Dec 2026 search start at about that level ([hiring-an-ai-agency-or-freelancer.md](hiring-an-ai-agency-or-freelancer.md)).

## Rule zero: is there a leak at all?

Before any rung, write one sentence: "We lose about ___ per month because ___." If you cannot fill both blanks with a measured number, the answer is neither build nor buy. It is measure for 30 days.

If your book is full three weeks out, tools that capture more leads return nothing. Raise prices instead, with 30-60 days' notice ([levers ranked by profit impact](../../02-pet-grooming/unit-economics/levers-ranked-by-profit-impact.md)). The only AI worth buying with a full book is the kind that saves hours or cuts no-shows.

## The six questions

Ask them in order. Stop at the first one that settles it.

**1. Does software I already pay for do this?**
Open the settings of your grooming software, your phone app and your Google Business Profile. If the feature exists, switch it on and run it for 30 days before considering anything else. The 20-minute audit is in [tools-landscape/grooming-software.md](../tools-landscape/grooming-software.md). Stay on rung 1 even if the built-in version is only 70% as good as a standalone tool: it has your client data, it costs nothing extra, and nobody has to keep it connected.

**2. Is the job the same in every service business?**
Answering the phone, replying to reviews, sending a text after a missed call, writing a post: every plumber and dentist needs these too, so a mature product exists. Buy it (rung 2). Do not build what thousands of businesses already buy for $20-150 a month.

**3. Is the job a gap between two tools I already own?**
"When a Facebook lead form comes in, text the person and add a row to my sheet" is not a product. It is glue. Glue is the right use of rung 3, provided the data can get out of the source tool ([which grooming software opens its data](../no-code-workflows/grooming-software-integration-access.md)).

**4. Can I describe the job in ten lines and test it in ten cases?**
If yes, and you or a staff member has two free hours a month to maintain it, build it yourself (rung 3). If yes but nobody has those hours or the patience, hire a freelancer for a fixed price (rung 4). If you cannot describe it in ten lines, you are not ready to build or to hire; write the ten lines first using the brief in [prompts-and-templates.md](prompts-and-templates.md).

**5. Is the monthly value at least three times the true monthly cost?**
True cost means subscription plus usage plus your hours ([hidden costs](../cost-and-roi/hidden-costs.md)). Under three times, a normal bad month wipes out the gain. This is the test that removes most rung 4 projects for a single location.

**6. Would this still exist in my business in three years, across several locations, and does no product do it?**
Only a yes on all three parts justifies rung 5. For a single shop the honest answer is almost always no. See [custom-development-and-ai-built-apps.md](custom-development-and-ai-built-apps.md).

## The decision tree on one page

```
Measured leak of $X/month?
 ├─ No  → measure 30 days. Stop.
 └─ Yes → Feature exists in software I pay for?
      ├─ Yes → turn it on, 30-day test. (Rung 1)
      └─ No  → Same job in every service business?
           ├─ Yes → trial 2 products for 14 days, monthly billing. (Rung 2)
           └─ No  → Is it glue between tools I own, and can the data get out?
                ├─ Yes → Do I have 2 hours/month to maintain it?
                │     ├─ Yes → build in Zapier/Make. (Rung 3)
                │     └─ No  → fixed-price freelancer, in MY accounts. (Rung 4)
                └─ No  → More than 3 locations AND $X > $2,500/month?
                      ├─ Yes → scoped agency or custom project. (Rung 4-5)
                      └─ No  → do it by hand, or drop it.
```

"Do it by hand, or drop it" is a real and frequent answer. A weekly 10-minute CSV export beats a fragile automation that saves the same 10 minutes.

## Scoring sheet for close calls

When two rungs both look reasonable, score each option 1-5 on the rows below, multiply by the weight and add up. The weights reflect what goes wrong for small shops, in my judgment.

| Criterion | Weight | 1 means | 5 means |
|---|---|---|---|
| Fixes the measured leak | 5 | Partly, with workarounds | Fully |
| Three-year true cost vs value | 4 | Value under 2x cost | Value over 5x cost |
| Hours from me each month | 4 | 4+ hours | Under 30 minutes |
| Works with my grooming software | 3 | Double entry | Reads and writes the calendar, or sends my booking link |
| I can leave in 30 days with my data | 3 | Annual contract, no export | Monthly, CSV export, I own the accounts |
| Fails safely | 3 | Silent failure, clients affected | Fails loudly, human handoff |
| Someone else has run it for a year | 2 | Brand new or one-off | Thousands of users |

Maximum 120. Under 70, do not proceed. A no-code build normally loses points on hours and "fails safely" and wins on cost and exit; an all-in-one platform does the reverse.

## Four worked decisions

Assumptions: 3-groomer salon, $35,000 a month, about 440 grooms at $80, $34 contribution a groom after commission, $156 first-year value per new client. Mobile van: 5 dogs a day, 20 days, $125. Home-based solo: 5 dogs a day, 20 days, $75. All need open slots.

**A. Salon: 90 missed calls a month, 36 from new callers.**
Leak: at a one-in-eight recovery, 4.5 bookings x $34 = $153 a month on first visits, $702 of first-year value. Question 1: the grooming software has missed-call text-back, so turn it on (rung 1, $0). After 30 days, 30+ new-caller calls still go unanswered. Question 2: phone answering is generic, so trial an off-the-shelf AI receptionist at $79-149 (rung 2). Do not build a voice agent on a developer platform: the three-year cost is similar and you own every failure ([total-cost-comparison.md](total-cost-comparison.md)).

**B. Mobile van: 15 Instagram DMs a week asking price and area.**
Question 1: Instagram's own saved replies and FAQ are free; set them up (rung 1). If DMs still wait four hours while you are in the van, question 2 applies: a DM bot at $29-39 (not verified; rung 2). No build.

**C. Home-based solo: wants a weekly summary of revenue, rebook rate and no-shows.**
Question 1: most grooming software has a reports page. Read it on Sunday night for 10 minutes. Nothing to build. If the software lacks a rebook-rate report, paste the weekly export, with client names, phones and emails removed, into a $0-20 assistant with a saved prompt (rung 3 at its lightest, no automation platform).

**D. Four-location group: wants one phone number, one AI agent that books into the right location's calendar, and a cross-location dashboard.**
Questions 1-2 fail: no single product reads four calendars in their software at their plan level. Leak: 144 unanswered new-caller calls a month across the group (36 a location) x one-in-eight = 18 new clients x $156 = about $2,800 a month of first-year value ($612 of it on first visits). Question 5 passes for a build costing up to about $900 a month all-in. This is a legitimate rung 4 project: scoped, fixed price, built in the group's own accounts, with a named internal owner. See [by-business-type.md](by-business-type.md).

## When to move down a rung

Moving down is as valid as moving up.

| Signal | Move |
|---|---|
| Your grooming software ships the feature you built | Rung 3 to rung 1; delete the automation |
| A build broke twice in 90 days | Rung 3 to rung 2, or back to manual |
| A freelancer-built system has no one who understands it | Rung 4 to rung 2 |
| A paid tool shows zero tagged bookings in 60 days | Cancel; back to rung 1 |

## How a groomer makes money with this

- **Write the leak sentence first.** "We lose about $___ a month because ___." No number, no purchase and no build.
- **Run question 1 this week.** Spend 20 minutes in your grooming software settings and switch on the reminders. Turn on review requests only if every client gets the same public link whatever they rate (test by rating yourself low). Turn on rebook prompts only for clients who agreed to marketing texts and have not opted out, 10am-7pm Monday to Saturday, no legal holidays, with your business name and a STOP line. It costs nothing and may remove the need for anything else.
- **Use the tree for one job at a time.** Pick the single largest leak, walk it down the tree, and act on the answer for 30-60 days before starting a second.
- **Apply the 3x test before paying anyone to build.** If value is under three times true cost, stay on the lower rung.
- **Put a review date on every decision.** Software vendors add features every quarter; the build you needed in January may be a checkbox by June.
