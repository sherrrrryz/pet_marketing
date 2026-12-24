---
title: Appointment-duration estimation — build your own duration table with a spreadsheet and an AI assistant
domain: ai
type: ai-booking-and-scheduling
angle: appointment-duration-estimation
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: capacity
related: [_overview.md, fundamentals.md, smart-online-booking.md, groomer-dog-matching.md, overbooking-and-buffers.md, capacity-math.md, prompts-and-templates.md, ../ai-dynamic-pricing-and-quoting/_overview.md, ../../data-and-integrations/export-and-cleanup.md, ../../risks-and-compliance/privacy-and-client-data.md, ../../ai-x-marketing/predictive-analytics-and-churn/spreadsheet-and-llm-methods.md, ../../../02-pet-grooming/capacity-scheduling/time-standards-by-breed.md, ../../../02-pet-grooming/service-menu/time-and-price-per-service-benchmarks.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Appointment-duration estimation

If every full groom is booked at the same length, half your day is wrong before it starts. Short dogs leave dead gaps; long dogs push everyone late. A duration table — your own minutes by service, size, coat, condition and groomer — fixes that, and it is the one piece of "predictive AI" in scheduling that a non-technical owner can build in an afternoon.

Why it is worth the effort: research on appointment systems in outpatient clinics, where the same problem has been studied for decades, finds that predicting each patient's service time and scheduling on the prediction produces better schedules than fixed slot lengths ([Golmohammadi, Zhao and Dreyfus, "Using machine learning techniques to reduce uncertainty for outpatient appointment scheduling practices"](https://scholarship.libraries.rutgers.edu/esploro/outputs/journalArticle/Using-machine-learning-techniques-to-reduce/991031837704004646)). No comparable published study exists for grooming (none found, Dec 2026), so treat the method below as applied common sense, measured on your own shop.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## What software gives you today

For published starting points to sanity-check your own numbers (a working groomer's 30-minute unit table and stage-by-stage targets), see [time standards by breed](../../../02-pet-grooming/capacity-scheduling/time-standards-by-breed.md) in the grooming domain. Use them as a prior; your log is the answer.

Grooming software stores a duration per service, lets you restrict services by breed, weight and coat, and lets you set a custom duration per staff member ([MoeGo help: grooming services](http://help.moego.pet/en/articles/11116749-how-to-set-up-grooming-services)) or save one per pet ([MoeGo help: custom price and duration](https://help.moego.pet/en/articles/14133446-how-to-save-a-custom-price-and-duration-for-a-pet)). That is a place to *store* a duration table. No vendor publicly documents a model that *learns* durations from your history (not verified for any vendor, Dec 2026). You supply the numbers.

## Step 1 — Get actual times, not scheduled times

Your export shows how long you booked, not how long it took. You need real hands-on minutes.

- **Best:** if your software timestamps status changes (check-in, in progress, ready for pickup), export those. Use "in progress" to "ready" for working time; check-in to pickup is the dog's whole stay. Confirm with your vendor which timestamps are exportable.
- **Good enough:** run a three-week time log. A sheet of paper or shared spreadsheet at each station with columns: date, pet, groomer, bath start, bath end, dry end, groom start, groom end, notes (matted / fought dryer / first visit). Three weeks of a two-groomer salon gives about 180-240 dogs, enough for the common buckets.
- **Mobile:** log arrival, start, finish, departure. Keep drive time separate; that belongs to [route optimization](../mobile-route-optimization/_overview.md).

Record **hands-on minutes per role** (bather vs groomer) and **elapsed minutes** (drop-off to ready). Hands-on minutes drive capacity; elapsed minutes drive pickup promises and kennel space.

## Step 2 — Put each dog into buckets

A model with breed alone needs hundreds of rows per breed. Buckets get you there with far less data.

| Dimension | Buckets |
|---|---|
| Service | Bath & brush / Bath & tidy / Full groom / Deshed / Hand strip / Puppy intro |
| Size | S under 20 lb / M 20-50 / L 51-80 / XL over 80 |
| Coat class | Smooth (Lab, Beagle) / Double (Husky, Golden, Aussie) / Drop or silky (Shih Tzu, Yorkie, Maltese) / Curly or wool (Poodle, doodles, Bichon) / Wire (Schnauzer, terriers) |
| Condition | Maintained / Overdue (8+ weeks for coated breeds) / Matted |
| Flags | First visit / Senior or medical / Behavior (two-person or muzzle) |
| Groomer | Each person by name |

Mapping messy breed text ("goldendoodle mini", "Golden Doodle", "GD x") to a coat class is tedious for a person and easy for an LLM. That is its first job.

## Step 3 — Let an AI assistant do the arithmetic, then check it

Use an assistant that can run code on an uploaded file (ChatGPT, Claude and Gemini all offer file analysis on their roughly $20/month plans as of late 2026). Before uploading, delete client names, phone numbers, emails and addresses; keep a pet ID. See [privacy and client data](../../risks-and-compliance/privacy-and-client-data.md).

```
You are helping a dog grooming salon build an appointment-duration table.
Attached: a CSV of completed appointments with columns
[PET_ID, BREED_TEXT, WEIGHT_LB, SERVICE, GROOMER, DATE,
 BATHER_MINUTES, GROOMER_MINUTES, ELAPSED_MINUTES, LAST_GROOM_DATE, NOTES].

Do this with code, not by estimating:
1. Clean BREED_TEXT into a standard breed and assign a COAT_CLASS from
   {smooth, double, drop, curly, wire}. Show me the mapping table and
   list any breed you were unsure about.
2. Create SIZE from WEIGHT_LB: S <20, M 20-50, L 51-80, XL >80.
3. Create CONDITION: "matted" if NOTES mention mat/matted/pelted/shave down;
   "overdue" if days since LAST_GROOM_DATE > [56]; else "maintained".
4. For each SERVICE x SIZE x COAT_CLASS, report: count, median
   GROOMER_MINUTES, 80th percentile GROOMER_MINUTES, median
   BATHER_MINUTES, median ELAPSED_MINUTES.
5. If a cell has fewer than [8] appointments, mark it LOW DATA and give
   the figure from the parent group (same SERVICE x SIZE) instead.
6. Report the average extra minutes for: matted vs maintained, first
   visit vs returning, and behavior-flagged vs not.
7. For each GROOMER, report their median minutes as a ratio to the shop
   median for the same cell (speed factor).
8. List the 15 largest outliers with PET_ID so I can check for logging errors.
Output a table I can paste into a spreadsheet, and tell me every
assumption you made.
```

**Check the output.** Pick three cells and verify with a pivot table or these formulas (Google Sheets / Excel 365):

```
=MEDIAN(FILTER(G:G, D:D="Full groom", K:K="M", L:L="curly"))
=PERCENTILE.INC(FILTER(G:G, D:D="Full groom", K:K="M", L:L="curly"), 0.8)
```

If the assistant's numbers do not match, it estimated instead of calculating; tell it to rerun with code and show the code.

## Step 4 — Choose the booking number: between median and 80th percentile

- The **median** is the time half the dogs beat. Book at the median and you run late about half the time.
- The **80th percentile (P80)** is the time four in five dogs beat. Book at P80 and you are rarely late but carry idle minutes.
- A workable rule: **book at the median, rounded up to the next 15 minutes. Where P80 is 25 or more minutes above the median (often doodles and heavy coats), book about halfway between the two, rounded to 15 minutes.** Matted, first-visit and behavior dogs get the modifiers below on top. The leftover uncertainty is handled by two shared buffers per day — see [overbooking-and-buffers.md](overbooking-and-buffers.md).

## Step 5 — What a finished table looks like

Illustrative groomer hands-on minutes for a full groom with a bather doing prep. These are unsourced estimates to show the shape; your own log replaces every number.

| Size / coat | Median | P80 | Book at |
|---|---|---|---|
| S smooth (bath & tidy) | 25 | 35 | 30 |
| S drop (Shih Tzu, Yorkie) | 55 | 70 | 60 |
| S curly (toy poodle, Bichon) | 65 | 85 | 75 |
| M wire (mini Schnauzer) | 60 | 75 | 60 |
| M curly (mini doodle, Cockapoo) | 90 | 120 | 105 |
| L double (Golden, deshed) | 75 | 100 | 90 |
| L curly (standard doodle) | 120 | 160 | 135 |
| XL double (Bernese, Newfie) | 135 | 180 | 150 |

Modifiers (add to the above): matted +30 to +60; first visit +15; senior or medical +15; behavior flag +20 and second person; groomer speed factor x0.85 to x1.25.

## Step 6 — Load it into your booking system

1. Create one service variant per row you actually sell (6-12 is enough). Restrict each to its breeds, weight range and coat type so online clients only see the right one ([smart-online-booking.md](smart-online-booking.md)).
2. Create add-ons that carry minutes: "Dematting (per 15 min)", "First-visit consult".
3. Set per-staff durations for anyone whose speed factor is beyond +/-15%.
4. For regulars, save the dog's own time. After three visits a dog's own median beats any bucket. Put it in the pet note ("Bella: 105 min, hates dryer") or a per-pet override if your software has one.
5. Re-run the analysis every six months, and whenever you hire.

## Per-dog prediction without software support

When a new client books, an assistant can estimate from your table plus the intake answers. Keep your table in a saved project or skill (see [context and memory](../../foundations/context-and-memory.md)):

```
Using the duration table in this project, estimate groomer minutes and
bather minutes for this new booking and say which service variant to
book. Give a low / likely / high range and one sentence of reasoning.
Flag if I should call the owner before confirming.
If the notes mention a hurt or ill pet, a mat around a leg, tail, ear or
neck, or sores, swelling, bad smell or maggots, say only "Vet first, do not
book". If health, bites or vaccines are blank or worrying, say "Ask the
owner first, no time yet".

Dog: [BREED], [WEIGHT] lb, [AGE] years
Last professional groom: [DATE OR "never"]
Owner says coat is: [SMOOTH / SOME TANGLES / MATTED / NOT SURE]
Behavior notes: [TEXT]
Bites or snapping: [TEXT]
Health problems: [TEXT]
Vaccines up to date: [YES / NO / NOT SURE]
Requested: [SERVICE] with [GROOMER OR "anyone"]
Photo attached: [YES/NO]
```

## Limits to respect

- **Small data.** Under about 8 dogs in a cell, the number is noise. Use the parent bucket.
- **Speed is not quality.** Do not use speed factors to pressure groomers; rushing causes injuries and rework. Use them to book honestly.
- **Pricing follows time.** Once you know minutes, you can see which services earn the least per minute; that is a pricing decision covered in [../ai-dynamic-pricing-and-quoting/](../ai-dynamic-pricing-and-quoting/_overview.md).
- **The assistant can be wrong.** Always spot-check, and never let it invent numbers for empty cells.

## How a groomer makes money with this

- **Run the three-week time log starting Monday.** Cost: a clipboard. It is the raw material for everything else in this folder.
- **Replace your flat slot with the table.** A typical result is finding 30-60 idle minutes per groomer per day hidden behind over-long small-dog slots (unsourced estimate). At a $50 small-dog bath, one recovered and sold slot a day is $12,500 a year of revenue per groomer (250 days), about $5,400 kept by a shop paying 50% commission.
- **Book doodles and XL dogs at their real length** and price them per minute like everything else; the table gives you the evidence for the price conversation.
- **Give each regular their own time** after three visits; the schedule gets more accurate every month without any software change.
- **Use the per-groomer view to schedule, not to rank:** route the long coats to the person who is fast at them and the nervous dogs to the person who is patient ([groomer-dog-matching.md](groomer-dog-matching.md)).
