---
title: Midpoint and maintenance visits — a frequency lever between full grooms
domain: ai
type: ai-rebooking-and-winback
angle: midpoint-and-maintenance-visits
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: upsell
related: [_overview.md, rebooking-cadence-by-coat-type.md, ai-timed-triggers.md, message-templates.md, offer-strategy.md, revenue-model.md, standing-appointments-and-closed-books.md, ../ai-upsell-and-add-on-recommendations/_overview.md, ../personalized-pet-owner-messaging/_overview.md, ../../risks-and-compliance/tcpa-and-ai-calls-texts.md, ../../../02-pet-grooming/service-menu/nails-teeth-ears-express-services.md, ../../../02-pet-grooming/service-menu/bath-and-brush-vs-full-groom.md, ../../../02-pet-grooming/recurring-revenue-programs/maintenance-schedule-by-coat.md, ../../../02-pet-grooming/recurring-revenue-programs/bath-packages-and-prepaid-bundles.md, ../../../02-pet-grooming/capacity-scheduling/assistant-bather-leverage.md, ../../../03-pet-marketing/rebooking-and-retention/visit-frequency-programs.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Midpoint and maintenance visits

A midpoint visit is a short, lower-priced appointment that falls between two full grooms: a bath and tidy, a face-feet-fanny trim, or nails. It raises visits per year without asking the client to shorten the full-groom cycle, and most of the work can be done by a bather. The other files in this folder time the full groom; this one times the visit in between.

What each service includes and how to price it is covered in [../../../02-pet-grooming/service-menu/nails-teeth-ears-express-services.md](../../../02-pet-grooming/service-menu/nails-teeth-ears-express-services.md). This file covers who to offer it to, when, with what message, and what it is worth.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## The three midpoint products

| Product | What it is | Time | Working price (state your own) | Best for |
|---|---|---|---|---|
| Nails (trim, or trim and grind) | Nails only, no bath | 10 min | $18-$25 | Every coat type; the only midpoint for short coats |
| Face, feet and fanny (FFF) | Trim around eyes, paw pads and sanitary area, usually no bath | 20-30 min | $30-$45 | Drop coats and doodles in longer trims |
| Bath and tidy | Bath, blow-dry, brush-out, FFF, nails | 45-75 min | 50-65% of the full-groom price | Long-trim curly coats; double coats in shedding season |

Price evidence is thin. Published menus put a nail trim at $12-$30 (sources in the 02 file above). Individual salon booking pages seen in search results list FFF or tidy-ups anywhere from $15 at a national chain to $25-$65 by size at independents (search summaries of single-shop menus, Dec 2026; not a survey and not verified first-hand). The working prices above are an (unsourced estimate) to make the math concrete.

**Per-hour check.** Short visits earn more per hour than full grooms, which is why they are worth scheduling:

```
Nails        $20 in 10 min  = $120 per hour
FFF          $38 in 25 min  = $91 per hour
Full groom   $85 in 90 min  = $57 per hour
```

## Who gets which offer, and when

The offer is timed from each pet's own interval (the "target interval" in [ai-timed-triggers.md](ai-timed-triggers.md)), not from a calendar rule.

| Coat group | Full-groom interval | Midpoint offer | When to schedule it | Reason to give the owner |
|---|---|---|---|---|
| Curly / wool, long or fluffy trim | 4-6 weeks | Bath and brush-out (5-6 week dogs only) | Day 18-21 | Stops mats forming at collar, armpits and ears, so the next groom stays a trim and not a shave |
| Curly / wool, short trim | 6-8 weeks | FFF + nails | Halfway | Eyes clear, feet tidy, sanitary area clean |
| Silky drop coat | 4-8 weeks | FFF + nails | Halfway (about week 3 on a 6-week cycle) | Hair out of the eyes; cleaner rear |
| Wire coat | 6-8 weeks | Nails; optional face tidy | Halfway | Keeps the shape of beard and brows |
| Double coat, long | 6-8 weeks | Nails; deshed bath in spring and fall | Halfway; extra visit during coat blow | Less hair in the house during the shed |
| Double coat, dense | 8-12 weeks | Nails every 4 weeks; deshed in coat blow | Weeks 4 and 8 | Nails; undercoat removal while it is loose |
| Short smooth coat | 8-12 weeks | Nails every 4 weeks | Weeks 4 and 8 | Nails that do not click on the floor or scratch |
| Hairless | 4-6 weeks | None if the owner bathes weekly at home; otherwise a bath | Every 2-4 weeks | Clean, comfortable skin |

Intervals follow the table in [rebooking-cadence-by-coat-type.md](rebooking-cadence-by-coat-type.md). Timing rules are working defaults (unsourced estimate).

**Rules that keep the offer sensible:**

1. Offer only if the full-groom interval is 5 weeks or longer. A dog on a 4-week cycle is already there often enough.
2. Offer only if the next full groom is booked, or book both together. A midpoint with no groom behind it tends to become a replacement for the groom.
3. Do not offer to a pet that is overdue for its full groom. Overdue pets get the due reminder.
4. Skip pets whose notes say the dog is stressed by visits, and seniors for whom more handling is not a kindness.
5. One offer per cycle. If declined twice in a row, stop offering by message and leave it to the conversation at pickup.

## Finding the list

**Spreadsheet.** With one row per pet and columns for last full-groom date (D), target interval in days (E), next booked appointment date (F) and coat group (G):

```
Midpoint date:   =D2 + ROUND(E2 * 0.5, 0)
Offer window:    =AND(TODAY() >= D2 + ROUND(E2*0.5,0) - 10,
                      TODAY() <= D2 + ROUND(E2*0.5,0) - 3,
                      E2 >= 35,
                      OR(F2 = "", F2 > D2 + ROUND(E2*0.5,0) + 10))
```

The window is 3-10 days before the midpoint, so the message arrives in time to book. The last condition skips pets that already have something booked near the midpoint. For short and dense double coats, add a second column for the week-4 and week-8 nail dates.

**LLM prompt (file upload; first delete phones, emails, addresses and gate codes, in the notes too):**

```
Attached: my pet list with last full-groom date, target interval in
days, coat group, next booked appointment and last two groom notes.
Today is [DATE].

Find pets where (a) the interval is 35 days or more, (b) today is 3 to 10
days before the halfway point between the last full groom and the next
one due, (c) nothing is booked within 10 days either side of that
halfway point, and (d) the pet is not overdue for its full groom.

For each, choose the offer from this table by coat group: [PASTE TABLE].
Exclude any pet whose notes mention anxiety, senior frailty, a medical
restriction or "owner declined midpoint". Return: owner first name, pet,
coat group, halfway date, offer, price from my price list [PASTE], and a
one-line reason drawn from the notes (matting at last visit, long nails,
eye hair). If the notes give no reason, leave it blank; do not invent
one. Show me the count per offer type.
```

## Selling it: checkout first, message second

The best time is pickup, when the dog looks its best and the next groom is being booked. The message is for clients who were not asked or said "maybe". It is marketing: text only clients who agreed to marketing texts and have not opted out, 10am-7pm Monday to Saturday, no legal holidays.

**Checkout script**

> "[PET]'s next full groom is [DATE]. About halfway, on [DATE], I'd do a quick face, feet and nails so [his/her] eyes stay clear and the feet don't get shaggy. It's twenty minutes and [PRICE]. Want me to book both? We'll check in about health and any bites before each day."

**Text, drop coat or short-trim doodle**

```
[BUSINESS]: Hi [FIRST NAME], [PET] is about halfway to the next groom on [DATE].
A quick face, feet & nails tidy keeps the hair out of [his/her] eyes
until then: 20 min, [PRICE]. I have [SLOT 1] or [SLOT 2]. Want one? If so,
any change in [his/her] health, or any bite, since last time?
Reply STOP to opt out.
```

**Text, long-trim doodle**

```
[BUSINESS]: Hi [FIRST NAME], to help keep [PET]'s longer coat mat-free until [DATE], I
recommend a bath & brush-out around [MIDPOINT DATE] ([PRICE]). It helps
keep the next groom a trim, not a shave. [SLOT 1] or [SLOT 2]? If yes, any
change in health, or any bite, since last time? Reply STOP to opt out.
```

**Text, short or double coat**

```
[BUSINESS]: Hi [FIRST NAME], it's been 4 weeks since [PET]'s nails were done. Nail
trims are [PRICE], take 10 minutes, no appointment needed [DAYS/HOURS].
Tell us first about any health change or bite.
Reply STOP to opt out.
```

**Text, shedding season (double coats)**

```
[BUSINESS]: Hi [FIRST NAME], [PET]'s undercoat will be letting go over the next few
weeks. A deshed bath now takes most of it out here and not on your sofa.
[PRICE], about [TIME]. [SLOT 1] or [SLOT 2]? Any health change or bite since?
Reply STOP to opt out.
```

For the consent rules, follow [../../risks-and-compliance/tcpa-and-ai-calls-texts.md](../../risks-and-compliance/tcpa-and-ai-calls-texts.md). Not legal advice.

**Bundling.** Selling the pair as one price ("Groom + midpoint tidy: $117, saves $6" on $85 + $38) or as a prepaid pack of four can raise take-up and removes the decision each cycle. Keep the discount to 5% in a commission salon, or 10% if you groom yourself and have empty slots. Clients who already book both on schedule get a perk, such as a fixed slot, not a lower price. Prepaid visits do not expire. Design and breakage are in [../../../02-pet-grooming/recurring-revenue-programs/bath-packages-and-prepaid-bundles.md](../../../02-pet-grooming/recurring-revenue-programs/bath-packages-and-prepaid-bundles.md); prepaid-bundle and auto-renewal rules vary by state, so check locally.

## Who does the work

- **Salon with a bather:** midpoints go to the bather in fixed blocks (for example 12:00-1:00 and Saturday mornings), so groomers are not pulled off haircuts. See [../../../02-pet-grooming/capacity-scheduling/assistant-bather-leverage.md](../../../02-pet-grooming/capacity-scheduling/assistant-bather-leverage.md).
- **Solo salon or home-based:** nails and FFF in a set "tidy hour". A 25-minute FFF squeezed between two full grooms costs more in lost rhythm than it earns.
- **Mobile:** a separate midpoint stop rarely pays once drive time is counted. It works only when the client is on the same street as another stop that day, or as a "mini visit" priced for the stop (for example $55-$65, unsourced estimate). Otherwise sell mobile clients a shorter full cycle.
- **Fully booked groomer:** midpoints are attractive because they add revenue in bather hours, not groomer hours. If you have no bather, compare per-hour figures before giving a midpoint a slot a full groom could use ([standing-appointments-and-closed-books.md](standing-appointments-and-closed-books.md)).

## Revenue math: a three-groomer salon

Assumptions: 300 hair-coat dogs on an average 6.5-week cycle (8 full grooms a year); 200 short and double-coat dogs; a bather at $20 an hour loaded cost.

```
FFF / tidy midpoints
  Take-up 25% of 300                       = 75 dogs
  Midpoints kept per dog per year          = 6 (of 8 possible)
  Visits                                   = 450
  Revenue at $38                           = $17,100
  Bather time 450 x 25 min = 187.5 h x $20 = $3,750
  Supplies at $1                           = $450
  Contribution                             = $12,900

Nail visits
  Take-up 20% of 200                       = 40 dogs
  Extra nail visits per dog per year       = 8
  Revenue 320 x $20                        = $6,400
  Bather time 320 x 10 min = 53 h x $20    = $1,067
  Contribution                             = about $5,300

Total contribution                         = about $18,200 a year
```

**The risk to subtract.** Some owners will use the tidy to stretch the full groom. If 15 of the 75 dogs slip from a 6.5-week to a 7.5-week cycle, each loses 1.07 grooms a year (8.0 down to 6.93): 15 x 1.07 x $85 = about $1,360 of groom revenue. That is why rule 2 exists, and why the number to watch is the full-groom interval of midpoint takers versus non-takers. Take-up rates here are assumptions, not benchmarks; no published take-up figure was found.

## What to measure

| Metric | Formula | Healthy sign |
|---|---|---|
| Midpoint take-up | Pets with at least one midpoint in 90 days / eligible pets | Rising toward your target |
| Offer conversion | Midpoints booked within 7 days of a message / messages sent | Compare templates against each other |
| Full-groom interval, takers vs non-takers | Average days between full grooms for each group | Takers equal or shorter |
| Revenue per bather hour | Midpoint revenue / bather hours on midpoints | Above the bather's loaded cost by 3x or more |
| Opt-out rate | Opt-outs / midpoint messages delivered | Under 0.5% per send |

## How a groomer makes money with this

1. Add nails, FFF and bath-and-tidy to the menu as bookable services with times and prices.
2. Start at checkout: offer the midpoint whenever a full groom of 5 weeks or longer is booked.
3. Each Monday, run the spreadsheet filter or the prompt, and text the opted-in owners of the 10-20 pets in the offer window with two slots each.
4. Give the work to a bather or a fixed tidy hour.
5. After 90 days compare the full-groom interval of takers and non-takers. If takers are stretching, sell the midpoint only as a pair with a booked groom.
6. At 25% take-up among 300 hair-coat dogs plus nails, the worked example yields about $18,200 a year of contribution; halve the take-up and it is still about $9,000.
