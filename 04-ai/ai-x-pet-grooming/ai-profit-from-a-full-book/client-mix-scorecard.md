---
title: "Score every client by contribution per hour with AI"
domain: ai
type: ai-profit-from-a-full-book
angle: client-mix-scorecard
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: capacity
related: [_overview.md, fundamentals.md, reprice-move-or-let-go.md, ../../ai-x-marketing/ai-personalization-and-segmentation/llm-segmentation-from-a-csv.md, ../../risks-and-compliance/privacy-and-client-data.md, ../../data-and-integrations/export-and-cleanup.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Client mix scorecard

One afternoon, one spreadsheet, a ranked list of every client by what an hour with them leaves you.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## Step 1: get the data

You need one row per appointment for the last 12 months: client ID, pet ID, breed, weight or size, service, price paid before tip, status, booked start and end. Real start and finish times are better than booked ones. If your software does not store them, time dogs for three weeks and use an average per dog type.

Take out names, phones, emails and addresses. Keep the client ID so you can match names afterwards in your own file. Why, and which account settings to check: [privacy and client data](../../risks-and-compliance/privacy-and-client-data.md).

## Step 2: run the prompt

Use an assistant that runs code on uploaded files ([setup](../../ai-x-marketing/ai-personalization-and-segmentation/llm-segmentation-from-a-csv.md)).

```
You are analysing appointments for a fully booked grooming business.
Use code for every number. Do not estimate missing values; list those rows.

File: appointments.csv. Columns: client_id, pet_id, breed, size, service,
price, status, booked start and end, actual start and end if I have them.
Use the last 12 months to [DATE].
I keep [43]% of the price of a groom after commission, card fee and supplies.
Changeover per dog: [10] minutes, unless already in the times.

For each client_id calculate:
1. completed visits, revenue excluding tips, average price
2. minutes blocked per visit = actual minutes if present, otherwise booked
   minutes; say which was used; then add changeover
3. overrun = average actual minus booked minutes, where both exist
4. kept_visit_rate = completed / (completed + no-show + late cancel)
5. contribution_per_hour = revenue x share kept / total hours blocked
6. adjusted_per_hour = contribution_per_hour x kept_visit_rate
7. usual gap in days between visits

Then:
A. Show the whole-book contribution per hour.
B. Show the same by breed group and service, with visit counts.
C. Rank clients by adjusted_per_hour. Give quintiles, and list the lowest 20 with the main reason
   for each: price, minutes, overrun, or missed visits.
D. For each of those 20, the price that would reach the whole-book average.
E. Mark any client with fewer than 3 visits "too few to judge".
Reconcile: my software says [N] completed visits and $[X]. Show the gap.
```

## Step 3: check it before you believe it

- Totals match your software to within 1%.
- Work out three clients by hand: one top, one middle, one bottom.
- Families with two dogs in one slot are counted once for time. Models often double the minutes.
- Discounts, prepaid packs and gift cards are at the value you received.
- The bottom of the list is not simply every new client.

## Step 4: add what the data cannot see

Read the bottom 20 and add one word to each: *keep*, *fix* or *ask*. Good reasons to keep a low earner:

- An old dog near the end of its life, from a family you have served for years.
- Someone who sends you clients. Check the referral field, not your memory.
- An easy dog in a slot nobody else wants.
- A puppy that will take half the time in a year.

A disability, or an assistance dog, is never a reason to score someone down. Leave such notes out of the file.

## Worked result

From the [home-based example](fundamentals.md#a-worked-book), the book averages $49.14 an hour. Suppose the ranking shows:

| Client | Visits | Price | Minutes blocked | Left per hour | Main reason |
|---|---|---|---|---|---|
| A, mini doodle | 9 | $90 | 150 | $33.84 | Old price, runs long |
| B, Shih Tzu | 8 | $75 | 120 | $35.25 | Pickup runs 35 min late |
| C, Golden | 6 | $75 | 70 | $60.43 | None |
| D, two Yorkies together | 10 | $130 | 140 | $52.37 | None |

A has a price problem. B has a rule problem, and a price rise would miss it. C and D deserve first pick of the calendar. The [next file](reprice-move-or-let-go.md) turns each into an action.

## How often to run it

Twice a year is enough. Run it six to eight weeks before you plan a price change, and again 90 days after.

## How a groomer makes money with this

- Do it once with rough minutes. The bottom 20 rarely changes much when the times get better, but check before you act on a name.
- Fix one cause per client: price, minutes, or missed visits.
- Give the top fifth something that costs nothing: first choice of holiday dates and standing slots.
