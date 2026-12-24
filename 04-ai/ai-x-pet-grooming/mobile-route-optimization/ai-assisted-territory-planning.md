---
title: AI-assisted territory planning — turning a client export into zones, a service area and a marketing map
domain: ai
type: mobile-route-optimization
angle: ai-assisted-territory-planning
applies_to: [mobile, multi-location]
revenue_lever: capacity
related: [_overview.md, zone-day-scheduling.md, drive-time-economics.md, prompts-and-templates.md, by-business-type.md, ../../ai-x-marketing/ai-market-research/_overview.md, ../../data-and-integrations/_overview.md, ../../risks-and-compliance/_overview.md, ../../../02-pet-grooming/capacity-scheduling/route-planning-for-mobile.md, ../../../03-pet-marketing/google-business-profile-local-seo/_overview.md, ../../../05-lead-conversion/pet-industry-specifics/mobile-groomer-lead-conversion/_overview.md, ../../../03-pet-marketing/mobile-route-density-marketing/hyperlocal-targeting.md]
sourcing: mixed
last_updated: 2026-12-24
---

# AI-assisted territory planning

Territory planning answers three questions: where do I serve, which area gets which day, and where should the next ten clients come from. A general chat assistant (ChatGPT, Claude, Gemini) plus a free map does this well in an afternoon. It is the part of routing where a language model is actually useful, because the work is sorting, summarizing and drafting rather than solving a road network.

What the model cannot do: know real drive times. It has no live traffic and will invent minutes if asked. Every zone it proposes gets checked on a map.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## What you need

| Item | Where from | Time |
|---|---|---|
| Client export (CSV) | Your grooming software or booking tool | 10 min |
| Chat assistant that can read a file | Paid tier of ChatGPT, Claude or Gemini (pricing in [`tools-landscape`](../../tools-landscape/_overview.md)) | — |
| Google My Maps | Free; imports up to 2,000 rows per file and 10 layers per map ([Google help](https://support.google.com/mymaps/answer/3024836?hl=en)) | 20 min |
| Your home or yard address and your dump/fill point | You | — |

## Step 1: prepare a privacy-safe export

The model needs geography and value, not identity. Before uploading:

| Keep | Remove |
|---|---|
| Client ID (a number) | Names |
| Zip code | Phone, email |
| Number of dogs | Street address (keep only for the map step, which stays in Google My Maps) |
| Weeks between visits (cycle) | Payment details |
| Average ticket | Notes about the person or home |
| Last visit date | Gate codes, alarm codes |
| Preferred day, if any | |

Delete rows for pets that have died and clients who moved away or asked not to be contacted.

Street addresses with door and gate details are the kind of data that should not leave your systems casually. Privacy rules vary by state (California and several others have consumer-privacy laws with small-business thresholds); summary and checklist in [`risks-and-compliance`](../../risks-and-compliance/_overview.md). Zip-level data with numeric IDs is enough for zoning.

## Step 2: have the model build the zone table

Paste or upload the cleaned CSV with this prompt:

```
You are helping a solo mobile dog groomer design zone days.
Attached: a client list with columns client_id, zip, dogs, cycle_weeks,
avg_ticket, last_visit, preferred_day.

Facts: I work 5 days a week, 6 dogs a day (30 slots a week).
My base is in zip [ZIP]. I keep a half day a week as flex.

Do this, using only the data in the file. Do not estimate drive times.
1. For each zip: count clients, count dogs, weekly slot demand
   (sum of dogs / cycle_weeks), and annual revenue
   (sum of dogs * avg_ticket * 52 / cycle_weeks).
2. Flag clients whose last_visit is more than 2 cycles ago as lapsed
   and exclude them from demand; list them separately.
3. Sort zips by weekly demand. Show the table.
4. Propose 4-5 zones made only of zips I confirm are adjacent.
   Before proposing, ASK me which zips border which; do not assume.
5. For each zone: total weekly demand, open slots against a 6-dog day,
   and annual revenue.
6. List outlier zips with under 1.0 weekly demand, with their revenue.
Show your arithmetic so I can check it.
```

The "ask me which zips border which" line matters. Models often guess adjacency from zip numbers, and neighbouring numbers are not always neighbouring places. If your assistant can run code, ask it to compute the table with code rather than in its head; LLM arithmetic over 150 rows is where errors appear. Academic tests of LLMs on routing-type problems found results improved when the model wrote and ran code instead of answering directly ([arXiv 2403.10795](https://arxiv.org/pdf/2403.10795.pdf)).

Capacity rules for reading the output (a zone wants about 6.0 weekly demand) are in [zone-day-scheduling.md](zone-day-scheduling.md).

## Step 3: check it on a map

1. In Google My Maps, import a file with only client ID, zone and street address as one layer. Leave names, phones and gate codes out, and keep the map's sharing off. Compare the pin count with your row count; anything past 2,000 rows is dropped.
2. Style pins by the model's proposed zone (add a `zone` column to the CSV first).
3. Look for: a pin from one zone sitting inside another; a zone split by a river or freeway; a zone whose far edge is more than about 15 minutes from its near edge. Check two or three worst-case pairs in Google Maps at 10 am on a weekday.
4. Move boundary zips and re-run the table.

My Maps draws pins and hand-drawn shapes; it does not calculate territories or heat maps. For 150 clients that is enough.

## Step 4: score the territory edge

Ask which outliers to keep. Prompt:

```
Using the outlier list, and these figures: my time is worth $1.11 per
minute on the road, my van costs $0.44 per mile, average speed 25 mph.
I will give you the extra round-trip minutes for each outlier zip
compared with my nearest zone: [zip: minutes, ...].
For each outlier client compute: annual revenue, annual detour cost
(visits per year * (minutes * 1.11 + miles * 0.44)), and detour cost
as a % of revenue. Recommend one of: keep as is, keep with a travel fee
of $X per visit, move to an every-other-week day, or release.
Use these thresholds: under 10% keep; 10-25% fee; over 25% release
unless 2+ dogs on a 4-week cycle.
```

You supply the minutes from Google Maps; the model does the bookkeeping. Worked example: a one-dog, 6-week client at $110 is worth $953 a year over 8.7 visits. A 36-minute, 15-mile round-trip detour costs $46.56 a visit, $405 a year, 42% of revenue. About $57 of that is fuel and wear; the rest is your road time, a real loss only if another dog would have filled it. That client pays a $45 travel fee or moves to a day you are nearby. The thresholds are my suggestion (unsourced); set your own.

## Step 5: find where the next clients should come from

Now use the model for the growth question: which zone is thin, and what does it look like?

```
Here is my zone table with open slots per zone. The thinnest zone is
[zone] covering zips [list], with [N] open weekly slots.
1. An open weekly slot filled by a 6-week client needs 6 new dogs.
   Compute how many new dogs I need to fill this zone.
2. Draft a 4-week plan to win them using only: Nextdoor posts in those
   neighbourhoods, a neighbour-referral offer to my [N] existing clients
   there, door hangers on the streets where I already groom, and Google
   Business Profile posts naming those neighbourhoods.
3. Write the Nextdoor post and the referral text. Mention the fixed day
   ("I'm in [area] every Thursday") as a benefit. The text goes only
   to clients who agreed to marketing texts, and must name my business and end with "Reply STOP to opt out". Never name a client,
   a pet or a house I visit; name the street or area only.
```

The referral text is marketing. Send it only to clients with written marketing consent, 10 am to 7 pm, Monday to Saturday; ask everyone else in person.

The fixed day is a selling point: a neighbourhood sees the van on the same day each week. For demand sizing beyond your own list (households, dog-ownership rates, competitor coverage by zip), use the methods in [`ai-market-research`](../../ai-x-marketing/ai-market-research/_overview.md); a deep-research tool can pull census household counts by zip, but treat any dog-count estimate it produces as rough.

Set your Google Business Profile service area to match the territory you settled on, not the widest area you have ever driven to. Details in [`03-pet-marketing/google-business-profile-local-seo`](../../../03-pet-marketing/google-business-profile-local-seo/_overview.md).

## Step 6: second-van and expansion questions

The same table answers "is there a second van's worth of work?"

| Signal | Reading |
|---|---|
| Total weekly demand over 30 with a waitlist in 3+ zones | Raise prices first; then do the van sum. A hired-groomer van needs about 105 dogs of its own on a 6-week cycle just to break even ([the sum](../../../02-pet-grooming/mobile-grooming-operations/scaling-a-fleet.md#the-stages)) |
| Two zones each over 9.0 weekly demand | Those two zones are the second van's starting territory |
| Waitlist concentrated in one far zone | An every-other-week day there, not a van |
| Inquiries from zips you do not serve, logged for a quarter | A candidate new zone if 15+ inquiries cluster in adjacent zips (unsourced threshold) |

Log declined out-of-area inquiries by zip. MoeGo's out-of-area request form for online booking collects these without offering a slot ([MoeGo help](https://help.moego.pet/en/articles/11116739-online-booking-mobile-grooming-setup)); a shared spreadsheet works as well. Unit economics of a second van: [`mobile-van-pnl-model.md`](../../../02-pet-grooming/unit-economics/mobile-van-pnl-model.md).

## Where this goes wrong

| Failure | Guard |
|---|---|
| Model invents drive times or adjacency | Tell it not to; supply both yourself |
| Arithmetic slips in long tables | Ask for code execution or spot-check three zips by hand |
| Zip codes hide geography (one zip straddles a river) | Map check in step 3 |
| Lapsed clients inflate demand | Exclude anyone past 2 cycles |
| Plan is right but never enforced | Put the zone table into booking rules the same week ([playbook.md](playbook.md)) |
| Personal data uploaded to a chat tool | Strip to ID, zip, dogs, cycle, ticket |

Once the territory is drawn, fill it with [hyperlocal targeting](../../../03-pet-marketing/mobile-route-density-marketing/hyperlocal-targeting.md).

## How a groomer makes money with this

1. Export, strip and upload your client list; get the zip table in 15 minutes.
2. Agree zones with the model, check on My Maps, and load them into your booking rules.
3. Run the outlier scoring; every client over 25% detour cost gets a fee (after 30-60 days' notice and their written agreement), a new day or a referral elsewhere. On the reference van, re-pricing or moving five such clients brings in about $2,000 a year in fees if all five pay $45 a visit, or frees that road time if they move.
4. Point four weeks of marketing at the thinnest zone using the generated posts and referral text. Filling 1.6 open weekly slots at $110 is about $8,400 a year of revenue, about $7,700 net.
5. Repeat the table each quarter; it takes 20 minutes once the prompt is saved.
