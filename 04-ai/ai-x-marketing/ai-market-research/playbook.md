---
title: AI market research playbook — first sprint and annual calendar
domain: ai
type: ai-market-research
angle: playbook
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: pricing
related: [_overview.md, competitor-and-price-scan.md, customer-interview-and-survey-analysis.md, location-and-demand-analysis.md, prompts-and-templates.md, by-business-type.md, ../../adoption-roadmap/_overview.md, ../../no-code-workflows/_overview.md, ../../../01-marketing/marketing-budgeting-planning/, ../../../01-marketing/seasonal-promotional-calendar/, ../../../02-pet-grooming/pricing/price-increase-playbook.md, ../../../03-pet-marketing/price-increases-and-communication/how-much-and-when.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Playbook: first research sprint and annual calendar

The other files in this folder each cover one method. This one puts them in order, with a time budget, so an owner can run a first sprint in one week of spare half-hours and then keep a light yearly rhythm. Time estimates are my own (unsourced) and assume a single location with no prior research.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## Rule zero: start from a decision

Research with no decision attached is a hobby. Before opening an assistant, fill in this line:

> "In the next 60 days I will decide whether to ______. I would change my mind if I learned ______."

Common grooming decisions and the research each needs:

| Decision | Research needed | Files |
|---|---|---|
| How much to raise prices, and on which dogs | Price scan | [competitor-and-price-scan.md](competitor-and-price-scan.md) |
| Which add-on or membership to launch | Client survey interest question, then a real checkout test | [customer-interview-and-survey-analysis.md](customer-interview-and-survey-analysis.md) |
| Why rebooking is slipping | Lapsed-client calls, review mining | same, plus [review mining](../ai-review-management/review-mining-for-insights.md) |
| Which ZIPs to market to or drop | Client-by-ZIP analysis, demand formula | [location-and-demand-analysis.md](location-and-demand-analysis.md) |
| Whether to open, move, add a van or buy a franchise | Demand sizing, deep research on rules and economics | [location-and-demand-analysis.md](location-and-demand-analysis.md), [deep-research-tools.md](deep-research-tools.md) |
| How to position against a new competitor | Positioning scan, review comparison | [competitor-and-price-scan.md](competitor-and-price-scan.md), [prompts-and-templates.md](prompts-and-templates.md) |

If you cannot fill in the line, skip research this quarter and work on something with a known payoff, such as rebooking at checkout.

## Setup (30 minutes, once)

1. One paid assistant account (about $20 a month; see [deep-research-tools.md](deep-research-tools.md)). In settings, turn off use of your chats for model training if the option exists.
2. Create a project or folder in the assistant called "Market research". Add a standing context note:

```
Business: [name], [salon / mobile / home-based], [city, state].
Team: [n] groomers. Volume: about [n] grooms a month. Average ticket: $[n].
Service area: ZIPs [list] / [n]-minute drive.
Top services by revenue: [list]. Dog mix: about [n]% doodles/drop coats,
[n]% short coats, [n]% small breeds.
Rules for you: use only data I paste or sources you link. Mark every number
as MINE (from my data), SOURCED (with link) or ESTIMATE. Show arithmetic.
Say "not enough data" when that is true.
```

3. One spreadsheet with four tabs: `price-scan`, `survey`, `lapsed-calls`, `decisions`. The last tab is the one that matters: date, decision, evidence, expected result, actual result 60 days later.

## The first sprint: five sessions

| Session | Time | Do | Output |
|---|---|---|---|
| 1. Review mining | 30 min | Paste your last 12 months of reviews, then your three nearest competitors' reviews. Run the comparison prompt | Top three praises, top three complaints, for you and for them |
| 2. Price scan, collection | 60 min | Maps list, websites, then calls and texts for five reference dogs | Filled `price-scan` tab |
| 3. Price scan, analysis | 30 min | Positioning prompt, median table, check two columns by hand | Where you sit by dog class; a raise or hold decision per class |
| 4. Client survey | 45 min to build and send, 20 min a week later to analyze | Five questions, email plus one text reminder to opted-in clients | Coded themes, interest ranking |
| 5. Lapsed calls | 60-90 min across a week | Ten three-question conversations, after removing opt-outs, open complaints and pets that have died | Counted reasons, fixable vs not |

Then one closing session of 30 minutes:

```
Here are four research summaries from my grooming business: review themes,
price position, client survey themes, lapsed-client reasons. [paste]

1. Where do two or more sources point at the same thing? List those first.
2. Where do sources conflict? (e.g. survey says price is fine, lapsed
   clients cite price)
3. Propose at most three decisions, each with: what to change, the evidence,
   a rough monthly dollar effect with the arithmetic and your assumptions,
   what could go wrong, and the number I should check in 60 days.
4. List what I still don't know and the cheapest real-world test for each.
Do not recommend anything the evidence above doesn't support.
```

Total: about five to six hours over two weeks. Write the three decisions in the `decisions` tab with a date to review.

## Acting on it: order of operations

1. **Fix the top operational complaint first** (pickup timing, phone unanswered, Saturday availability). It is usually free and it protects the price increase.
2. **Then raise the under-priced classes**, new clients first if you are nervous, everyone 30-45 days later with notice. Timing and wording: [how-much-and-when.md](../../../03-pet-marketing/price-increases-and-communication/how-much-and-when.md).
3. **Then test one add-on or offer** at checkout with the next 50 clients.
4. **Then adjust marketing geography**: put the next month's local spend into the two ZIPs with the best combination of demand and low penetration.

Doing these in reverse (new offer and ads on top of an unfixed complaint and under-priced menu) spends money to acquire clients into a leaky, cheap service.

## Annual calendar

| When | Task | Time |
|---|---|---|
| January | Full price scan; decide increase effective March or April, ahead of the spring rush | 2 hours |
| April | Review mining, yours and competitors', after the busy weeks | 30 min |
| June | Client survey; lapsed-client calls for anyone not seen since the winter | 3 hours |
| September | Client-by-ZIP check; mini price scan of three nearest competitors | 1 hour |
| November | Read the `decisions` tab: what worked, what to repeat. Plan next year's increase | 30 min |
| As needed | Deep-research report before any decision above about $5,000 | 45 min each |

About nine hours a year for a single location. If January is your slow month, front-load there. Calendar context: [seasonal promotional calendar](../../../01-marketing/seasonal-promotional-calendar/).

## Triggers for an unscheduled check

- A new groomer opens within your drive-time ring: mini price scan and positioning scan within two weeks.
- New-client inquiries fall for two consecutive months: review mining on competitors (did someone improve?) and a look at your own recent reviews.
- Rebooking rate drops five points or more: lapsed-client calls now, not in June.
- A groomer leaves and clients follow: first check your agreement with that groomer and whose clients they are. If they are yours and have not asked for no contact, call once; the reason is known, but what would bring them back is not.
- Your wait time passes three weeks: that is the market telling you to raise prices or add capacity; run the price scan to choose.

## Automating the boring parts

Only after you have run the sprint by hand once. Sensible automations, all covered in [no-code-workflows](../../no-code-workflows/_overview.md):

- New Google reviews appended to a sheet weekly, with a monthly AI theme summary.
- The "what made you pick us?" intake answer copied from booking notes into the `survey` tab.
- A quarterly reminder that opens the price-scan sheet with last year's figures.

Automating competitor price collection is rarely worth it for one location: prices change once or twice a year, and the valuable ones are not online.

## What "done" looks like

After the first sprint you should be able to say, with evidence:

- "We are 11% under the local median on doodles and at median on small dogs."
- "The top reason people choose us is how we handle nervous dogs; the top complaint is pickup timing."
- "Four of ten lapsed clients went mobile; three could not get in within two weeks."
- "Sixty percent of our revenue comes from two ZIPs; a third ZIP of the same size gives us 8%."

Four sentences like these are worth more than a forty-page AI report, because each one points at a decision.

## How a groomer makes money with this

- Write the decision first. No decision, no research.
- Run the five-session sprint once: about six hours for a price position, a complaint to fix, an add-on to test and a ZIP priority.
- Act in order: fix the complaint, raise under-priced classes, test one add-on, then redirect local marketing.
- Keep a `decisions` tab and review it after 60 days. Research that is never checked against results teaches you nothing for next year.
- Hold the yearly rhythm to about nine hours. More than that for one location is usually avoidance of the harder job of changing the price list.
