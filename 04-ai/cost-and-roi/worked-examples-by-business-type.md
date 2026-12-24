---
title: Worked AI ROI examples for a salon, a mobile van, a home groomer and a 4-location group
domain: ai
type: cost-and-roi
angle: worked-examples-by-business-type
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [_overview.md, roi-formulas.md, cost-inventory.md, payback-ranking-of-use-cases.md, measurement-plan.md, ../adoption-roadmap/_overview.md, ../ai-x-pet-grooming/ai-receptionist-and-phone/_overview.md, ../ai-x-pet-grooming/mobile-route-optimization/_overview.md, ../../02-pet-grooming/unit-economics/salon-pnl-model.md, ../../02-pet-grooming/unit-economics/mobile-van-pnl-model.md, ../../02-pet-grooming/unit-economics/home-based-solo-pnl-model.md, ../../02-pet-grooming/unit-economics/levers-ranked-by-profit-impact.md, ../../05-lead-conversion/pet-industry-specifics/solo-groomer-hands-busy-problem/]
sourcing: mixed
last_updated: 2026-12-24
---

# Worked AI ROI examples by business type

Four businesses, each run through the formulas in [roi-formulas.md](roi-formulas.md). The business models are the ones in [02-pet-grooming/unit-economics](../../02-pet-grooming/unit-economics/fundamentals-and-key-ratios.md). Tool prices are from [cost-inventory.md](cost-inventory.md), as of Dec 2026.

**Every volume and conversion figure below is my assumption (unsourced estimate) unless a source is linked.** The point is the method and the relative size of each line. Swap in your own call counts and open slots.

## 1. Three-groomer salon, $30,000 a month

Base: 18 dogs a day at $80, $360,000 a year, owner's take $78,858. The model runs at 6 dogs per groomer with room for 7, so there are open slots. Contribution per extra dog $34; first-year value of a new client $156.

### AI receptionist, step by step

| Step | Assumption | Result |
|---|---|---|
| Inbound calls a month | 20 per open day | 400 |
| Share unanswered | 28%, CallRail's platform average ([CallRail](https://www.callrail.com/blog/missed-calls-costing-your-business)) | 112 missed |
| Missed calls that are new-client enquiries | 20% | 22 |
| AI converts to a booked first groom | 40% | 9 |
| Incrementality (would not have booked anyway) | 50% | 4 new clients |
| Value | 4 × $156 | $624 |
| Callback time removed | 112 calls × 3 minutes, about 6 hours a month | $0 cash; about $112 only if you cut those paid front-desk hours |
| **Gross gain** | | **$624** |
| Subscription (Goodcall Growth, 500 unique callers) | | $129 |
| Overage (about 280 unique callers) | inside the allowance | $0 |
| Monitoring: reading transcripts, fixing answers | 2 hours × $20 | $40 |
| Setup, spread over 12 months | 8 hours × $20 ÷ 12 | $13 |
| Expected error cost | One mis-quote or mis-booking | $20 |
| **Total cost** | | **$202** |
| **Net gain** | | **$422 a month, $5,064 a year** |

Cheaper version: forward only the calls you miss. At 112 missed calls you have at most 112 unique callers, so Goodcall Starter ($79 for 100 callers, $0.79 each after that) comes to about $88, some $40 a month less than Growth.

Break-even is 1.3 new clients a month. Sensitivity: at 2 incremental clients the net is $110; at 1, it is minus $46; with a full book it is minus $202.

**Against the cheaper fix.** A plain missed-call auto-text costs about $72 a month with an hour of checking and might recover 2 of those 4 clients (unsourced estimate): net about $240. The receptionist's real edge over the auto-text is therefore about $180 a month, not $422. They chase the same missed calls, so never add the two gains together. Start with the auto-text, measure, then upgrade ([missed-call-text-back.md](../no-code-workflows/missed-call-text-back.md)).

### The whole salon stack, year one

| Use case | Monthly cash cost | Annual gain | Basis |
|---|---|---|---|
| Chat assistant for posts, review replies, client messages, SOPs | $20 | 156 hours of owner time; $0 cash unless paid hours are cut | 3 hours a week saved. About half of AI-using owners in Bluevine's April 2026 survey reported saving 4+ hours a week ([Bluevine](https://www.bluevine.com/blog/small-business-ai-trends-report-2026)) |
| AI receptionist | $202 all-in | $5,064, after its cost | Table above |
| Winback campaigns, AI-drafted, four a year (texts only to clients who opted in to marketing) | about $5 in texts each | about $2,600 | 200 lapsed clients who opted in, 5% return, 80% incremental = 8 clients × $156 (valued like a new client: 60% settle back into 7 visits a year) = $1,248 for the first send; about $450 for each later send |
| Add-on suggestions scripted with AI | $0 | $6,773 | Half of the +$6 a dog add-on lever ($13,546) in [levers ranked](../../02-pet-grooming/unit-economics/levers-ranked-by-profit-impact.md) |
| Smarter reminders beyond what software already sends | $0 | about $1,000 | One fifth of the $5,019 no-show lever; reminders and deposits do most of the work without AI |
| **Total** | **about $225 a month, $2,700 a year** | **about $15,200 after all tool costs** | $15,437 less $240 for the assistant and $20 of texts; a 19% rise on a $78,858 owner's take, before paying yourself for the hours spent |

The receptionist and winback lines book each client's full first-year value ($156) in the month they are won. Clients won late in the year pay part of it in year two, so year-one cash is about $3,000 to $4,000 lower, near $11,500. All of it except the add-on line needs open slots.

Two larger moves sit outside the table because the lever is not AI:

- **A 5% price rise**, with AI drafting the announcement and objection replies: $10,759 a year once 30 to 60 days' notice has run (same levers file).
- **Cutting front-desk hours by 10 a week** once the phone is covered: 10 × $16 × 1.12 × 50 weeks = $8,960 a year. Real, but it carries service risk at check-in and pickup. Test for a month before changing anyone's hours.

## 2. Mobile van, owner-operator, $12,500 a month

Base: 5 dogs a day at $125, 240 days, net to owner $97,420. Contribution per extra dog $109; first-year value of a new client $501. The owner is clipping or driving all day, so most calls go unanswered ([solo groomer hands-busy problem](../../05-lead-conversion/pet-industry-specifics/solo-groomer-hands-busy-problem/)).

### Scenario A: one open slot most days (4 dogs, capacity 5)

| Step | Assumption | Result |
|---|---|---|
| Inbound calls a month | 6 a day × 20 days | 120 |
| Missed while grooming or driving | 60% | 72 |
| New-client enquiries among them | 20% | 14 |
| Auto-text converts to a booking | 30% | 4 |
| Incrementality | 50% | 2 new clients |
| Gain | 2 × $501 | $1,002 |
| Cost: phone line, automation plan, texts, 1 hour monitoring | $19 + $30 + $3 + $20 | $72 |
| **Net gain** | | **$930 a month** |

Upgrading to an AI receptionist at $79 plus a little overage adds perhaps one more client a month ($501) for about $50 more cost. Worth it while slots are open. At this pace about half of the 20 open slots a month are filled after a year (60% of new clients become regulars at 7 visits a year). Once they are full, the tool's value drops to Scenario B.

### Scenario B: full book with a waitlist

New enquiries are worth almost nothing this month. What still pays:

| Use case | Monthly cost | Monthly gain | Math |
|---|---|---|---|
| Cancellation refill from a waitlist by auto-text (clients who agreed to these texts) | included in the $72 stack | $218 | 2 extra refilled slots × $109 |
| Chat assistant | $20 | 8 hours | Evening admin, route notes, client messages |
| Route optimisation (usually bundled in mobile grooming software) | $0 extra | $52 | 10% fewer miles: 1,440 × ($3.30 ÷ 14 mpg + $0.20 maintenance) = $628 a year |
| A sixth dog one day a week, from tighter routing plus zone days | $0 extra | $436 | 48 days × $109 = $5,232 a year. Needs about 75 to 90 minutes freed in one block, which routing software alone rarely delivers |
| Price +$10 a stop, AI-drafted notice | $0 | $975 | $11,704 a year in [levers ranked](../../02-pet-grooming/unit-economics/levers-ranked-by-profit-impact.md) |

Verdict for a full van: the stack earns its $92 a month from refills alone, but the big number is price. An AI receptionist is a convenience purchase here, not an ROI purchase. See [mobile-route-optimization](../ai-x-pet-grooming/mobile-route-optimization/_overview.md).

## 3. Home-based solo, $7,190 a month

Base: 5 dogs a day at $75, 230 days, 1,150 grooms. Contribution per extra dog $70; first-year value of a new client $322. Most enquiries arrive by text and Facebook, not by phone (unsourced estimate).

| Use case | Monthly cost | Annual gain | Notes |
|---|---|---|---|
| Chat assistant | $20 | 92 hours (2 a week) | Worth $1,840 at $20 an hour as time; $0 cash |
| Price +5% ($75 to $78.75), AI-drafted letter and scripts | $0 | about $4,200 | 1,150 × $3.75, less card fees, no clients lost |
| No-shows from 6% to 3% with reminders and a deposit | $0 extra (grooming software) | about $2,415 | 34.5 slots × $70. Not AI; listed because it beats every AI line |
| Missed-call or missed-DM auto-reply, book not full | $50 | $3,864 less $600 = $3,264 | 1 extra client a month × $322 |
| The same, book full | $50 | minus $600 | No slots to sell |
| AI receptionist, book full | $79 to $99 | minus $950 to minus $1,190 | Do not buy |

Verdict: $20 a month is the right AI budget for a full home-based book. Add the $50 auto-reply stack only while filling the calendar, and cancel it when you are booked three weeks out.

## 4. Four-location group, $120,000 a month

Base: four copies of the model salon, a general manager, front desk at each site.

| Line | Math | Annual |
|---|---|---|
| New clients from covered calls | 4 a location a month × 4 × 12 × $156 | $29,952 |
| Front-desk hours cut, 10 a week per location | 4 × $8,960 | $35,840 |
| **Gross gain** | | **$65,792** |
| AI receptionist, 500-caller tier (Goodcall Growth), per location | 4 × $129 × 12 | $6,192 |
| Overage and text fees | 4 × $50 × 12 | $2,400 |
| Manager monitoring, 2 hours a week at $25 | | $2,600 |
| Setup and staff training, 30 hours at $25 | | $750 |
| Expected error cost | 4 × $20 × 12 | $960 |
| **Total cost** | | **$12,902** |
| **Net gain** | | **about $52,900** |

New clients are booked here at full first-year value; about $11,700 of it arrives in year two. The front-desk saving is only real if the hours leave the payroll.

Swap the receptionist for an all-in-one platform at $599 a location and cost rises to about $35,500, cutting the net to roughly $30,000. The platform has to bring something extra (reviews, a shared inbox, reporting) worth $23,000 a year to justify the difference.

A group has one advantage a single shop lacks: a control group. Turn the tool on at two locations for eight weeks, leave two as they are, and compare new-client counts and answer rates. That is the cleanest ROI evidence available to anyone in this trade ([measurement-plan.md](measurement-plan.md)).

## Side by side

| | Salon | Mobile (open slot) | Mobile (full) | Home (full) | 4 locations |
|---|---|---|---|---|---|
| Sensible monthly AI spend | $225 | $72 to $150 | $92 | $20 | $1,100 |
| Share of revenue | 0.8% | 0.6% to 1.2% | 0.7% | 0.3% | 0.9% |
| Net gain a year from AI-specific uses | about $15,200 | about $11,000 | about $1,500 plus time | time only | about $53,000 |
| Largest single item | Add-on scripting and receptionist | Missed-call recovery | Cancellation refills | Hours back | Front-desk hours and new clients |
| Bigger non-AI lever to pull first | 5% price rise, $10,759 | Fill the open slot | $10 price rise, $11,704 | 5% price rise, $4,200 | Per-location price and pay review |

## How a groomer makes money with this

1. Find your column in the side-by-side table and cap AI spend at the "sensible monthly spend" line until your own numbers say otherwise.
2. Count last month's inbound calls and how many you missed. Your phone app or carrier log has both. Put your figures into the receptionist table in place of mine.
3. If you have open slots, start with the $50 to $72 auto-text stack. Upgrade to an AI receptionist only after the auto-text has recovered at least 2 clients a month for two months.
4. If you are full, spend $20 on a chat assistant, use it to write a price-rise notice ([price-increases-and-communication](../../03-pet-marketing/price-increases-and-communication/_overview.md)), and skip lead tools.
5. Multi-location owners: pilot at half your sites and compare against the other half before signing a group contract.
