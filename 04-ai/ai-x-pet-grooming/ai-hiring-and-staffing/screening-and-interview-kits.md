---
title: Screening questions and interview kits built with AI
domain: ai
type: ai-hiring-and-staffing
angle: screening-and-interview-kits
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: capacity
related: [_overview.md, job-ad-and-sourcing.md, legal-limits-on-ai-hiring.md, mistakes-and-failure-modes.md, ../../prompt-library/hiring-and-training-prompts.md, ../ai-staff-training-and-sops/_overview.md, ../../../02-pet-grooming/hiring-training-retention/interview-and-working-test.md, ../../../02-pet-grooming/hiring-training-retention/hiring-by-business-type-and-mistakes.md, ../../../02-pet-grooming/safety-animal-handling/_overview.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Screening questions and interview kits built with AI

The rule for this file: **AI builds the yardstick, a human measures the people.** A grooming shop gets 5 to 30 applicants for an opening (unsourced estimate). There is no volume problem for a ranking algorithm to solve, and automated ranking is exactly what the new laws regulate (see [legal-limits-on-ai-hiring.md](legal-limits-on-ai-hiring.md)). What a small shop lacks is structure: the same questions for everyone, written scoring, and fast replies. AI produces that in an hour.

The trade content of interviewing, including how to run a working test, is in [interview and working test](../../../02-pet-grooming/hiring-training-retention/interview-and-working-test.md).

## The kit: six documents

| # | Document | Used when | Time with AI |
|---|---|---|---|
| 1 | Role scorecard | Before posting | 10 min |
| 2 | Application screener (5 questions) | With the application | 5 min |
| 3 | 15-minute phone screen script | Within 24 hours of applying | 10 min |
| 4 | Working-test rubric | Paid working interview | 15 min |
| 5 | Reference call script | Before the offer | 5 min |
| 6 | Reply templates (yes / not now / no) | Same day, every applicant | 10 min |

## 1. Role scorecard

```
Build a hiring scorecard for a [finished groomer] at my shop. SHOP FACTS: [paste block from
job-ad-and-sourcing.md].
Give 6 criteria that predict success in THIS job, each with: what a 1, 3 and 5 looks like
in observable behaviour, and whether I assess it in the phone screen, working test or
reference call. Weight them to total 100. Only job-related criteria: no personality
labels, nothing about age, family, health, nationality or "culture fit".
```

A sound result for a finished groomer looks like this:

| Criterion | Weight | Assessed in |
|---|---|---|
| Finish quality on a common breed trim | 25 | Working test |
| Safe handling and reading dog stress | 25 | Working test |
| Pace (minutes per dog vs. your time standard) | 15 | Working test |
| Reliability history | 15 | References |
| Client communication at check-in and pickup | 10 | Phone screen, role-play |
| Fit with schedule and pay structure | 10 | Phone screen |

## 2. Application screener

Ask at most five questions. Each must be about the job, and each must be one you would ask every applicant.

| Ask | Do not ask |
|---|---|
| How many years have you groomed full-time, start to finish? | How old are you? When did you graduate? |
| Which days from Tue-Sat can you work 8-4? | Do you have kids? Who watches them? |
| This job involves lifting up to 30 lb alone, and heavier dogs with a tub lift or second person. Can you do that with or without accommodation? | Do you have any injuries or health conditions? |
| Are you legally authorized to work in the US? | Where are you from? Are you a citizen? |
| Attach three photos of recent grooms you did yourself. | Attach a photo of yourself. |
| What pay structure are you looking for? | What do you make now? (banned in many states, from model knowledge; check yours) |

Prompt to check your own list:

```
Here are my screening questions for a groomer job in [state]. Flag any that are unlawful
or risky under federal or [state] law and explain why in one line each. Suggest a
job-related replacement. Then tell me what you are unsure about so I can check locally.
```

The model's legal review is a first pass, not clearance.

## 3. Phone screen script (15 minutes)

```
Write a 15-minute phone screen for a [groomer] applicant. Open with 60 seconds selling the
job using SHOP FACTS. Then 6 questions, each tied to a scorecard criterion, with what a
strong and a weak answer sound like. Include: "Tell me about a dog you refused or stopped
grooming and why", "Walk me through a matted doodle whose owner wants it left long", and
"What made you start looking?" End with next step: a paid 3-hour working interview.
```

Take notes against the scorecard during the call, in your own words.

## 4. Working-test rubric

The working test is the real interview. Pay for it (unpaid trial shifts are a wage-law problem in most states; check locally). Use a dog whose owner has agreed.

```
Create a one-page working-test rubric for a groomer doing one bath-and-full-groom on a
[small doodle / shih tzu]. Sections: handling and safety (restraint, table manner, dryer
use, never leaving dog unattended), prep and bath, clipper work, scissoring and finish,
sanitation, time vs. my standard of [90] minutes, and how they speak to the dog and to me.
For each: 1-5 with a one-line description of 1, 3, 5. Add three automatic-fail items.
```

Automatic fails worth having: dog left unattended on a table or in a grooming loop, rough correction, dryer heat on a caged dog. Safety background is in [safety and animal handling](../../../02-pet-grooming/safety-animal-handling/_overview.md).

## 5. Reference script

```
Write a 5-minute reference call script for a former employer of a groomer. 6 questions,
factual and job-related: dates, role, dogs per day, reliability, any safety incidents,
"would you rehire?". Include a polite opener for a reluctant salon owner.
```

## 6. Same-day replies

Reply fast. A good groomer may text three shops and take the first paid working interview offered.

**Yes:** "Hi [Name], it's [Owner] at [Shop]. Your grooms look great, especially the [breed]. Can you do a 15-minute call today or tomorrow? I'm free at [time] or [time]."

**Not now:** "Hi [Name], thanks for applying. We need two years of finished grooming for this role. We do hire bathers with a paid path to groomer. Want details?"

**No:** "Hi [Name], thank you for applying to [Shop]. We've decided not to move forward for this role. I appreciate your time and wish you well."

A human sends these. If you automate the "yes" text from a form, keep the "no" decision manual.

## Using AI on the applications themselves: the safe way

Sometimes you want help reading a stack of applications. That is where care is needed.

| Use | Risk level | Conditions |
|---|---|---|
| "Turn my phone-screen notes into scorecard format" | Low | You wrote the notes and assign the scores |
| "Summarize each application into years of experience, availability, pay ask" | Medium | Remove name, photo, address, graduation dates first; read every application yourself anyway |
| "Rank these 12 applicants" or "which should I reject?" | High | Do not. This is the automated-decision use that NYC, Illinois, California and Colorado rules target |
| AI video-interview scoring, voice or face analysis | High | Not for a small shop. Illinois regulates AI video interviews separately; see [legal limits](legal-limits-on-ai-hiring.md) |

Two more cautions:

- **Privacy.** An application contains a person's phone, address and work history. Use a paid plan with training on your data switched off, or strip identifiers. See [privacy and client data](../../risks-and-compliance/privacy-and-client-data.md).
- **Records.** Keep the scorecard, notes and your written reason for each hire and rejection. California's rules extend employment-record retention, including automated-decision data, to four years ([California Civil Rights Department](https://calcivilrights.ca.gov/2025/06/30/civil-rights-council-secures-approval-for-regulations-to-protect-against-employment-discrimination-related-to-artificial-intelligence/)). Four years is a sensible default anywhere.

## Worked example: a 10-day hire

Three-groomer salon, one groomer gave two weeks' notice.

| Day | Action | AI time |
|---|---|---|
| 0 | Scorecard, ad, screener, reply templates generated and posted | 60 min |
| 1-4 | 9 applicants; owner reads all, texts 4 "yes" the same day | 5 min each |
| 2-5 | 4 phone screens with the script; 2 advance | 15 min each |
| 6-8 | 2 paid working interviews (3 hours x $20 = $60 each) | Rubric printed |
| 9 | References, offer | Offer letter draft (HIR-06 in the [prompt library](../../prompt-library/hiring-and-training-prompts.md)) |
| 10 | Accepted; starts in 2 weeks | |

Vacancy: about two weeks instead of the eight assumed in [turnover cost math](../../../02-pet-grooming/hiring-training-retention/turnover-cost-math.md). At about $1,000 a week of contribution per table (unsourced estimate), six weeks saved is about $4,200 to $6,000, the lower figure if the other groomers absorb some of the dogs. Not every search goes this well; the kit is what makes speed possible when a candidate appears.

## How a groomer makes money with this

- Build the six documents once, save them in one folder, reuse for every opening.
- Reply to every applicant the same day. It is free, and slow replies lose people.
- Pay for a working interview and score it on paper. One bad hire who injures a dog costs more than a year of careful hiring.
- Never let the model pick. Write one sentence on why each person was advanced or declined.
- Keep the file for four years.
