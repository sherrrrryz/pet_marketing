---
title: The AI content calendar system - slot grid, rotation and a spreadsheet the AI can fill
domain: ai
type: ai-social-media-management
angle: content-calendar-system
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [_overview.md, batch-production-workflow.md, prompts-and-templates.md, scheduler-ai-features.md, ../generative-copywriting/_overview.md, ../../prompt-library/marketing-prompts.md, ../../../03-pet-marketing/social-media-content/content-pillars-and-calendar.md, ../../../03-pet-marketing/seasonal-and-holiday-campaigns/, ../../../01-marketing/seasonal-promotional-calendar/, ../../../02-pet-grooming/capacity-scheduling/waitlists-and-fill-the-gaps.md]
sourcing: mixed
last_updated: 2026-12-24
---

# The AI content calendar system

A calendar an AI can fill well has three parts: a fixed **slot grid** (what kind of post goes on which day), a **fact sheet** (what is true about your business this month), and a **log** (what you already posted, so it stops repeating). Without all three, a language model produces the same "5 tips for a healthy coat" list every groomer in the country is posting.

Content pillars for groomers are covered in [03-pet-marketing content pillars](../../../03-pet-marketing/social-media-content/content-pillars-and-calendar.md). This file is the AI operating system on top of them.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## Step 1: the slot grid

Decide the shape of a week once. The AI then fills slots; it never decides how often you post.

How often: Buffer's analysis of 2.1 million Instagram posts recommends 3-5 feed posts a week as the balance between reach and burnout ([Buffer](https://buffer.com/resources/how-often-to-post-on-instagram/)). For a local groomer, four is plenty.

**Default grid (4 feed posts + stories):**

| Day | Slot | Format | Purpose | Source material |
|---|---|---|---|---|
| Mon | Openings | Story + Facebook post + Google Business Profile post | Fill this week's gaps | Your calendar |
| Tue | Transformation | Before/after carousel or Reel | Proof of skill | Photos from last week |
| Thu | Trust | One of: groomer intro, how we handle anxious dogs, what a matted coat means for the dog, vaccine policy explained, price-what-you-get | Answer the question a new client is afraid to ask | Fact sheet |
| Sat | Client spotlight | Single photo of a regular with a line about them | Retention and shares | Photos, with consent |
| Daily | Stories | 1 a day, unscripted | Show that you are open and busy | Phone |

One offer post a month replaces a Trust slot. Never more: a feed that is mostly offers trains followers to scroll past.

**Minimum grid for a solo groomer:** Tuesday transformation, Saturday spotlight, Monday openings story. Two feed posts a week done every week beats five done for three weeks.

## Step 2: the 4-week rotation for the Trust slot

The Trust slot is where AI helps most and repeats most. Give it a fixed rotation so a year has 13 passes of each theme with a different angle each time.

| Week | Theme | Example angles (the AI picks one not yet in the log) |
|---|---|---|
| 1 | Health and coat | Matting: why a short clip is often kinder, and when it is a vet visit first (a mat circling a leg, tail, ear or neck, sores, swelling, a bad smell, maggots); nail length and posture; ear hair; seasonal shedding; puppy's first groom timing |
| 2 | How we work | Drying method; one-on-one vs. cage-free; how long a groom takes and why; what we do when a dog panics; cleaning between dogs |
| 3 | People | Groomer intro; certification or course just completed; why I started; a day in numbers |
| 4 | Money and policy, said kindly | Why doodles cost more; what the no-show fee protects; rebooking cadence by coat type; what is included vs. add-on |

Week 4 is the one most owners skip and the one that saves the most front-desk arguments. A post explaining the matting fee before a client is charged is cheaper than the dispute after.

## Step 3: the fact sheet

One page, updated monthly, pasted at the top of every AI session. Everything the AI may state as fact comes from here. If it is not on the sheet, the AI must not say it.

```
BUSINESS FACT SHEET - updated [date]
Name / area served: 
Services and starting prices (only those you are willing to see in public): 
Hours: 
Booking method (link, phone, text): 
Current lead time for new clients: 
Policies worth mentioning (deposit, vaccines, late fee): 
Groomers (first names, specialties, credentials that are real): 
This month: openings, closures, events, price changes, new add-ons: 
Never say: [e.g. "hypoallergenic", "vet-approved", "guaranteed", "sedation", competitor names, medical claims]
Photo consent: only dogs on the approved list this week
Always say, where it fits: hurt or ill pet, call a vet now. Tight circling mats, sores, swelling, bad smell or maggots: vet first.
Openings: leave blank; I fill them in on Monday.
```

## Step 4: the calendar spreadsheet

A Google Sheet with these columns. It is the plan, the approval queue and the log in one.

| Column | Example | Filled by |
|---|---|---|
| Date | 2027-01-12 | AI |
| Slot | Transformation | AI, from the grid |
| Platform(s) | IG, FB, GBP | AI, from the grid |
| Angle | Bernedoodle, first groom in 10 weeks, kept 1 inch | You (from photo notes) |
| Photo file | IMG_2231-2232 | You |
| Consent | Y | You |
| Caption | ... | AI |
| First line (hook) | "Ten weeks of growth, still fluffy." | AI |
| Call to action | Book link in bio / text 555-0100 | AI, rotating 3 variants |
| Status | Draft / Approved / Scheduled / Posted | You |
| Result (30 days later) | Reach 412, saves 9, DMs 2, bookings 1 | You, monthly |

The Result column is what turns this from a chore into a learning loop. Once a month, paste the sheet back into the AI and ask which slots and hooks earned DMs and bookings (prompt in [prompts-and-templates.md](prompts-and-templates.md)).

## Step 5: have the AI fill a month

The monthly planning session takes about 20 minutes:

1. Paste the fact sheet, the slot grid, the rotation table, and the last 8 weeks of the log (Date, Slot, Angle, First line only).
2. Ask for next month's rows with Angle, First line and Call to action filled for the Trust, Openings and offer slots. Transformation and Spotlight rows stay blank until photos exist.
3. Read every row. Delete anything generic. A good test: could a groomer in another state post this unchanged? If yes, it needs a local or personal detail or it goes.
4. Add the seasonal anchors yourself before the AI plans around them.

**Seasonal anchors for a US groomer (model knowledge; see [03-pet-marketing seasonal campaigns](../../../03-pet-marketing/seasonal-and-holiday-campaigns/)):**

| Month | Anchor | Post at least |
|---|---|---|
| Jan | Post-holiday coat recovery, slow weeks | 2 openings posts a week |
| Mar-Apr | Shedding season, mud, Easter photos | De-shed add-on explainer |
| May-Jun | Summer cuts, "do not shave a double coat" | Trust post on double coats |
| Jul | Fireworks anxiety, heat | Mobile: heat policy |
| Sep | Back-to-school, new routines | Rebooking cadence post |
| Oct | Halloween photos | Spotlight with costumes |
| Nov | Holiday booking deadline | Three "book by" posts, starting 6 weeks out |
| Dec | Sold-out notice, waitlist, gift cards | Waitlist post, thank-you post |

## Worked example: one week for a 3-groomer salon

Assumptions: salon at about $35k a month, average ticket $78 (unsourced estimate), two open slots this week.

| Day | Post | Time to produce with AI |
|---|---|---|
| Mon | Story + GBP post: "Two spots left this week: Wed 10:00 with Dana (small dogs), Fri 1:30 with Luis. Text 555-0100. We ask everyone a quick health and bite question before we confirm; new dogs, a few more." | 4 min |
| Tue | Carousel: senior Shih Tzu, matted to comfortable. Caption from the groomer's 3 notes | 8 min |
| Thu | Trust, week 4: "Why your doodle's groom costs more than your neighbour's Lab" | 10 min |
| Sat | Spotlight: Biscuit's 20th visit | 5 min |

If the Monday openings post fills one of the two gaps every other week, that is 26 x $78 = about $2,000 a year in revenue, about $880 of it kept by a commission salon, from a four-minute weekly post. That single slot justifies the calendar; treat everything else as brand upkeep.

## What the AI should not decide

- **Posting frequency.** It will always suggest more.
- **Which dog photos are usable.** Consent and quality are yours.
- **Prices and policies.** From the fact sheet only.
- **Trends.** A model does not know what audio is trending this week; in-app trend tools do. Sprout Social's research found a third of consumers think brands jumping on viral trends is embarrassing ([Sprout Social](https://sproutsocial.com/insights/press/the-days-of-trend-chasing-are-over-new-research-from-sprout-social-reveals-a-third-of-consumers-think-jumping-on-viral-trends-is-embarrassing-for-brands/)). A groomer can skip most of them.

## How a groomer makes money with this

- Build the slot grid and fact sheet this week (about 90 minutes). They are reused every week for a year.
- Make Monday the openings slot and track how many of those slots fill. At a $78 ticket, one extra filled slot every two weeks is about $2,000 a year in revenue ($880 kept in a commission salon); for a mobile van at $110 it is about $2,860 ($2,430 kept).
- Put one "money and policy" Trust post in the calendar every month. Fewer price and matting-fee disputes is a retention gain even though no dashboard will show it.
- Fill the Result column monthly. After three months, drop the slot with the fewest DMs and saves and double the best one.
- Keep the grid small enough to survive your busiest week. November and December are when the calendar matters most and when owners abandon it.
