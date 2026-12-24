---
title: Operations prompts - SOPs, scheduling, records, checklists and weekly review
domain: ai
type: prompt-library
angle: operations-prompts
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: capacity
related: [_overview.md, setup-prompts.md, finance-and-pricing-prompts.md, hiring-and-training-prompts.md, ../ai-x-pet-grooming/ai-booking-and-scheduling/_overview.md, ../ai-x-pet-grooming/ai-staff-training-and-sops/_overview.md, ../ai-x-pet-grooming/mobile-route-optimization/_overview.md, ../ai-x-pet-grooming/ai-receptionist-and-phone/_overview.md, ../no-code-workflows/setup-and-tools.md, ../data-and-integrations/_overview.md, ../risks-and-compliance/privacy-and-client-data.md, ../../02-pet-grooming/capacity-scheduling/capacity-math-dogs-per-day.md, ../../02-pet-grooming/capacity-scheduling/overbooking-and-buffer-rules.md, ../../02-pet-grooming/hiring-training-retention/onboarding-and-sops.md, ../../02-pet-grooming/safety-animal-handling/common-injuries-and-prevention.md, ../../02-pet-grooming/daily-operations-sops/groom-workflow-step-by-step.md, ../../02-pet-grooming/daily-operations-sops/opening-closing-checklists.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Operations prompts

Sixteen prompts for running the shop: getting procedures out of your head, building a tighter day, cleaning up records, and reviewing the week. They assume your PROFILE and POLICIES blocks from [setup-prompts.md](setup-prompts.md).

What a chat tool is and is not good at here:

| Works well | Works poorly |
|---|---|
| Turning a spoken ramble into a written SOP or checklist | Knowing your state's sanitation or licensing rules (verify locally) |
| Spotting gaps and patterns in a schedule or export you paste in | Live scheduling: it cannot see or change your calendar unless connected |
| Standardising messy notes | Driving-time routing: it estimates badly; use a maps or routing tool ([mobile-route-optimization](../ai-x-pet-grooming/mobile-route-optimization/_overview.md)) |
| Drafting agendas, incident reports, vendor comparisons | Arithmetic on long lists unless it uses its data-analysis feature; ask it to show the working |

Before pasting any export, strip contact details (SET-14 in [setup-prompts.md](setup-prompts.md); rules in [privacy-and-client-data.md](../risks-and-compliance/privacy-and-client-data.md)).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## Procedures

### OPS-01 SOP from a voice ramble

**Feed in:** talk through the task for 3-5 minutes with voice dictation. **Good output:** numbered steps a new bather could follow alone, with safety points and "done when" checks, and a list of what you forgot to say.

```
I am going to describe how we do [TASK, e.g. check-in of a new dog] the way I would explain it to a new hire. Turn it into a standard operating procedure.

Format: purpose in one sentence; who does it; tools and products needed; numbered steps, one action each, in the order I gave; safety points marked where they apply; how you know the task is done correctly; common mistakes. Keep my actual method and my product names. Do not add steps I did not describe. Instead, finish with a list of questions about anything that seems missing or unsafe so I can fill the gaps.

MY DESCRIPTION: [DICTATE]
```

### OPS-02 Opening and closing checklists

**Feed in:** what happens at open and close, equipment list. **Good output:** two one-page checklists with tick boxes, grouped by area, each under 10 minutes.

```
Write an opening checklist and a closing checklist for my [SALON / VAN / HOME STUDIO]. Equipment: [TUBS, DRYERS, TABLES, KENNELS, CLIPPERS, WASHER, GENERATOR, WATER TANKS]. Group items by area, use tick boxes, keep each item under ten words, and mark the three safety-critical items in each list (for example kennel latches, dryer filters, blade temperature, door or gate). Each list should take under ten minutes.
```

### OPS-03 Cleaning and sanitation schedule

**Feed in:** your products and surfaces. **Good output:** a daily/weekly/monthly table with product and contact time columns left for you to confirm from the label. Disinfectant contact times and any state rules must come from the label and your regulator, not the AI.

```
Build a cleaning and disinfection schedule: tasks after every dog, daily, weekly and monthly, for tubs, tables, kennels, tools, floors, dryers and filters, towels and laundry, and waiting area. Columns: task, frequency, who, product, contact time, initials. My products: [LIST]. Leave contact time blank for me to fill from each product label, and add a note listing which items I should check against local or state rules.
```

### OPS-04 Incident report

Care for the pet, get a vet, and phone the owner and then the insurer first. **Feed in:** what happened, in your words, the same day. **Good output:** a factual timeline with no opinions, ready to file and send to your insurer.

```
Write an incident report from my account below. Sections: date, time, location; people and pet involved (first names only); what happened in time order; injuries or damage observed; immediate actions; who was told and when; follow-up needed. Factual statements only, written in the past tense, with no opinions about fault. List any detail an insurer would ask for that I have not given.

ACCOUNT: [DICTATE]
```

### OPS-05 Emergency plan

**Feed in:** your premises, nearest emergency vet, staff count. **Good output:** one page per scenario with who does what in the first five minutes, and blanks for phone numbers. First-aid content must be checked against a pet first-aid course; see [first-aid-and-cpr.md](../../02-pet-grooming/safety-animal-handling/first-aid-and-cpr.md).

```
Draft one-page emergency action sheets for my business for: a dog escapes, a dog bite to staff, a pet collapses or overheats, a cut needing a vet, fire or power failure, and (mobile) vehicle breakdown with a dog on board. For each: first five minutes step by step, who does what with [NUMBER] staff on site, who to phone (leave blanks), what to record. For a hurt or ill pet the order is: care, vet, phone the owner, then the insurer. For overheating: stop, move the pet somewhere cool, cool it with running water, go to a vet. For a bite to a person: wash with soap and running water for at least 15 minutes, see a doctor the same day, and ask the health authority about reporting before the dog goes home. Keep medical steps to basic first response and tell me which parts I must confirm with a vet or a pet first-aid course.
```

## Scheduling and capacity

### OPS-06 Review tomorrow's schedule

**Feed in:** tomorrow's appointments with breed, service and groomer. **Good output:** flagged clashes and a reordered day with reasons. Rules of thumb in [overbooking-and-buffer-rules.md](../../02-pet-grooming/capacity-scheduling/overbooking-and-buffer-rules.md).

```
Here is tomorrow's schedule. My typical times: [SMALL BATH 45 MIN, SMALL FULL GROOM 90, DOODLE 150, LARGE DE-SHED 120 - EDIT]. We have [NUMBER] groomers, [NUMBER] bathers, [NUMBER] tubs and [NUMBER] kennels.

Point out: overlaps on tub or dryer, any groomer over capacity, large or difficult dogs stacked together, first-time dogs with no buffer, and gaps of 30 minutes or more. Suggest a better order and say which gap could take a bath-only or nail walk-in, once bites, health, age and vaccines have been checked. Show the timeline per groomer.

SCHEDULE: [PASTE: TIME, PET FIRST NAME, BREED, SERVICE, GROOMER, NOTES]
```

### OPS-07 Capacity gap analysis

**Feed in:** four weeks of appointment counts by day and groomer. **Good output:** utilisation per day, the cheapest gaps to fill, and dollar value of filling them. Method in [capacity-math-dogs-per-day.md](../../02-pet-grooming/capacity-scheduling/capacity-math-dogs-per-day.md).

```
Below are my appointments for the last four weeks by day and groomer. Each groomer can do about [X] dogs a day. Calculate utilisation by weekday and by groomer, show the working, and identify the three recurring gaps. For each gap estimate the monthly sales if filled at my average ticket of $[X], and what I would keep at $[Y] a dog after groomer pay, supplies and card fees, and suggest the most suitable way to fill it (move standing appointments, bath-only slots, a weekday offer, a waitlist). Tell me if the data is too thin to conclude anything.

DATA: [PASTE]
```

### OPS-08 Standing-appointment plan

**Feed in:** anonymised list of regulars with breed and usual interval. **Good output:** proposed fixed slots that spread heavy dogs across the week.

```
I want my regulars on standing appointments. Here are [NUMBER] regular pets with breed, service, usual interval in weeks and preferred days. Propose a repeating schedule that spreads long grooms across the week, keeps each groomer under [X] hours of table time a day, and leaves [X] slots a week open for new clients. Show it as a table by week for an eight-week cycle and list the clients whose preferences clash.

LIST: [CLIENT ID, BREED, SERVICE, INTERVAL, PREFERRED DAYS]
```

### OPS-09 Mobile day planner

**Feed in:** stops by ZIP or neighbourhood, service lengths, constraints. **Good output:** a sensible grouping by area and a day outline. Check drive times in a maps app; the model's distances are guesses.

```
I run a mobile grooming van based in [AREA]. Here are the appointments I need to place this week with neighbourhood or ZIP, service length and any time restrictions. Group them into days by area so I am not crossing town, put long grooms early, and keep each day to [X] dogs and [X] hours including about [X] minutes between stops. You cannot measure real drive times, so list the legs I should check in a maps app and tell me which clients I should ask to move to a different zone day.

STOPS: [PASTE]
```

### OPS-10 Holiday and peak-season plan

**Feed in:** last year's December (or summer) numbers, staff availability. **Good output:** a week-by-week plan: booking cut-off dates, client messages to send, extended hours, limits on new clients.

```
Plan my [HOLIDAY / SUMMER] peak. Last year: [BOOKINGS PER WEEK, WHEN WE SOLD OUT, PROBLEMS]. This year's staff availability: [DETAILS]. Give a week-by-week plan starting eight weeks out: when to tell regulars to book, when to stop taking new clients, whether extended hours pay for themselves at my average ticket of $[X] and labour cost of $[X] an hour, a waitlist process, and a rule for how many matted or first-time dogs I accept per day in peak weeks.
```

## Records and data

### OPS-11 Standardise grooming notes

**Feed in:** a batch of your shorthand notes, pet first names only. **Good output:** the same facts in a fixed format; nothing added.

```
Rewrite each of these grooming notes into my standard format: Blade/guard and length | Style notes | Behaviour | Health observations | Products | Time taken | Next time. Use only what each note says, leave a field as "-" when I did not record it, and keep my blade and guard-comb terms exactly. Then list which fields I most often forget to record.

NOTES: [PASTE]
```

### OPS-12 Find lapsed and at-risk clients in an export

**Feed in:** anonymised export: client ID, pet, breed, first visit, last visit, next appointment, visit count, average spend, usual interval in weeks if your software has it. Remove pets that have died first. **Good output:** counted segments with rules stated, and the value of each. Then use MKT-09 in [marketing-prompts.md](marketing-prompts.md), only for the clients on the list who agreed to marketing texts and have not opted out: check that in your software right before sending.

```
This is an export of my clients with identifying details removed. Today is [DATE]. Segment the list: active and on schedule; overdue (no next appointment and past 1.5 times their usual interval; if that column is blank, estimate it as days from first to last visit divided by visits minus one, and say so); lapsed (past [X] weeks); one-visit-only. State the rule you used for each, count each segment, total the yearly spend each segment represents, and list the client IDs in the overdue and lapsed groups sorted by past spend. Show your working and tell me about any rows you could not classify.

EXPORT: [ATTACH OR PASTE]
```

### OPS-13 Knowledge sheet for an AI receptionist or chat widget

**Feed in:** PROFILE, POLICIES, FAQ BANK, menu. **Good output:** a structured sheet with "always", "never" and "hand off to a human when" rules. Vendor choice and setup in [ai-receptionist-and-phone](../ai-x-pet-grooming/ai-receptionist-and-phone/_overview.md).

```
Turn my PROFILE, POLICIES, menu and FAQ BANK into a knowledge sheet for an AI phone or chat assistant that answers when we cannot. Sections: greeting that says it is an automated assistant and, for phone calls that are recorded, that the call is recorded; facts it can state; how to quote (ranges only, with the condition that the groomer confirms after seeing the coat); booking information to collect, always including bites, health problems, age and vaccines for a new client or new pet, with no time offered until a person has read the answers; things it must never do (diagnose, promise a finish time, a refund or a payment, charge a fee, quote outside the menu, accept aggressive-dog bookings without a human); and the situations where it takes a message and flags a human urgently (complaint, lost pet, bite, a pet that has died, a request to stop calls or texts). If a caller describes a hurt or ill pet (trouble breathing, collapse, seizure, cannot stand, bleeding, eye injury, swollen belly, overheating, sudden lameness, or any other sign of illness), or a mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots, it offers no time, says to call a vet or emergency vet now, connects or alerts a person at once, and gives no advice of its own. If a visit is cancelled because the pet is ill, it says to call the vet, no charge, offers no new date and passes it to a person. Before booking an existing client it asks "any change in health, or any bite, since last time?" Write it as plain instructions.
```

## Running the business

### OPS-14 Weekly review

**Feed in:** eight numbers from your software. **Good output:** what changed, why it probably changed, three actions for next week. Under 200 words.

```
My numbers for last week and the week before: grooms completed, revenue, average ticket, new clients, rebooked-at-checkout rate, no-shows and late cancels, add-on attach rate, open slots unfilled. Tell me in under 200 words what changed, the most likely reasons, and three specific actions for this week, each with the number it should move. Ask me for context where a number is ambiguous instead of guessing.

LAST WEEK: [NUMBERS]   WEEK BEFORE: [NUMBERS]
```

### OPS-15 Team meeting agenda and recap

**Feed in:** topics and time available; afterwards, your rough notes, without client names or private staff matters. **Good output:** a timed agenda; later, a recap with owner and due date per action.

```
Plan a [20]-minute team meeting. Topics: [LIST]. Give a timed agenda that starts with one win, covers one number from last week, handles the topics in priority order, and ends with who does what by when. After the meeting I will paste my notes; turn them into a recap of decisions and a table of action, owner, due date.
```

### OPS-16 Compare vendors or tools

**Feed in:** what you need and the quotes or plan pages you have, pasted in. **Good output:** a comparison built only from what you pasted, the questions to ask each vendor, and a cost per month at your volume. Price truth lives in [tools-landscape](../tools-landscape/_overview.md); framework in [build-vs-buy](../build-vs-buy/_overview.md).

```
I am choosing a [TOOL TYPE, e.g. grooming software, AI receptionist, card processor]. My needs: [LIST, WITH MUST-HAVES]. My volume: [APPOINTMENTS, CALLS, STAFF PER MONTH]. Below is what each vendor sent or publishes. Compare them using only this material: a table of needs against vendors, the true monthly cost at my volume including per-use fees, contract terms, and what is unclear. Write five questions to ask each vendor. Do not rely on your memory of these products; it may be out of date.

VENDOR INFORMATION: [PASTE]
```

Source material to feed these prompts: the [groom workflow step by step](../../02-pet-grooming/daily-operations-sops/groom-workflow-step-by-step.md) and the [opening and closing checklists](../../02-pet-grooming/daily-operations-sops/opening-closing-checklists.md).

## How a groomer makes money with this

- **OPS-06 and OPS-07 find hidden capacity.** For a 3-groomer salon doing ~$35,000 a month at a $78 ticket, filling two recurring gaps a week per groomer is 6 x 4.3 x $78 = about $2,000 a month in sales, about $800 kept after commission and supplies (unsourced estimate), with no new staff.
- **OPS-12 feeds win-back.** The export analysis takes 15 minutes and produces the list from which MKT-09 texts the opted-in clients. Without the list the campaign never gets sent.
- **OPS-01 cuts training time.** Ten SOPs written in an afternoon by dictation shorten a new bather's ramp. One week saved at $17 an hour and 35 hours is about $600 per hire, plus fewer mistakes (unsourced estimate).
- **OPS-09 saves drive time.** A mobile groomer at $110 a groom who saves 45 minutes a day by zoning days can add about two grooms a week: 2 x $110 x 48 weeks = about $10,500 a year in sales, $9,000 after fuel, supplies and card fees (unsourced estimate).
- **OPS-14 takes ten minutes** and is the habit that makes every other number in this library visible. Put it on the calendar for Monday morning.
