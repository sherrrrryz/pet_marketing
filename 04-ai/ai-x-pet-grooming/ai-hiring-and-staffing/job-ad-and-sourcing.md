---
title: Writing groomer job ads and sourcing candidates with AI
domain: ai
type: ai-hiring-and-staffing
angle: job-ad-and-sourcing
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: capacity
related: [_overview.md, screening-and-interview-kits.md, compensation-modeling.md, legal-limits-on-ai-hiring.md, tools-and-vendors.md, ../../prompt-library/hiring-and-training-prompts.md, ../../ai-x-marketing/generative-copywriting/_overview.md, ../../../02-pet-grooming/hiring-training-retention/recruiting-channels-and-job-ads.md, ../../../02-pet-grooming/hiring-training-retention/groomer-shortage-data.md, ../../../02-pet-grooming/staffing-compensation/wage-benchmarks-us-canada.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Writing groomer job ads and sourcing candidates with AI

A job ad is a sales page aimed at a groomer who already has a job. Most salon ads read like a list of demands. AI is good at fixing that quickly, and at producing the ten small variations a hiring push needs (board post, Facebook group post, Instagram story, text to past applicants, flyer for the grooming school). Which channels work for groomers is covered in [recruiting channels and job ads](../../../02-pet-grooming/hiring-training-retention/recruiting-channels-and-job-ads.md); this file is about producing the material.

## What a groomer wants to read in the first five lines

1. Pay, as a number range and the formula behind it (commission %, what the base is, who keeps tips).
2. Dogs per day and whether there is a bather.
3. Schedule: days, hours, weekends.
4. What you refuse to do to staff: no double-booking, right to refuse aggressive dogs, breaks.
5. Equipment and environment: tables, dryers, air conditioning, kennel-free or not.

If the AI draft opens with "We are a passionate, fast-paced team", delete the paragraph.

## Step 1: feed the model facts, not adjectives

Fill this in once and reuse it for every prompt in this folder.

```
SHOP FACTS
Business: [name], [city, state], [salon / mobile / home-based], open since [year]
Role: [groomer / bather / bather-to-groomer trainee / front desk]
Pay: [e.g. 50% commission on grooming services, base excludes retail; tips 100% to groomer;
     typical groomer here earns $X-$Y a week]
Pay guarantee: [e.g. $18/hour minimum for the first 60 days while building a column]
Dogs per day: [6-7], average ticket $[76], bather support: [yes, 1 bather per 3 groomers]
Schedule: [Tue-Sat 8-4, no Sundays]
Benefits: [paid CE day per year, shears sharpening paid, 5 PTO days after 6 months]
Policies staff like: [no muzzled-dog pressure, 2 matted-dog limit per day, owner handles complaints]
Equipment: [hydraulic tables, HV dryers, tub lift]
Must-haves: [2 years finished grooming, own tools, reliable transport]
Deal-breakers: [none beyond must-haves]
```

## Step 2: the ad prompt

```
You are writing a job ad for a pet grooming business. Use only the SHOP FACTS below.
Do not invent benefits, pay or policies. If a fact is missing, write [MISSING: ...].

Write three versions:
A) Job-board ad, 250-350 words. First line = role + pay range + city. Then schedule,
   dogs per day, bather support, what we promise staff, must-haves (max 4), how to apply.
B) Facebook groomer-group post, under 120 words, first person from the owner, plain voice.
C) Text message to a past applicant, under 300 characters, naming the business and ending
   "Reply STOP to opt out". (Send it 10am-7pm, Monday to Saturday.)

Rules: no "rockstar", "fast-paced", "family", "passionate". No age-coded or gendered words
(young, energetic, girl, recent grad, digital native). State must-haves as job tasks
("lift 30 lb alone, heavier dogs with a tub lift or second person") not as traits. Include "We are an equal
opportunity employer." End each with a single clear way to apply.

SHOP FACTS:
[paste]
```

Then run a second pass:

```
Review this job ad as an employment lawyer and as a skeptical groomer with 5 years' experience.
List (1) any wording that could discourage or exclude a protected group, (2) any claim a
groomer would not believe, (3) anything a groomer would want to know that is missing.
Then rewrite.
```

## A finished example (job-board version)

> **Pet Groomer, $1,100-$1,400/week + tips, Tue-Sat, [City]**
>
> 50% commission on grooming, you keep 100% of tips, $18/hour floor for your first 60 days while your column fills. Our three groomers average 6-7 dogs a day at a $76 ticket, with a full-time bather doing prep and drying.
>
> Schedule: Tuesday to Saturday, 8 to 4. Closed Sunday and Monday.
>
> What we promise: no double-booking, a limit of two matted dogs a day, you may refuse a dog you judge unsafe, the owner takes complaint calls. Hydraulic tables, tub lift, HV dryers, AC that works.
>
> You need: two years as a finished groomer, your own hand tools, and comfort lifting 30 lb, with a tub lift or second person for heavier dogs.
>
> To apply: text "GROOM" and three photos of your recent work to [number]. We reply the same day. Paid working interview. Equal opportunity employer.

The pay range must be true. $2,450 a week of revenue at 50% is $1,225, so $1,100-$1,400 is honest for a normal week at this shop; say so if slow weeks pay less (about $800 in the [pay model](compensation-modeling.md)) (unsourced estimate for a salon at about $35,000 a month across three groomers).

## Pay ranges in ads: check your state

Several states require a pay range in job postings. As of December 2026 these include Colorado (all employers), New York (4+ employees, [NY DOL](https://dol.ny.gov/system/files/documents/2023/10/p687-pay-transparency-law-for-employers_0.pdf)), Illinois (15+, [IDOL](https://labor.illinois.gov/faqs/equal-pay-act-salary-transparency-faq.html)), California (15+), Washington (15+) and Massachusetts (25+, [Mass.gov](https://www.mass.gov/info-details/pay-transparency-in-massachusetts)); figures without their own link are from [Paycor's state guide](https://www.paycor.com/resource-center/articles/pay-transparency-laws-by-state/). Other states have joined since, so check your state labor department. A grooming shop under the size threshold is often exempt, but posting the range is good practice anyway: for groomers it is the first filter. For benchmarks see [wage benchmarks](../../../02-pet-grooming/staffing-compensation/wage-benchmarks-us-canada.md). The only federal figure is for the wider "animal caretakers" group: median $35,360 a year in May 2025 per the [BLS Occupational Outlook Handbook](https://www.bls.gov/ooh/personal-care-and-service/animal-care-and-service-workers.htm). Finished groomers on commission usually sit well above it.

## Sourcing: where AI helps and where it does not

| Channel | AI task | Limit |
|---|---|---|
| Job boards (Indeed and others) | Ad versions, refresh every 14 days, screener questions | Board algorithms decide who sees it |
| Local groomer Facebook groups | Post in owner's voice; reply drafts for comments | Read group rules first; many ban repeat posts |
| Grooming schools and academies | Email to the placement contact, one-page "why work here" sheet | A relationship, not a blast |
| Your own bathers | A written bather-to-groomer path (see [apprenticeship](../../../02-pet-grooming/hiring-training-retention/bather-to-groomer-apprenticeship.md)) | Takes 6-18 months |
| Staff referrals | Referral bonus announcement and a text staff can forward | Needs a real bonus |
| Past applicants | Re-contact text, version C above | Only people who applied to you and have not asked you to stop |
| Clients and neighbours | A counter sign and a GBP post: "We're hiring a bather" | Yields bathers and front desk more than groomers |
| Vet techs, kennel staff, shelter workers | Ad variant for career-changers into a trainee role | You must be able to train |

Do not ask an AI agent to scrape groomers' personal profiles and message them in bulk. It breaks platform terms, reads as spam in a small trade where everyone talks, and text blasts to people who never contacted you carry the consent problems described in [TCPA and AI calls and texts](../../risks-and-compliance/tcpa-and-ai-calls-texts.md).

### School outreach prompt

```
Write a 120-word email from me, owner of [shop], to the placement coordinator at
[grooming school]. Goal: be the first shop they think of for graduates. Offer: a paid
4-week mentored start, $[X]/hour guaranteed, a path to [50]% commission, and I will come
do a free demo on hand-scissoring for the class. Ask for a 10-minute call. Plain voice,
no exclamation marks.
```

## Free vs sponsored posting math

Indeed allows free posts (regional Indeed pages describe a cap of three a month, each live up to 30 days) and charges for sponsored jobs by click or by started application, with the price shown before you commit ([Indeed pricing](https://www.indeed.com/hire/pricing); [how pricing works](https://www.indeed.com/hire/resources/howtohub/how-pricing-works-on-indeed)). I could not confirm a current per-application price for a groomer role, so check the setup screen.

Decision rule with the working number from the [overview](_overview.md): an empty groomer table with clients waiting costs about $700 a week in contribution if the other groomers absorb some of the dogs, up to $1,000 if they do not.

| Spend | Break-even |
|---|---|
| $150 on a sponsored post | Pays back if it shortens the vacancy by 1.1 working days |
| $500 referral bonus to staff | Pays back if it saves 3 to 4 working days |
| $1,000 sign-on bonus, paid after 90 days | Pays back if it saves 1 to 1.5 weeks |

Small shops underspend on hiring because the cost of the empty table never arrives as an invoice.

## Always-on hiring

Keep one evergreen "we always talk to good groomers" post live and have AI refresh the wording every two weeks. Having two or three warm contacts can shorten the next vacancy.

```
Here is my current job ad. Rewrite it with a new first line and a different lead benefit
(last time I led with pay; this time lead with schedule). Keep every fact identical.
```

## How a groomer makes money with this

- Fill in the SHOP FACTS block today. It powers every hiring prompt you will run.
- Post version A on one board for free, version B in two local groomer groups, and send version C to past applicants who have not asked you to stop texting. Total time under an hour.
- Put real pay math in the first line. An honest $1,100-$1,400 a week beats "competitive pay".
- Email the nearest grooming school this week with the outreach prompt.
- If the table is empty and clients are waiting, spend money: any spend under $700 that saves a week pays for itself.
