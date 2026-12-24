---
title: Prompts and templates for pet-owner behavior data
domain: ai
type: ai-pet-owner-behavior-data
angle: prompts-and-templates
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [_overview.md, playbook.md, first-party-data-you-already-have.md, public-data-sources.md, ../../prompt-library/_overview.md, ../../ai-x-marketing/ai-review-management/_overview.md, ../../ai-x-marketing/ai-personalization-and-segmentation/_overview.md, ../../../01-marketing/marketing-analytics-attribution/how-did-you-hear.md, ../../../01-marketing/market-research-segmentation/customer-surveys-and-interviews.md, ../../../05-lead-conversion/pet-industry-specifics/grooming-scripts-and-templates/, ../../../06-skills/analytics-and-reporting/]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Prompts and templates for pet-owner behavior data

Copy-paste material for the routine in [playbook.md](playbook.md). The master prompt collection for the whole domain is [../../prompt-library/_overview.md](../../prompt-library/_overview.md); only prompts specific to behavior data are here. All prompts assume a de-identified export (no names, phones, emails, addresses) and a chat tool that can open uploaded files and run code on them. Replace bracketed text.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## 1. Intake question (the most valuable template in this folder)

### Online booking form

```
How did you first hear about us? (required, pick one)
( ) Google search
( ) Google Maps
( ) An AI assistant (ChatGPT, Gemini, Google's AI answer, etc.)
( ) Friend, family or neighbour  -> Who can we thank? ________
( ) My vet, trainer, shelter or pet store -> Which one? ______
( ) Facebook group or Nextdoor
( ) Instagram or TikTok
( ) Saw the shop / saw the van
( ) Yelp or another review site
( ) Other: ________
```

Optional second question, shown only if a search or AI option was chosen:

```
Before contacting us, where else did you look? (tick any)
[ ] Our Google reviews  [ ] Our website  [ ] Our Instagram/Facebook
[ ] Asked someone       [ ] Nowhere, booked straight away
```

### Phone or counter script

> "And so I can thank the right person, how did you first hear about us?" (pause) If "online": "Was that a Google search, the map, or one of the AI assistants like ChatGPT?"

### Tag values (use exactly these so exports stay clean)

`google_search`, `google_maps`, `ai_assistant`, `referral_person`, `referral_pro`, `fb_nextdoor`, `ig_tiktok`, `drive_by`, `review_site`, `other`, `unknown`

Rules: one tag per client, set once at first visit, never overwritten. Record the first source named, not the last thing checked.

## 2. Build the client sheet from raw exports

```
I run a dog grooming business. Attached are de-identified CSV
exports: clients, pets, appointments (24 months), sales (12 months).

Using code, not estimation:
1. Report the row count and column names you read from each file.
2. Build one table with one row per client_id and these columns:
   zip, how_heard, first_visit_date, last_visit_date,
   next_booked_date, visits_last_12mo, avg_days_between_visits,
   spend_last_12mo, avg_ticket, add_on_count_12mo, no_shows_12mo,
   primary_pet_breed, primary_pet_age_years, preferred_contact.
   Count only completed appointments as visits. Treat multi-pet
   same-day appointments as one visit.
3. Normalise breed spellings into groups: doodle/poodle mix,
   small drop coat (shih tzu, maltese, yorkie, etc.), double coat,
   short coat, terrier/wire, cat, other. Show me the mapping.
4. Give me total revenue last 12 months and count of clients with
   1+ visits in the last 12 months so I can check them against my
   software: my figures are $[X] and [N].
5. If the totals differ by more than 1%, stop and list likely
   causes instead of continuing.
6. Give me the table as a downloadable CSV.
```

## 3. The five review questions

Run after the sheet reconciles.

```
From the client table, using code:
A. OVERDUE: list client_ids where next_booked_date is blank and
   days since last_visit > 1.5 x avg_days_between_visits (use 56
   days if they have only one visit). Sort by spend_last_12mo
   descending. Give count and total 12-month spend of the group.
B. SOURCE QUALITY: for each how_heard value, for clients whose
   first visit was 6-18 months ago: number of clients, % with 3+
   visits in their first 6 months, average first-12-month spend.
   Flag any row with fewer than 20 clients as "too few to judge".
C. GEOGRAPHY: clients, revenue and new clients (last 90 days) by
   zip, with each zip's share of total revenue.
D. INTERVAL: median avg_days_between_visits by breed group, and
   overall.
E. TOP 20%: what share of revenue comes from the top 20% of
   clients by spend, and what are their most common breed group,
   zip and how_heard?
Present each as a small table. After the tables, give at most 5
observations, each tied to a number in the tables. Do not suggest
causes you cannot see in the data; label any guess as a guess.
```

Capacity grid (needs the appointments file and your opening hours):

```
My groomers and bookable hours are: [name: days, hours, dogs/day].
From the appointments file, for the last 13 weeks, show % of
capacity booked by weekday and by groomer. List the 3 emptiest
recurring slots.
```

## 4. Review mining for behavior signals

Paste review text (reviews are already public; still remove any full names).

```
Below are [N] customer reviews of my grooming business and [N] of
two competitors, labelled.
1. For my reviews: list the 8 most frequent themes with a count of
   reviews mentioning each and one short representative phrase.
2. Which breeds, temperaments (anxious, senior, puppy) and
   services are named, with counts?
3. What do competitor reviewers praise that mine never mention?
4. What do 1-3 star reviews (mine and theirs) complain about?
5. Write 3 review-request lines. I will pick one and send the same
   words to every client, happy or not. Ask an open question only. Do not suggest a topic, a breed, a
   service or a rating, and do not offer anything in return.
```

Counts from pasted text are approximate; for more than about 150 reviews upload them as a file. Incentives and scripted reviews breach platform and FTC rules: see [ai-review-management](../../ai-x-marketing/ai-review-management/_overview.md).

## 5. What do clients ask before they book

Export or copy 50-100 enquiry threads (texts, DMs, chat logs), strip names and numbers.

```
These are first-contact conversations with a grooming business.
1. Classify each enquiry's first question: price, availability,
   breed/size accepted, matting, anxious/aggressive dog,
   vaccinations, location/service area, other. Give counts.
2. For enquiries that did not end in a booking, what was the last
   message and who sent it? Count by pattern (no reply from us,
   price given then silence, no slot soon enough, etc.).
3. Median time from their first message to our first reply.
4. Draft answers to the top 5 questions for my website FAQ and my
   saved replies, in a plain friendly voice, under 60 words each.
   Leave [PRICE] and [POLICY] placeholders; do not invent them.
   Every answer about a hurt or ill pet says: call a vet now. Every answer
   about matting says: a mat circling a leg, tail, ear or neck, or sores,
   swelling, a bad smell or maggots needs a vet first. Every answer about
   availability or booking asks about bites, health, age and vaccines
   before any time or link. Give no medical advice.
```

The answers to question 2 usually point at speed and price handling; see [speed-to-lead](../../../05-lead-conversion/general/speed-to-lead/) and [pricing disclosure and quotes](../../../05-lead-conversion/general/pricing-disclosure-and-quotes/).

## 6. AI visibility spot-check (run it yourself, quarterly)

Type each into ChatGPT, Gemini and Google AI Mode, logged out or in a fresh chat, and record results in the table.

```
1. Who are the best dog groomers in [town, state]?
2. I have a [breed] who is [anxious / matted / a senior]. Which
   groomer near [neighbourhood] would you recommend and why?
3. How much does it cost to groom a [breed] in [town]?
4. Is [your business name] a good groomer? What do people say?
5. Mobile dog groomers that come to [ZIP]?
```

| Date | Tool | Prompt # | Named? (position) | What it said about us | Wrong facts | Source it cited |
|---|---|---|---|---|---|---|
| | | | | | | |

Answers vary run to run; record what you see, and treat one run as an anecdote. Fixing what it gets wrong is covered in [ai-search-and-aeo](../../ai-x-marketing/ai-search-and-aeo/_overview.md).

## 7. Lapsed-client one-question survey

Text (to clients with marketing-text consent and no opt-out since, 10am-7pm Monday to Saturday, no legal holidays; first take out open complaints and pets that have died; rules in [TCPA file](../../risks-and-compliance/tcpa-and-ai-calls-texts.md)):

> "Hi [Name], it's [Groomer] at [Shop]. We haven't seen [Pet] in a while and I'd rather know than guess. Was it 1) timing/availability 2) price 3) something about the groom 4) moved or other? Just reply with a number. Thanks either way. Reply STOP to opt out."

Tally replies in a sheet. Thirty replies is enough to see the top reason. An honest "3" deserves a personal call from the owner, not an automated coupon.

## 8. Local demand pull

The Census prompt is in [public-data-sources.md](public-data-sources.md). Companion prompt once you have both tables:

```
Table 1: my revenue and client count by ZIP. Table 2: households,
median income and % over $100k by ZIP from the Census.
Compute my clients per 1,000 households for each ZIP. Rank ZIPs by
(households over $100k) x (1 - my penetration relative to my best
ZIP). Show the arithmetic. These are rough screening numbers; say
so in the output.
```

## 9. One-page quarterly data sheet (fill in by hand or have AI fill it)

```
QUARTER ____            Active clients ____   New ____   Lost ____
Revenue ____   Visits ____   Avg ticket ____   Median interval ____ d
Pre-booked at checkout ____%     No-show rate ____%
Overdue, nothing booked: ____ clients (____% of active)

NEW CLIENTS BY SOURCE        n     % kept (3+ visits)
google_search / maps        ___    ___
ai_assistant                ___    ___
referral_person             ___    ___
referral_pro                ___    ___
fb_nextdoor / ig_tiktok     ___    ___
drive_by / other            ___    ___

TOP 3 ZIPs: ____ (__%)  ____ (__%)  ____ (__%)
Missed calls (open hours): ____ of ____ inbound
Google profile: calls ____  directions ____  site clicks ____
Reviews: count ____  rating ____  newest ____ days old
AI spot-check: named in ____ of 15 answers

DECISIONS:  STOP ________  START ________  FIX ________
```

## Guardrails to append to any data prompt

```
Rules: use code for all arithmetic. Report row counts. Never
fabricate a row, a client or a statistic. If a column is missing
or ambiguous, ask me instead of assuming. Mark any group smaller
than 20 as too small to draw conclusions from.
```

## How a groomer makes money with this

1. Install template 1 today; it is the only one that cannot be done retroactively.
2. Run templates 2 and 3 once a quarter and contact the overdue list within 48 hours: a win-back text to clients who agreed to marketing texts, a call or email to the rest. First take out anyone who opted out, has an open complaint, or whose pet has died. Ask "Any change in health, or any bite, since last time?" before you give anyone a time.
3. Run template 5 once: the top five pre-booking questions, answered on the website and in saved replies, shorten reply time and lift enquiry-to-booking conversion. On 60 enquiries a month, moving conversion from 50% to 55% is 3 extra new clients a month; at about $390 first-year value each (see [how-owners-find-groomers.md](how-owners-find-groomers.md)) that is roughly $14,000 a year in sales, about $6,000 kept in a commission salon with open slots (unsourced estimate of effect size).
4. Use template 7 before changing prices or policies: thirty honest replies are better evidence than any national survey.
