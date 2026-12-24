---
title: Seasonal and Capacity-Based Ad Scheduling — Turning Spend Up and Down by Open Slots, Holidays and Weather
domain: ai
type: ai-paid-ads
angle: seasonal-and-capacity-based-ad-scheduling
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: capacity
related: [_overview.md, budget-and-bidding-guardrails.md, first-campaign-walkthroughs.md, local-services-ads-and-ai.md, meta-advantage-plus.md, mistakes-and-failure-modes.md, revenue-impact.md, ad-account-audit-prompts.md, ../agentic-marketing-workflows/, ../../no-code-workflows/, ../../ai-x-pet-grooming/ai-booking-and-scheduling/capacity-math.md, ../../ai-x-pet-grooming/ai-booking-and-scheduling/waitlist-and-gap-filling.md, ../../ai-x-pet-grooming/mobile-route-optimization/, ../../../02-pet-grooming/capacity-scheduling/metrics.md, ../../../02-pet-grooming/capacity-scheduling/waitlists-and-fill-the-gaps.md, ../../../03-pet-marketing/seasonal-and-holiday-campaigns/annual-calendar.md, ../../../03-pet-marketing/seasonal-and-holiday-campaigns/holiday-rush-playbook.md, ../../../03-pet-marketing/seasonal-and-holiday-campaigns/slow-season-fillers.md, ../../../03-pet-marketing/seasonal-and-holiday-campaigns/shedding-and-summer.md, ../../../01-marketing/booking-funnel/waitlist-and-gap-filling.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Seasonal and capacity-based ad scheduling

A flat ad budget buys the same number of leads in the week you are turning people away as in the week two tables sit empty. A groomer sells hours, and an unsold hour cannot be stored. So the budget should follow one number: how much of the next two weeks is still open. This file gives the number, a rule table, the mechanics on each platform, and a prompt that reads next week's calendar and proposes the change.

Seasonality figures here are from model knowledge and practitioner experience unless a source is shown. Check them against your own appointment history, which is the only seasonal data that matters.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## The one number: forward fill rate

**Forward fill rate = booked grooming hours in the next 14 days ÷ bookable grooming hours in the next 14 days.**

- Bookable hours = groomers × hours they actually groom, minus lunches, cleaning and days off. A three-groomer salon working 7 grooming hours, 5 days a week has 210 bookable hours in 14 days.
- Use 14 days, not 7. A lead from an ad takes time to become an appointment: a search lead commonly books 2 to 10 days out, a Meta lead later (unsourced estimate). Ads cannot fill tomorrow. Tomorrow's gap is a job for the waitlist and a text to clients who agreed to marketing texts, which costs almost nothing ([waitlists-and-fill-the-gaps.md](../../../02-pet-grooming/capacity-scheduling/waitlists-and-fill-the-gaps.md)).
- Look at it by day of week too. A salon at 85% overall can be 100% on Saturdays and 60% on Tuesdays; the ad message should be about Tuesdays.

Capacity math in depth: [capacity-math.md](../../ai-x-pet-grooming/ai-booking-and-scheduling/capacity-math.md) and [metrics.md](../../../02-pet-grooming/capacity-scheduling/metrics.md).

## The rule table

"Base" is the daily budget you settled on in [budget-and-bidding-guardrails.md](budget-and-bidding-guardrails.md). Check every Monday. Change at most once a week.

| Forward fill rate (next 14 days) | Search (pay per click) | LSA / pay-per-lead | Meta | Message to run |
|---|---|---|---|---|
| 95% or more | Pause, or 25% of base on specialty ad group only | Narrow ad schedule to phone-answered hours; cut budget 50% | Pause prospecting | "Join the waitlist"; rebook existing clients |
| 85% to 95% | 50% of base | Base | Pause or brand-only | Specific open days only |
| 70% to 85% | Base | Base | Base, if you run it | Standard |
| 50% to 70% | Base + 20% | Base + 20% | Add a 14-day gap campaign with an end date | Named-day offer ("Tuesday and Wednesday openings") |
| Under 50% | Base + 20% now, another 20% next Monday if still under 50% | Same; widen ZIPs by one ring | Gap campaign at $10 to $15 a day | First-groom offer with an end date. Also check lead handling before spending more |

Three guardrails on the table:

1. **Increases in steps of about 20%.** Cuts can be bigger, because an over-full book costs money now. Larger changes can reset learning on Meta and unsettle Google's bidding ([meta-advantage-plus.md](meta-advantage-plus.md); practitioner rule, not a published limit).
2. **Under 50% twice in a row is not an ad problem until proven otherwise.** Check missed calls, reply times and the booking page first. More budget into a leaking funnel buys more missed calls.
3. **Never raise spend to fill a groomer you are about to lose or a day you plan to close.** Capacity in the formula means capacity you intend to keep.

## Mechanics by platform

**Google Search**

- Change the campaign's daily budget. Monthly spend will not exceed daily × 30.4, but any single day can reach twice the daily figure ([Google Ads Help](https://support.google.com/google-ads/answer/10486637)), so a raised budget on a Monday can spend quickly.
- Use the ad schedule to stop ads on days that are already full when demand is for a specific day.
- To switch the message without a new campaign, keep two responsive search ads in the ad group, "standard" and "openings this week", and pause one.
- Google's seasonality adjustments are not the tool for this. They exist to tell Smart Bidding about a short expected change in conversion rate, suit events of 1 to 7 days, and in Search campaigns apply only with Target CPA or Target ROAS; Google says to use them only for major conversion-rate changes ([Google Ads Help](https://support.google.com/google-ads/answer/10369906)). A small grooming account on Maximize conversions with no target cannot use them and does not need them.
- Automated rules (Tools > Bulk actions > Rules; model knowledge, menu name not re-verified) can raise or lower a budget on a date. Useful for the fixed calendar below; not for the weekly capacity check, which needs your calendar.

**Local Services Ads / pay-per-lead Performance Max**

- Levers are budget, ad schedule, service types and service area. Bidding is automated ([local-services-ads-and-ai.md](local-services-ads-and-ai.md)).
- When full, prefer narrowing the schedule and trimming service types to "full groom" over pausing outright. A full pause and restart may cost visibility for some days (practitioner reports; unsourced).
- When empty, add back the lower-ticket service types (nail trim, bath) only if those slots would otherwise be idle.

**Meta**

- Leave any always-on campaign alone. Create a separate short campaign for the gap with a fixed end date and its own creative naming the open days. That avoids restarting learning on the main campaign.
- Meta leads arrive slower and book at a lower rate, so start a gap campaign when the 14-day rate drops below 70%, not when this week looks empty.

**Nextdoor and Yelp**

- Too small and too slow to steer weekly. Set them by season, not by week.

## The fixed calendar

Typical US pattern (model knowledge; unsourced; verify with your own last 24 months):

| Period | Demand | Ad action | Start the change |
|---|---|---|---|
| Jan 2 to mid-Feb | Lowest of the year | Base + 20 to 40%; first-groom and "new year, new groomer" offers | Raise budget Dec 26, if the next 14 days are under 70% full, so leads land in the first January week |
| Mid-Feb to March | Recovering | Base | |
| April to June | Shedding season, puppies from winter litters, pre-summer shave-downs | Base; de-shed and puppy creative; watch capacity weekly | |
| July to August | Uneven: vacations, heat | Follow the rule table | |
| September | Dip after school starts | Base + 20% for two to three weeks | |
| October to mid-November | Building | Base, tapering | Start holiday booking messages by SMS, not ads, to clients who agreed to marketing texts |
| Thanksgiving week and Dec 1 to 23 | Peak; most salons full | 0 to 50% of base | Cut by Nov 10 for Thanksgiving, by Nov 25 for December |
| Dec 24 to Jan 1 | Closed or quiet | Paused, then see first row | |

Marketing calendar detail: [annual-calendar.md](../../../03-pet-marketing/seasonal-and-holiday-campaigns/annual-calendar.md), [holiday-rush-playbook.md](../../../03-pet-marketing/seasonal-and-holiday-campaigns/holiday-rush-playbook.md), [slow-season-fillers.md](../../../03-pet-marketing/seasonal-and-holiday-campaigns/slow-season-fillers.md).

One exception: a business in its first year, or a van with a new route day, is not full in December. Keep ads on and advertise the fact: "Still have holiday openings" is a strong message when every competitor is booked.

## Weather

All unsourced practitioner observations. Log your own cancellations against weather for one season before automating anything.

| Weather | What tends to happen | Ad response |
|---|---|---|
| First warm week of spring | Calls for shave-downs and de-shedding jump | Have the de-shed ad ready to unpause; do not raise budget if already above 85% |
| Several rainy, muddy days | Bath and tidy demand rises for the following week | Salon: unpause a "bath and brush" ad if under 70% |
| Heat wave | Mobile: generator and van-temperature limits shorten the day; some owners want short clips | Mobile: reduce budget to match the shorter day. Do not advertise shave-downs for double-coated breeds you would advise against |
| Snow, ice, storm warnings | Cancellations and no-shows; mobile cannot run the route | Pause pay-per-lead and call-based ads for the affected days (you pay for calls you cannot serve). Text the waitlist when roads clear, and ask about any health change or bite before confirming |
| Long holiday weekend with good weather | Many clients travel | Expect a soft following Tuesday to Thursday; run the gap message |

Do not build weather-triggered automation for a single location. A 30-second look at the forecast on Monday is enough.

## The weekly prompt

Export next week's and the following week's appointments from your grooming software (date, start, end, groomer, service, new or existing client) and paste them in. Remove client names and phone numbers first; the assistant needs none of them.

```
You are helping a pet grooming business decide next week's ad budget from
its calendar. Be concrete and conservative.

BUSINESS: [SALON / MOBILE], [N] groomers. Grooming hours per groomer per
day: [HOURS]. Days open: [DAYS]. Groomers off in the next 14 days: [LIST].
BASE DAILY AD BUDGETS: Google Search $[X], pay-per-lead $[Y], Meta $[Z].
CURRENT DAILY BUDGETS: Search $[ ], pay-per-lead $[ ], Meta $[ ].
BREAK-EVEN CAC: $[ ]. LAST 30 DAYS CAC BY CHANNEL: [ ].
MISSED PAID CALLS LAST WEEK: [N] of [N].
FORECAST OR EVENTS: [E.G. SNOW THURSDAY, SCHOOL HOLIDAY, STAFF TRAINING].
RULE TABLE:
 95%+ full: Search pause or 25%; pay-per-lead -50% and narrow hours; Meta pause.
 85-95%: Search 50%; pay-per-lead base; Meta pause.
 70-85%: all base.
 50-70%: Search and pay-per-lead base +20%; Meta 14-day gap campaign.
 under 50%: +20% now, +20% next week if still under 50%; check lead handling.
 Never raise any budget by more than 20% in one step. Cuts follow the table.
APPOINTMENTS, NEXT 14 DAYS: [PASTE EXPORT, NO CLIENT NAMES OR PHONES]

Do this:
1. Compute bookable hours and booked hours for each of the next 14 days
   and for the 14 days in total. Show the table and the forward fill rate.
2. Name the three emptiest day-and-groomer blocks and the fullest days.
3. Apply the rule table. Give the new daily budget for each channel, the
   percent change from current, and any ad schedule change.
4. If missed paid calls are above 15%, say so first and recommend fixing
   that before any increase.
5. Write one 30-character headline and one 90-character description that
   advertise the specific open days, using only facts I gave you. The
   description says "We ask a few health questions first."
6. Write a text of up to 300 characters for gaps in the next 3 days, since ads
   cannot fill those. Start with [BUSINESS NAME], ask "Any health change
   or bite since last visit? We'll confirm once you reply", say "If your
   pet is unwell, please call your vet instead" and end with "Reply STOP
   to opt out". It goes only to clients with marketing-text consent and no opt-out,
   10am-7pm Monday to Saturday, never on a legal holiday.
7. List anything you assumed. If the export looks incomplete, stop and say so.
```

Apply the changes yourself. An assistant should propose; you approve and click. If you later connect an agent to the ad account, keep a human approval step on any budget increase ([../agentic-marketing-workflows/](../agentic-marketing-workflows/)).

## Worked example

Three-groomer salon. Base: Search $15 a day, pay-per-lead $12 a day. Ticket $75, contribution per groom $31.25, target CAC $55 ([revenue-impact.md](revenue-impact.md)).

**Monday in late January.** Bookable 210 hours in the next 14 days; booked 126. Forward fill rate 60%. Tuesdays and Wednesdays are 40% full.

- Rule: 50% to 70%. Search to $18, pay-per-lead to $14.40, plus a Meta gap campaign at $10 a day for 14 days.
- Extra spend over two weeks: ($3 + $2.40 + $10) × 14 = $216.
- At a blended $55 to $70 CAC, that is 3 to 4 extra new clients. Their first visits bring $225 to $300 in revenue; over 12 months, 3.25 expected visits each brings $730 to $975, or $305 to $405 of contribution against the $216 spent. The empty hours they fill had no other buyer.
- Same Monday, a free action: text 40 lapsed clients who agreed to marketing texts about Tuesday and Wednesday openings. If 4 book, that is $300 of revenue ($125 of contribution) this week with no ad spend. Do this first.

**Monday, December 7.** Booked 204 of 210 hours: 97%.

- Rule: 95% or more. Search paused, pay-per-lead cut to $6 a day and limited to 9 to 4.
- Saved over two weeks: about $15 × 14 + $6 × 14 = $294.
- What the saving avoids: paying about $25 a lead for callers who must be told "we're full until January", and the bad first impression that goes with it.
- On December 26, check the next 14 days. If they are under 70% full, restore base + 20% by hand for the January soft patch.

Across a year, a salon that pauses for roughly five full weeks and runs 20% over base for roughly ten soft weeks spends no more in total than a flat budget would, and buys its leads in the weeks it can serve them.

## How a groomer makes money with this

- Compute the forward fill rate every Monday. It takes five minutes from the calendar, or one paste into the prompt above.
- Move budget in 20% steps according to the rule table, and pause when you are at 95%. Paying for leads you cannot seat is the cleanest waste in the account.
- Fill gaps inside three days with texts to the waitlist and to lapsed clients who agreed to marketing texts and have not opted out (10 am to 7 pm, Monday to Saturday, no legal holidays), not ads. Use ads for the gaps one to two weeks out.
- Set calendar reminders now: cut by November 10 and November 25; on December 26 raise only if the next 14 days are under 70% full.
- Advertise the open days by name. "Tuesday and Wednesday openings this week" outperforms a general ad when the goal is a specific empty block (unsourced practitioner observation; test it against your standard ad).
- Before any increase, check missed calls and reply times. An empty book with a ringing phone is a staffing problem that more budget makes more expensive.
