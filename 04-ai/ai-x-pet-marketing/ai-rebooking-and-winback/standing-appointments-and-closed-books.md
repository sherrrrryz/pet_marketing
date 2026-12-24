---
title: Standing appointments and closed books — rebooking when capacity is the limit
domain: ai
type: ai-rebooking-and-winback
angle: standing-appointments-and-closed-books
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: capacity
related: [_overview.md, revenue-model.md, offer-strategy.md, ai-timed-triggers.md, playbook.md, midpoint-and-maintenance-visits.md, groomer-departure-handover.md, ../../ai-x-pet-grooming/ai-booking-and-scheduling/, ../../ai-x-pet-grooming/no-show-prediction-and-prevention/backfill-workflow.md, ../../ai-x-pet-grooming/ai-dynamic-pricing-and-quoting/, ../../ai-x-marketing/predictive-analytics-and-churn/_overview.md, ../../../02-pet-grooming/recurring-revenue-programs/standing-appointments.md, ../../../02-pet-grooming/capacity-scheduling/rebooking-cadence-and-standing-appointments.md, ../../../02-pet-grooming/capacity-scheduling/waitlists-and-fill-the-gaps.md, ../../../02-pet-grooming/pricing/price-increase-playbook.md, ../../../03-pet-marketing/rebooking-and-retention/standing-appointments.md, ../../../03-pet-marketing/price-increases-and-communication/how-much-and-when.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Standing appointments and closed books

Most of this folder assumes there is an empty slot to fill. Many established groomers have the opposite problem: the calendar is full five weeks out, a dog on a 4-week cycle cannot get in on time, and win-back texts would only bring back clients there is no room for. This file covers what changes when capacity, not demand, is the limit: who gets the standing slots, how to run a waitlist honestly, and when to stop win-back and raise prices.

How to design a standing-appointment program (slot grid, policy wording, conversion campaign) is already covered in [../../../02-pet-grooming/recurring-revenue-programs/standing-appointments.md](../../../02-pet-grooming/recurring-revenue-programs/standing-appointments.md) and [../../../03-pet-marketing/rebooking-and-retention/standing-appointments.md](../../../03-pet-marketing/rebooking-and-retention/standing-appointments.md). This file adds the selection and decision logic a spreadsheet or LLM can run.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## First: are you capacity-limited?

Answer from your calendar and export, not from how tired you feel.

| Signal | Demand-limited | Capacity-limited |
|---|---|---|
| Next available full-groom slot | Inside 2 weeks | Further out than your shortest recommended interval (often 4 weeks) |
| Share of the next 4 weeks already booked | Under 80% | Over 90% |
| New-client inquiries turned away or deferred per month | Near zero | 5 or more for a solo groomer (unsourced estimate) |
| Regulars' actual interval vs recommended | Longer because they do not book | Longer because you cannot fit them |
| Short-notice openings | Sit empty | Fill within an hour |

Three or more rows on the right means the rest of this file applies. The thresholds are working rules, not published standards.

## Standing slots: let value decide who gets them

A standing slot is a promise of your scarcest hours for a year. Handing them out first-come or to whoever asks loudest is common and expensive. Score clients on what a slot in their hands produces.

**The measure that matters is revenue per table hour, not ticket.** A $135 matted doodle that takes 3 hours 15 minutes earns less per hour than a $70 Yorkie done in one.

| Client | Ticket | Table time | $ per hour | Actual cycle | Visits/yr | Annual revenue | Misses, 12 mo |
|---|---|---|---|---|---|---|---|
| A, doodle, kept brushed | $120 | 2.5 h | $48 | 6 wk | 8.7 | $1,044 | 0 |
| B, shih tzu | $75 | 1.25 h | $60 | 4 wk | 13.0 | $975 | 0 |
| C, lab, bath | $60 | 1.0 h | $60 | 12 wk | 4.3 | $260 | 0 |
| D, doodle, arrives matted | $135 | 3.25 h | $42 | 10 wk | 5.2 | $702 | 2 |
| E, yorkie | $70 | 1.0 h | $70 | 5 wk | 10.4 | $728 | 0 |

**A point score you can run in a spreadsheet** (weights are a starting point, an unsourced estimate; adjust after a quarter):

| Factor | Points |
|---|---|
| Revenue per table hour: $65+ / $55-64 / $45-54 / under $45 | 3 / 2 / 1 / 0 |
| Cycle adherence (actual interval / recommended): up to 1.1 / up to 1.3 / over 1.3 | 3 / 2 / 0 |
| Reliability, last 12 months: no misses / 1 / 2 or more no-shows or late cancels | 2 / 1 / -2 |
| Tenure 2+ years | 1 |
| Easy on the table (your note) / needs two people or a muzzle | 1 / -1 |

Offer a standing slot at 7 points or more. In the table above B and E clear it easily, A is borderline (it rises if you reprice the doodle or the owner keeps the coat shorter), C does not need one (a 12-week bath can book normally), and D should be on a deposit and a shorter cycle before getting a reserved slot.

**LLM prompt (file upload):**

```
Attached is 12 months of completed appointments with columns: [LIST].
"Duration" is table time in minutes. Also attached: each pet's recommended
interval in weeks and my no-show/late-cancel log.

For each pet calculate: visits in 12 months, average ticket, average
table time, revenue per table hour, average days between visits, actual
interval divided by recommended interval, number of no-shows plus late
cancels, and months since first visit.

Then apply this point score: [PASTE TABLE]. Return all pets sorted by
score, with every input shown so I can check the arithmetic. List
separately (1) pets scoring 7+ that do NOT have a recurring appointment,
and (2) pets that DO have one but score 3 or less. Do not use address,
ZIP code, surname or anything about the owner other than the booking
history. Flag rows where duration is missing instead of estimating it.
```

Fairness: score the booking record only. Not neighborhood, not name, not how much you like them. Apply the published rule to everyone ([../../ai-x-pet-grooming/no-show-prediction-and-prevention/deposit-and-policy-automation.md](../../ai-x-pet-grooming/no-show-prediction-and-prevention/deposit-and-policy-automation.md) makes the same point for deposits).

**How many slots to commit.** A solo groomer doing 6 dogs a day, 5 days a week, 48 weeks has 1,440 slots a year. Committing 70% to standing clients is 1,008 slots; at a 6-week cycle (8.7 visits) that is about 116 dogs. The remaining 30% is for new clients, long-cycle dogs and recoveries. The right share is discussed in [../../../02-pet-grooming/capacity-scheduling/rebooking-cadence-and-standing-appointments.md](../../../02-pet-grooming/capacity-scheduling/rebooking-cadence-and-standing-appointments.md).

**Setting it up.** In MoeGo, a recurring series is created from the appointment: hover over the date and time, click the edit icon, choose "Repeat on Rules", set the frequency (every X weeks on a weekday) and the end, then Preview and "Book Now". A series holds up to 100 appointments, and Smart Scheduling can shift a conflicting date to the nearest free one within 0-7 days ([MoeGo help: repeat appointment](https://help.moego.pet/en/articles/14039245-repeat-appointment), checked Dec 2026). For other platforms, recurring-appointment steps were not verified for this file.

## Waitlists when you cannot simply "fill the gap"

Keep three lists, because they answer different questions.

| List | Who is on it | Used for | Rule |
|---|---|---|---|
| Short-notice list | Existing clients who can come on a day's notice | Same-week openings from cancellations | See [backfill-workflow.md](../../ai-x-pet-grooming/no-show-prediction-and-prevention/backfill-workflow.md) |
| Standing-slot queue | Existing clients scoring 7+ who want a recurring slot you do not have yet | A standing slot that frees up | Ranked by score, then by date asked |
| New-client waitlist | People who are not clients yet | A permanent opening in the book | Capped and expiring |

Rules for the new-client waitlist:

1. **Tell the truth about the wait.** "We open about two regular spots a month and there are nine ahead of you" keeps trust; "we'll call you" does not.
2. **Collect what you need to rank:** breed, weight, coat condition, last groom date, age, health problems, any bites, preferred days, vaccination status, how they heard of you.
3. **Cap it.** A list longer than about three months of openings is a list of people who have already found someone else (unsourced estimate). Close it and say so.
4. **Expire entries.** Sixty days, then one "still looking?" message. MoeGo's waitlist request has a "Valid Until" field that removes expired requests automatically ([MoeGo help](https://help.moego.pet/en/articles/14020139-scheduling-create-a-waitlist-request)).
5. **Rank by fit, not by date alone:** a dog whose size and coat match the slot length, on a short cycle, near your route if mobile.
6. **Quote the new-client price**, which can be higher than what long-standing regulars pay.

**Reply to a new inquiry while closed**

```
Hi [FIRST NAME], thanks for asking about [PET]. If [PET] is hurt or unwell,
please call your vet now, don't wait for us. For grooming, I'm fully booked with
regulars right now and open about [N] new spots a month. I can add [PET]
to the waitlist; there are [N] ahead of you, so realistically [MONTH].
New-client full grooms for a [BREED] start at [PRICE]. If you'd like to be
added, tell me [PET]'s age, vaccines, and any bites, health problems or mats. If [PET] needs something sooner, [REFERRAL SALON] is good.
```

**Reply to a lapsed client who wants back in**

```
Hi [FIRST NAME], good to hear from you. [PET]'s old [DAY] slot went to
another regular when we didn't have a next visit on the books. I can
offer [DATE/TIME] as a one-off, and to get a regular slot again the best
route is to book the next two visits before you leave. Does [DATE] work, and
any change in [PET]'s health, or any bite, since last time?
```

**Opening offer to the waitlist** (by text, only to people who agreed to such texts and have not opted out, 10am-7pm Monday to Saturday, no legal holidays; otherwise phone)

```
[SALON]: Hi [FIRST NAME], a regular spot has opened: every [N] weeks on [DAY] at
[TIME], starting [DATE]. Would you like it? I'll hold it until [TIME TOMORROW]
before offering it to the next person. Reply with any bite or change in health
since we last spoke; I confirm after that, with a [$X] deposit. Reply STOP to opt out.
```

Referring overflow to a groomer you trust costs nothing when you are full and is remembered when they are.

## When to stop win-back and raise prices

Win-back fills empty slots. If you have none, each lapsed client you bring back displaces someone, and a discount to do it is money given away.

| Situation | Layer 1: prebook | Layer 2: due reminders | Layer 3: win-back | Price |
|---|---|---|---|---|
| Open slots most weeks | On | On | On | Hold |
| Booked 2-4 weeks out | On | On, sent earlier (2-4 weeks before due) | Step 1 only, no offers | Review at next cycle |
| Booked beyond your shortest interval, waitlist growing | On, push standing slots | On for standing-queue clients | **Off** | **Raise** |
| Above, and regulars slipping off cycle because they cannot get in | On | On | Off | Raise now; prune |

**Why price is the right tool.** For the solo groomer above at an $85 average: 1,440 x $85 = $122,400. An 8% increase adds $9,792 a year with no extra dogs. The increase still pays unless more than 7.4% of visits are lost and not replaced (break-even loss = 0.08 / 1.08). With a waitlist, a client who leaves is replaced by one paying the new-client rate, so the realistic loss is close to zero. How much, how to announce it and whether to grandfather are in [../../../03-pet-marketing/price-increases-and-communication/how-much-and-when.md](../../../03-pet-marketing/price-increases-and-communication/how-much-and-when.md) and [../../../02-pet-grooming/pricing/price-increase-playbook.md](../../../02-pet-grooming/pricing/price-increase-playbook.md).

**Pruning.** The same score that ranks standing slots finds the bottom of the book. Suppose the ten lowest scorers average a $62 ticket in 100 minutes ($37 an hour), and the waitlist offers dogs at a $95 new-client price in 90 minutes ($63 an hour). At 7 visits a year, each replacement is worth (95 - 62) x 7 = $231, so ten are worth $2,310 a year, plus about 12 hours of table time returned. Do it by repricing to what the time is worth and letting clients choose, which is kinder and more defensible than dismissing them.

**Signals to turn win-back on again:** next available slot back inside two weeks for a month running, short-notice openings sitting unfilled, or a groomer added to the team.

## How a groomer makes money with this

1. Run the five-row test. If you are capacity-limited, switch off win-back offers today.
2. Add table time to your appointment records if it is not there; revenue per hour cannot be calculated without it.
3. Score the book quarterly with the prompt above. Offer standing slots to the 7+ group that lacks one; move the 3-or-under group to deposits (they must agree in writing), a new price (either with 30-60 days' notice) or a shorter cycle.
4. Split the waitlist in three, cap the new-client list, and send the honest-wait reply to every inquiry.
5. Raise prices, with 30-60 days' notice, before adding hours. On $122,400, 8% is $9,792; no rebooking message produces that in a full book.
6. Revisit every quarter: the moment openings start sitting empty, win-back goes back on, to opted-in clients only.
