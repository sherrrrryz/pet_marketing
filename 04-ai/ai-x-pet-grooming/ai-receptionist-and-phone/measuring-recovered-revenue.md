---
title: Measuring recovered revenue from an AI receptionist
domain: ai
type: ai-receptionist-and-phone
angle: measuring-recovered-revenue
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [_overview.md, missed-call-economics.md, setup-playbook.md, mistakes-and-failure-modes.md, vendor-comparison.md, ../../cost-and-roi/measurement-plan.md, ../../cost-and-roi/roi-formulas.md, ../../ai-x-marketing/ai-marketing-analytics-and-reporting/call-tracking-and-conversation-intelligence.md, ../../no-code-workflows/weekly-report.md, ../../../01-marketing/customer-lifetime-value-unit-economics/clv-calculation.md, ../../../01-marketing/customer-lifetime-value-unit-economics/cac-and-payback.md, ../../../01-marketing/booking-funnel/funnel-map-and-leak-audit.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Measuring recovered revenue

Vendor dashboards report calls answered and minutes used. Neither is money. This file gives a method a non-technical owner can run in a spreadsheet in 20 minutes a month to answer one question: did the agent bring in more than it cost? The benchmarks here are targets to set for yourself, not industry data; no published grooming benchmarks for AI-answered calls were found.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## The funnel to measure

```
Calls reaching the agent
  -> real callers (minus spam, hang-ups under 10 seconds)
    -> booking-intent calls (new and existing)
      -> next step delivered (link texted / slot booked / callback promised)
        -> appointment booked
          -> appointment showed and paid
            -> second visit booked (new clients)
```

Each arrow is a place revenue leaks. Measure all of them for the first two months, then drop to the five core metrics.

## Core metrics

| Metric | Formula | Starting target (set your own) |
|---|---|---|
| Coverage | AI-answered calls / calls that would have been missed | 95%+; below that, forwarding is misconfigured |
| Real-call share | (AI calls - spam - instant hang-ups) / AI calls | Varies; tells you how much of the bill is waste |
| Capture rate | Calls with complete intake (name, phone, dog, request) / booking-intent calls | 85%+ |
| Call-to-booking rate | Appointments booked within 14 days / booking-intent calls | 40-60% for link-by-text (unsourced working target) |
| New clients won | New clients who showed and paid, first contact via AI call | The number that pays the bill |
| Cost per new client | Monthly agent cost / new clients won | Under 25% of your expected first-year client value (see [cac-and-payback.md](../../../01-marketing/customer-lifetime-value-unit-economics/cac-and-payback.md)) |
| Escalation rate | Calls transferred or marked urgent / real calls | 5-15%; much higher means the knowledge base is thin |
| Promise-kept rate | Callbacks made within the promised time / callbacks promised | 100% |
| Error rate | Calls with a wrong fact, wrong price or missed rule / calls reviewed | Under 5% after month one |
| Caller drop-off | Callers who hang up within 15 seconds of the greeting / real calls | Watch the trend; a spike after a greeting change means revert |

## The tracking sheet

One row per AI-answered call. If your vendor supports Zapier or webhooks, the first nine columns can fill automatically ([setup-playbook.md](setup-playbook.md)); the last five columns are filled by hand at the weekly review.

```
Date | Time | Caller phone | Open hours or after hours | Call type
(NEW BOOKING / EXISTING / QUESTION / URGENT / SPAM) | Dog / breed |
Tag (MATTING / BEHAVIOUR / VACCINE / PUPPY / QUOTE / WAITLIST) |
Next step promised | Price range quoted |
Booked? (Y/N, date) | Showed? (Y/N) | Ticket $ | New client? (Y/N) |
Notes (error, complaint, lesson)
```

## Attribution: matching calls to money

**Step 1: match by phone number.** Once a week, search each NEW BOOKING caller's phone number in your grooming software. If a client record exists with a first appointment dated after the call, mark Booked = Y and copy the appointment date and ticket.

**Step 2: apply a 14-day window.** Count a booking as agent-attributed if it was made within 14 days of the AI call. Longer than that, something else probably did the work.

**Step 3: classify existing-client calls honestly.** An existing client who reached the agent and rebooked would mostly have rebooked anyway. Count these at a fraction.

**Step 4: compute three versions.**

| Version | What counts | Use it for |
|---|---|---|
| Conservative | New clients only, first visit ticket only | Deciding whether to keep paying |
| Expected | New clients at expected first-year value (see [missed-call-economics.md](missed-call-economics.md)) + 10% of existing-client bookings | Comparing with other marketing spend |
| Generous | All bookings from AI calls at ticket value | Do not use; it is the vendor's number |

## Worked example: month two at a two-groomer salon

Agent cost: $129. Ticket $78. Expected first-year value of a new client $293.

| Funnel step | Count |
|---|---|
| Calls reaching the agent | 52 |
| Spam and instant hang-ups | 11 |
| Real calls | 41 |
| Booking-intent: new clients | 10 |
| Booking-intent: existing clients | 14 |
| New clients booked within 14 days | 5 |
| New clients who showed and paid | 4 |
| Existing clients booked | 11 |

- **Conservative:** 4 x $78 = $312 of revenue, about $134 after groomer pay and supplies (43% kept). Return on contribution: 1.0 times cost.
- **Expected:** 4 x $293 + 10% x 11 x $78 = $1,172 + $86 = $1,258 of revenue, about $541 of contribution. Return on contribution: 4.2 times cost.
- **Cost per new client:** $129 / 4 = $32, about 11% of expected first-year value.
- **Call-to-booking rate, new clients:** 5 / 10 = 50%.
- **Show rate:** 4 / 5 = 80%. One no-show is worth chasing; see [../no-show-prediction-and-prevention/](../no-show-prediction-and-prevention/_overview.md).

Decision: keep. The conservative number only just covers the fee; repeat visits carry the return, so check that these clients rebook. Neither figure subtracts new clients who would have rung back or booked online anyway; the checks below do.

## Is it truly incremental? Two cheap checks

The hard question is what would have happened without the agent. Two methods a small shop can use:

1. **Before and after.** Compare new clients per month whose first contact was a phone call, for the 3 months before and the 3 months after launch. Adjust for season by comparing with the same months last year if you have them. Grooming demand peaks before major holidays and in spring and summer shedding season (unsourced, widely observed), so do not compare November with January.
2. **Voicemail baseline.** From your day-1 audit you know how many new clients a month came from voicemail callbacks. If voicemail used to yield 1 a month and AI-answered calls now yield 4, the incremental gain is 3.

A formal on/off test (agent on alternate weeks) gives the cleanest answer but costs you bookings during off weeks; it is only worth it for multi-location groups, which can compare matched locations instead.

## Tracking calls from ads and listings

If you pay for calls (Local Services Ads, Google Ads call extensions, directory listings), record the source on each row where known. A call-tracking tool shows which source produced each call, and CallRail sells its Voice Assist agent with or without tracking ([CallRail](https://www.callrail.com/voice-assist)). The metric that matters is cost per new client by source, counting AI-answered and human-answered calls together. More: [../../ai-x-marketing/ai-marketing-analytics-and-reporting/call-tracking-and-conversation-intelligence.md](../../ai-x-marketing/ai-marketing-analytics-and-reporting/call-tracking-and-conversation-intelligence.md).

## Quality review: five transcripts a week

Pick five at random plus every call tagged URGENT or BEHAVIOUR. Score each:

```
[ ] Greeting clear, AI disclosed
[ ] Intent understood in the first exchange
[ ] Facts correct (hours, price range, policy)
[ ] Hurt or ill pet: "call your vet now" said first, and no time or link offered
[ ] Edge-case rule followed and tagged
[ ] Phone number confirmed
[ ] Clear next step with a time
[ ] Summary accurate
[ ] Would I be happy if a 10-year client heard this call? (Y/N)
```

Every "no" becomes a knowledge-base edit that day.

## Monthly review prompt

Export the month's rows (remove last names, phone numbers and addresses first) and paste into a general AI assistant:

```
You are helping me review my grooming salon's AI phone receptionist.
Below are this month's call log rows with personal details removed.
My agent costs $[COST] per month. My average ticket is $[TICKET] and I keep
[43]% of it after groomer pay, supplies and card fees. I value a new client at
$[FIRST-YEAR MONEY KEPT] in the first year, already after those costs.

1. Build the funnel: total calls, real calls, booking-intent (new / existing),
   booked, showed. Give each conversion rate.
2. In money kept, not ticket revenue, calculate conservative return
   (new-client first tickets x the share I keep) and expected return (new
   clients x first-year money kept + 10% of existing-client bookings x the
   share I keep). Divide each by the monthly cost.
3. List the top 5 questions the agent could not answer, with a suggested
   knowledge-base line for each (mark any fact I need to confirm).
4. List every call where a rule was broken (exact price given, health advice, no
   handoff or no "call your vet" on an urgent call, a time or link given before the
   health and bite questions). Put any hurt or ill pet at the very top of your reply.
5. Tell me by hour and weekday when AI-answered calls peak, and what that suggests
   about staffing or forwarding rules.
6. Recommend: keep as is, change scope (after-hours only / all calls), change
   plan tier, or cancel. Give the reasoning from the numbers only.
Do not invent data. If a field is blank, say so.

[PASTE ROWS]
```

## Keep, change or cancel

| Result after 60 days (returns in money kept) | Action |
|---|---|
| Expected return 3x or more | Keep; widen coverage only if the conservative return is also above 1x |
| Expected return 1-3x | One 30-day fix of capture rate and callback promises; cancel if it is still under 3x |
| Expected return under 1x, low call volume | Cancel; switch to text-back |
| Expected return under 1x, high volume but low booking rate | Listen to ten calls to learn whether the script or the booking step failed, then cancel; a text-back may still work |
| Complaints from regulars rising | Narrow to after-hours only |
| Book full | Pause or downgrade; revisit when capacity is added |

## How a groomer makes money with this

1. Write down the baseline before launch: missed calls per week and new clients per month from phone.
2. Log every AI-answered call in one sheet and match new-booking callers to paid appointments by phone number each week.
3. Decide on the expected return in money kept (3x keep, 1-3x one 30-day fix, below 1x cancel), and use the conservative number to check that the answer does not rest on the first-year guess.
4. Read five transcripts a week and turn each miss into a knowledge-base line; call-to-booking rate is the lever that moves return without raising cost.
5. Apply the keep, change or cancel table at day 60 and again whenever capacity changes.
