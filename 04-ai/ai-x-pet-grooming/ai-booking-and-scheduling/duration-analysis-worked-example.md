---
title: Duration analysis worked example — a 60-row time log, the formulas, the prompts, the table and the dollar math
domain: ai
type: ai-booking-and-scheduling
angle: duration-analysis-worked-example
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: capacity
related: [_overview.md, appointment-duration-estimation.md, capacity-math.md, overbooking-and-buffers.md, groomer-dog-matching.md, prompts-and-templates.md, metrics.md, revenue-impact.md, new-client-intake-and-vaccine-capture.md, ../ai-dynamic-pricing-and-quoting/pricing-analysis-prompts.md, ../ai-dynamic-pricing-and-quoting/price-increase-modeling.md, ../grooming-software-ai-features/what-is-missing-product-gaps.md, ../../foundations/limits-and-hallucination.md, ../../risks-and-compliance/privacy-and-client-data.md, ../../../02-pet-grooming/capacity-scheduling/time-standards-by-breed.md, ../../../02-pet-grooming/pricing/price-per-hour-method.md, ../../../02-pet-grooming/pricing/surcharges-and-fees.md, ../../../02-pet-grooming/staffing-compensation/commission-rates-and-math.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Duration analysis: a complete worked example

[appointment-duration-estimation.md](appointment-duration-estimation.md) explains the method. This file runs it end to end on one week of data so you can see every step, check every number, and copy the layout.

> **The data is made up.** The salon, the dogs, the minutes and the prices below are an illustrative sample built for this example. Nothing here is a benchmark. The method and formulas are real; your own log replaces every figure.

## The shop

"Maple Street Grooming" (fictional): two groomers, Dana and Luis; one full-time bather and a part-time assistant at the dryers (about 560 bather minutes a day between them). Each groomer has 480 bookable minutes a day. The calendar uses two flat lengths: **every full groom is booked for 90 minutes, every bath and brush for 60**. Six dogs per groomer per day. Prices are flat by size and coat. The owner's complaint: "Luis is always late and Dana is always waiting."

## Step 1 — The log (60 rows, one week)

One row per dog. The groomer writes start and finish on a clipboard; the bather does the same. Columns A to M are typed in; nothing else is needed. In the sheet, row 1 is the header, so dog 1 is on row 2.

| # | A Date | B Pet | C Breed | D Lb | E Service | F Groomer | G Bather min | H Groomer min | I Booked min | J Weeks since groom | K First visit | L Notes | M Price $ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Mon 11/02 | P101 | Husky | 53 | Bath & brush | Dana | 55 | 30 | 60 | 8 |  |  | 75 |
| 2 | Mon 11/02 | P102 | Golden Retriever | 68 | Bath & brush | Luis | 55 | 35 | 60 | 16 |  |  | 75 |
| 3 | Mon 11/02 | P103 | Yorkie | 6 | Full groom | Dana | 20 | 60 | 90 | 10 |  |  | 70 |
| 4 | Mon 11/02 | P104 | Cockapoo | 21 | Full groom | Luis | 45 | 130 | 90 | 16 |  | matted | 95 |
| 5 | Mon 11/02 | P105 | Shih Tzu | 15 | Full groom | Dana | 25 | 45 | 90 | 5 |  |  | 70 |
| 6 | Mon 11/02 | P106 | Toy Poodle | 7 | Full groom | Luis | 35 | 95 | 90 | 12 | Y |  | 78 |
| 7 | Mon 11/02 | P107 | Mini Goldendoodle | 34 | Full groom | Dana | 35 | 90 | 90 | 10 |  |  | 95 |
| 8 | Mon 11/02 | P108 | Maltipoo | 14 | Full groom | Luis | 30 | 85 | 90 | 12 |  |  | 78 |
| 9 | Mon 11/02 | P109 | Husky | 60 | Bath & brush | Dana | 60 | 35 | 60 | never | Y |  | 75 |
| 10 | Mon 11/02 | P110 | Bichon | 13 | Full groom | Luis | 40 | 120 | 90 | 16 |  | matted | 78 |
| 11 | Mon 11/02 | P111 | Shih Tzu | 16 | Full groom | Dana | 25 | 45 | 90 | 6 |  |  | 70 |
| 12 | Mon 11/02 | P112 | Mini Goldendoodle | 38 | Full groom | Luis | 45 | 105 | 90 | 6 |  |  | 95 |
| 13 | Tue 11/03 | P113 | Goldendoodle | 59 | Full groom | Dana | 45 | 125 | 90 | 8 |  |  | 125 |
| 14 | Tue 11/03 | P114 | Maltese | 7 | Full groom | Luis | 25 | 90 | 90 | 16 |  |  | 70 |
| 15 | Tue 11/03 | P115 | Newfoundland | 107 | Bath & brush | Dana | 80 | 35 | 60 | 8 |  |  | 110 |
| 16 | Tue 11/03 | P116 | Toy Poodle | 7 | Full groom | Luis | 30 | 85 | 90 | 4 |  |  | 78 |
| 17 | Tue 11/03 | P117 | Lab | 64 | Bath & brush | Dana | 25 | 15 | 60 | 12 |  |  | 60 |
| 18 | Tue 11/03 | P118 | Westie | 15 | Full groom | Luis | 20 | 65 | 90 | 10 |  |  | 72 |
| 19 | Tue 11/03 | P119 | Mini Labradoodle | 35 | Full groom | Dana | 35 | 70 | 90 | 4 |  |  | 95 |
| 20 | Tue 11/03 | P120 | Golden Retriever | 68 | Bath & brush | Luis | 55 | 35 | 60 | never | Y |  | 75 |
| 21 | Tue 11/03 | P121 | Havanese | 9 | Full groom | Dana | 25 | 55 | 90 | 4 |  |  | 70 |
| 22 | Tue 11/03 | P122 | Boxer | 68 | Bath & brush | Luis | 40 | 30 | 60 | 20 | Y |  | 60 |
| 23 | Tue 11/03 | P123 | Bernese | 105 | Bath & brush | Dana | 80 | 50 | 60 | 8 |  |  | 110 |
| 24 | Tue 11/03 | P124 | Goldendoodle | 64 | Full groom | Luis | 55 | 190 | 90 | 16 |  | matted | 125 |
| 25 | Wed 11/04 | P125 | Cockapoo | 24 | Full groom | Dana | 40 | 100 | 90 | 6 |  |  | 95 |
| 26 | Wed 11/04 | P126 | Boston/Frenchie mix | 23 | Bath & brush | Luis | 25 | 15 | 60 | 12 |  |  | 50 |
| 27 | Wed 11/04 | P127 | Mini Schnauzer | 17 | Full groom | Dana | 20 | 50 | 90 | 8 |  |  | 72 |
| 28 | Wed 11/04 | P128 | Cockapoo | 23 | Full groom | Luis | 45 | 110 | 90 | 10 |  |  | 95 |
| 29 | Wed 11/04 | P129 | Yorkie | 8 | Full groom | Dana | 30 | 60 | 90 | 6 |  |  | 70 |
| 30 | Wed 11/04 | P130 | Mini Goldendoodle | 35 | Full groom | Luis | 35 | 125 | 90 | 6 |  |  | 95 |
| 31 | Wed 11/04 | P131 | Westie | 18 | Full groom | Dana | 20 | 40 | 90 | 4 |  |  | 72 |
| 32 | Wed 11/04 | P132 | Shih Tzu | 11 | Full groom | Luis | 25 | 65 | 90 | 5 |  |  | 70 |
| 33 | Wed 11/04 | P133 | Husky | 54 | Bath & brush | Dana | 60 | 30 | 60 | 6 |  |  | 75 |
| 34 | Wed 11/04 | P134 | Maltipoo | 12 | Full groom | Luis | 35 | 80 | 90 | 6 |  |  | 78 |
| 35 | Wed 11/04 | P135 | Std Poodle | 64 | Full groom | Dana | 60 | 120 | 90 | 6 |  |  | 125 |
| 36 | Wed 11/04 | P136 | Lab | 77 | Bath & brush | Luis | 30 | 30 | 60 | never | Y |  | 60 |
| 37 | Thu 11/05 | P137 | Boston/Frenchie mix | 23 | Bath & brush | Dana | 30 | 10 | 60 | 8 |  |  | 50 |
| 38 | Thu 11/05 | P138 | Boxer | 66 | Bath & brush | Luis | 30 | 15 | 60 | 16 |  |  | 60 |
| 39 | Thu 11/05 | P139 | Yorkie | 8 | Full groom | Dana | 20 | 55 | 90 | 6 |  |  | 70 |
| 40 | Thu 11/05 | P140 | Mini Labradoodle | 27 | Full groom | Luis | 35 | 120 | 90 | 6 |  |  | 95 |
| 41 | Thu 11/05 | P141 | Toy Poodle | 8 | Full groom | Dana | 30 | 65 | 90 | 4 |  |  | 78 |
| 42 | Thu 11/05 | P142 | Aussie | 61 | Bath & brush | Luis | 50 | 30 | 60 | 6 |  |  | 75 |
| 43 | Thu 11/05 | P143 | Cockapoo | 28 | Full groom | Dana | 35 | 100 | 90 | 12 |  |  | 95 |
| 44 | Thu 11/05 | P144 | Aussie | 58 | Bath & brush | Luis | 55 | 45 | 60 | 8 |  |  | 75 |
| 45 | Thu 11/05 | P145 | Toy Poodle | 9 | Full groom | Dana | 30 | 55 | 90 | 7 |  |  | 78 |
| 46 | Thu 11/05 | P146 | Goldendoodle | 63 | Full groom | Luis | 45 | 145 | 90 | 6 |  |  | 125 |
| 47 | Thu 11/05 | P147 | Boston/Frenchie mix | 25 | Bath & brush | Dana | 30 | 10 | 60 | 6 |  |  | 50 |
| 48 | Thu 11/05 | P148 | Yorkie | 6 | Full groom | Luis | 20 | 70 | 90 | 8 |  |  | 70 |
| 49 | Fri 11/06 | P149 | Golden Retriever | 64 | Bath & brush | Dana | 60 | 35 | 60 | 20 | Y |  | 75 |
| 50 | Fri 11/06 | P150 | Golden Retriever | 65 | Bath & brush | Luis | 55 | 30 | 60 | 10 |  |  | 75 |
| 51 | Fri 11/06 | P151 | Shih Tzu | 11 | Full groom | Dana | 25 | 75 | 90 | 10 |  |  | 70 |
| 52 | Fri 11/06 | P152 | Westie | 16 | Full groom | Luis | 20 | 65 | 90 | 6 |  |  | 72 |
| 53 | Fri 11/06 | P153 | Bichon | 11 | Full groom | Dana | 25 | 75 | 90 | 12 |  |  | 78 |
| 54 | Fri 11/06 | P154 | Labradoodle | 66 | Full groom | Luis | 55 | 205 | 90 | 20 | Y | matted | 125 |
| 55 | Fri 11/06 | P155 | Goldendoodle | 61 | Full groom | Dana | 50 | 200 | 90 | 16 |  | matted | 125 |
| 56 | Fri 11/06 | P156 | Bernese | 98 | Bath & brush | Luis | 95 | 65 | 60 | 10 |  |  | 110 |
| 57 | Fri 11/06 | P157 | Bernese | 88 | Bath & brush | Dana | 85 | 40 | 60 | 16 |  |  | 110 |
| 58 | Fri 11/06 | P158 | Mini Labradoodle | 30 | Full groom | Luis | 40 | 110 | 90 | 6 |  |  | 95 |
| 59 | Fri 11/06 | P159 | Shih Tzu | 15 | Full groom | Dana | 25 | 60 | 90 | 8 |  |  | 70 |
| 60 | Fri 11/06 | P160 | Mini Schnauzer | 14 | Full groom | Luis | 20 | 65 | 90 | 6 |  |  | 72 |

Sixty rows is the smallest log that shows the method. It is enough for three or four well-filled cells and no more; run three weeks (180-240 dogs for this shop) before you change the whole menu.

## Step 2 — Four helper columns

Add these to the right of the log. They are ordinary formulas for Google Sheets or Excel 365; fill down.

| Column | What | Formula in row 2 |
|---|---|---|
| N Size | Weight band | `=IFS(D2<20,"S",D2<=50,"M",D2<=80,"L",TRUE,"XL")` |
| O Coat | Coat class from a lookup tab | `=VLOOKUP(C2,BreedMap!A:B,2,FALSE)` |
| P Condition | Matted, overdue or maintained | `=IF(ISNUMBER(SEARCH("mat",L2)),"matted",IF(AND(OR(O2="drop",O2="curly",O2="wire"),ISNUMBER(J2),J2>8),"overdue","maintained"))` |
| Q Over/under | Actual minus booked | `=H2-I2` |

The `BreedMap` tab is two columns, breed text and coat class. Typing it by hand is dull; an assistant does it in seconds.

```
Here is a list of breed names exactly as typed in my grooming log:
[PASTE THE UNIQUE VALUES FROM COLUMN C]
Return a two-column table: the breed text exactly as I typed it, and a
coat class from {smooth, double, drop, curly, wire}. Doodles and poodle
mixes are curly. If you are unsure of any, list them separately and ask
me instead of guessing.
```

For this log the map came back as: Shih Tzu, Yorkie, Maltese, Havanese = drop; Toy Poodle, Bichon, Maltipoo, Cockapoo, Mini Goldendoodle, Mini Labradoodle, Goldendoodle, Labradoodle, Std Poodle = curly; Mini Schnauzer, Westie = wire; Golden Retriever, Husky, Aussie, Bernese, Newfoundland = double; Lab, Boxer, Boston/Frenchie mix = smooth.

## Step 3 — The summary formulas

On a second tab, one row per service, size and coat. For small full grooms on drop coats:

```
Count:   =COUNTIFS(Log!E:E,"Full groom",Log!N:N,"S",Log!O:O,"drop")
Median:  =MEDIAN(FILTER(Log!H:H,Log!E:E="Full groom",Log!N:N="S",Log!O:O="drop"))
P80:     =PERCENTILE.INC(FILTER(Log!H:H,Log!E:E="Full groom",Log!N:N="S",Log!O:O="drop"),0.8)
Bather:  =MEDIAN(FILTER(Log!G:G,Log!E:E="Full groom",Log!N:N="S",Log!O:O="drop"))
```

Or hand the file to an assistant with the analysis prompt in [appointment-duration-estimation.md](appointment-duration-estimation.md) and use these formulas to spot-check three cells. Both routes were used here and agreed.

## Step 4 — The duration table

Groomer hands-on minutes. "Low data" means fewer than 8 dogs; the figure is shown but should not be trusted alone.

| Service / size / coat | Dogs | Median | P80 | Bather median | Booked today | Book at |
|---|---|---|---|---|---|---|
| Full groom, S, drop | 11 | 60 | 70 | 25 | 90 | **60** |
| Full groom, S, curly | 8 | 82.5 | 91 | 30 | 90 | **90** |
| Full groom, M, curly | 10 | 107.5 | 121 | 37.5 | 90 | **120** |
| Full groom, L, curly | 6 (low data) | 167.5 all; 125 for the 3 unmatted | 200 | 52.5 | 90 | **135** plus matting time |
| Full groom, S, wire | 5 (low data) | 65 | 65 | 20 | 90 | **75** (matches all small full grooms: 24 dogs, median 65, P80 82) |
| Bath and brush, L, double | 9 | 35 | 35 | 55 | 60 | **45** |
| Bath and brush, smooth, M and L together | 7 (low data; 3 + 4) | 15 | 27 | 30 | 60 | **30** |
| Bath and brush, XL, double | 4 (low data) | 45 | 56 | 82.5 | 60 | **60** |

The booking number is the median rounded up to the next 15 minutes, as the method file recommends. The last two rows have few dogs, so they use the P80 rounded up instead. Three things the table says at once:

- **Small drop-coat dogs are over-booked by 30 minutes each.** Eleven of them a week.
- **Doodles are under-booked.** Medium by 30 minutes, large by 45 before any matting.
- **Baths barely use the groomer.** The groomer's part of a large double-coat bath is about 35 minutes; the bather's is 55. The 60-minute groomer slot is mostly waiting.

### Modifiers

| Factor | Dogs | Extra groomer minutes vs the unmatted median of the same cell | Verdict |
|---|---|---|---|
| Matted | 5 | +25, +40, +65, +75, +80; average +57 | Real and large. Book +60 and charge for it |
| Overdue (coated, more than 8 weeks) | 10 | Average +4.5 | Too small to act on in this sample |
| First visit (unmatted) | 6 | Average +5; five of the six were baths | Not enough full grooms to say. Keep collecting |
| Groomer speed | 29 and 26 dogs | Dana 0.92 x the shop median; Luis 1.06 x | A 14-point spread; worth a per-staff duration if it holds for three weeks |

The first-visit row is the honest kind of result a small log gives: no conclusion. Do not let an assistant talk it into one ([limits and hallucination](../../foundations/limits-and-hallucination.md)).

## Step 5 — Test the new template against the same week

Before loading anything into the booking software, re-book the logged week with the new lengths (plus 60 minutes for each dog noted as matted) and compare.

```
Using the same log, add a column NEW_BOOKED from this table: [PASTE THE
"BOOK AT" COLUMN], plus 60 for any row where Condition is "matted".
Report, for the old booked minutes and the new: total booked minutes;
number of dogs that ran over and total minutes over; number that ran 15+
minutes over; total idle minutes. Then total NEW_BOOKED by groomer by day
and flag any day above 480. Use code.
```

| | Old flat template | New table |
|---|---|---|
| Booked groomer minutes, week | 4,800 | 4,920 |
| Actual groomer minutes, week | 4,290 | 4,290 |
| Dogs that ran over their slot | 17 | 10 |
| Total minutes over | 665 | 100 |
| Dogs 15+ minutes over | 13 | 2 |
| Idle minutes inside slots | 1,175 | 730 |

**The surprise: the honest template books more minutes, not fewer.** The flat calendar looked as if it had spare room; it was hiding 665 minutes of overruns behind 1,175 minutes of small-dog slack. The gain here is not an extra dog a day. It is a schedule that tells the truth, which shows up in three places.

**1. Impossible days become visible before they start.** New booked minutes by groomer by day, against 480 available:

| | Mon | Tue | Wed | Thu | Fri |
|---|---|---|---|---|---|
| Dana | 390 | 465 | 510 | 420 | 510 |
| Luis | **675** | 495 | 450 | 435 | **570** |

Monday gave Luis two matted dogs and two more overdue coats: 675 minutes of work in a 480-minute day. Under the flat template it showed as an ordinary six-dog day. With the table, the calendar refuses the sixth dog or moves one to Dana, who had 90 minutes free.

**2. "Luis is slow" turns out to be mostly "Luis got the matted dogs".** Four of the five matted dogs landed on Luis. His speed factor on unmatted dogs is 1.06, only slightly slower than the shop median. That changes a staff conversation and, where pay is commission, an unfairness ([commission math](../../../02-pet-grooming/staffing-compensation/commission-rates-and-math.md), [groomer-dog matching](groomer-dog-matching.md)).

**3. The bather is close to the limit.** Bather minutes totalled 2,375 for the week, 475 a day on average and 555 on Friday, against about 560 available. Adding dogs will hit the tub before it hits the table ([capacity math](capacity-math.md)).

## Step 6 — What the minutes say about prices

Revenue per booked groomer minute at the new lengths, and per total labour minute (groomer booked plus bather median):

| Cell | Price | New booked min | $ per groomer min | $ per labour min |
|---|---|---|---|---|
| Full groom, S, drop | $70 | 60 | 1.17 | 0.82 |
| Full groom, S, wire | $72 | 75 | 0.96 | 0.76 |
| Full groom, L, curly (unmatted) | $125 | 135 | 0.93 | 0.67 |
| Full groom, S, curly | $78 | 90 | 0.87 | 0.65 |
| Full groom, M, curly | $95 | 120 | 0.79 | 0.60 |
| Full groom, L, curly, matted | $125 | 195 | 0.64 | 0.51 |
| Bath, L, double | $75 | 45 | 1.67 | 0.75 |
| Bath, smooth, M / L | $50 / $60 | 30 | 1.67 / 2.00 | 0.83 / 1.00 |
| Bath, XL, double | $110 | 60 | 1.83 | 0.77 |

The curly coats earn the least per minute on both measures, and a matted large doodle at the flat $125 earns about half what a Shih Tzu does. The owner sets a floor of about $0.92 per booked groomer minute for full grooms and adds a time-based matting charge. The charge goes in the policy clients accept when they book, and nobody pays it without first hearing the price and saying yes at drop-off. Tight or painful mats are shaved, not combed out for an hour:

| Change | Old | New | Dogs in the week | Extra per week |
|---|---|---|---|---|
| Full groom, S, curly | $78 | $85 | 8 | $56 |
| Full groom, M, curly | $95 | $110 | 10 | $150 |
| Full groom, L, curly | $125 | $135 | 6 | $60 |
| Dematting, $15 per 15 minutes, booked as 60 | $0 | $60 | 5 | $300 |
| **Total** | | | | **$566** |

Not every client accepts. Assume a quarter of that is lost to clients who leave, choose a shave-down or negotiate: $566 x 0.75 = about **$425 a week, or $21,225 a year** in revenue at 50 weeks. If the groomers are on 50% commission and earn it on the new prices, the shop keeps about half, roughly $10,000 after card fees. The 25% covers lost increases only: a client who leaves and is not replaced also takes the full ticket, so refill from the waitlist. How to model who leaves and how to announce it are in [price-increase-modeling](../ai-dynamic-pricing-and-quoting/price-increase-modeling.md) and [surcharges and fees](../../../02-pet-grooming/pricing/surcharges-and-fees.md).

```
Here is my duration table and current prices: [PASTE STEP 4 AND STEP 6].
My target is $[0.92] per booked groomer minute for full grooms.
1. List each service that falls below target and the price that reaches it,
   rounded to the nearest $5.
2. Show weekly revenue change using the dog counts in the table.
3. Show the same if [25]% of affected clients leave.
4. Draft a 3-sentence note to clients explaining that prices now follow
   grooming time, without apologising. Give the start date, 30 to 60 days
   ahead, and say written quotes from the last 30 days are honored.
```

## Step 7 — Is there any capacity gain at all?

A small one, from speed, and only if it holds. If Dana's 0.92 factor is confirmed over three weeks, a per-staff duration 8% shorter frees about 184 of her 2,295 booked minutes a week, room for three more small drop-coat grooms at about 55 minutes each. At $70 that is $210 a week, about $10,500 a year in revenue (about $4,500 kept on 50% commission), provided there is a waitlist to fill them and 75 more bather minutes to wash them. One week of data is not enough to set a speed factor; treat this as a hypothesis.

## What changed in the booking software

1. Four full-groom variants instead of one: small drop or wire (60-75 min), small curly (90), medium curly (120), large curly (135), each restricted by breed and weight ([smart online booking](smart-online-booking.md)).
2. Bath variants with a 30 or 45 minute groomer block and the bather time shown separately where the software allows.
3. An add-on, "Dematting, per 15 minutes", that carries both minutes and price, added only after the owner's written yes.
4. Two 30-minute shared buffers per groomer per day instead of padding inside every slot ([overbooking and buffers](overbooking-and-buffers.md)).
5. A rule at the front desk: no groomer gets more than one dog flagged matted or "last groomed 12+ weeks ago" before lunch.

## How a groomer makes money with this

1. **Copy the 13 columns onto a clipboard on Monday.** Three weeks gives you a table you can trust for your common dogs.
2. **Run step 5 before you change the calendar.** Re-booking a past week with the new lengths shows whether you gain dogs, as the method file's typical case does, or gain honesty, as here. Either is worth having; they lead to different actions.
3. **Price the long cells first, with 30 to 60 days' notice.** In this example the money was in three price lines and a matting charge, about $21,000 a year in revenue and roughly $10,000 kept after commission, not in squeezing in more dogs.
4. **Charge matting by the quarter hour, after the owner has said yes to the price in writing (a text is enough), and book it as time.** A new matting fee needs clients' written agreement first. Five dogs in sixty cost this shop nearly five unplanned hours in one week.
5. **Check who gets the hard dogs before judging who is slow.** Then spread them, and pay fairly for them.
6. **Repeat every six months** and whenever you hire. Until software learns durations by itself ([product gaps](../grooming-software-ai-features/what-is-missing-product-gaps.md)), this spreadsheet is the model.
