---
title: Hiring and training prompts - job ads, interviews, onboarding, coaching and retention
domain: ai
type: prompt-library
angle: hiring-and-training-prompts
applies_to: [salon, mobile, multi-location]
revenue_lever: capacity
related: [_overview.md, setup-prompts.md, operations-prompts.md, ../ai-x-pet-grooming/ai-hiring-and-staffing/_overview.md, ../ai-x-pet-grooming/ai-staff-training-and-sops/_overview.md, ../ai-x-pet-grooming/ai-multi-location-and-franchise-ops/_overview.md, ../risks-and-compliance/_overview.md, ../../02-pet-grooming/hiring-training-retention/recruiting-channels-and-job-ads.md, ../../02-pet-grooming/hiring-training-retention/interview-and-working-test.md, ../../02-pet-grooming/hiring-training-retention/onboarding-and-sops.md, ../../02-pet-grooming/hiring-training-retention/bather-to-groomer-apprenticeship.md, ../../02-pet-grooming/staffing-compensation/commission-rates-and-math.md, ../../05-lead-conversion/general/front-desk-training-and-accountability/]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Hiring and training prompts

Fifteen prompts for the part of the business that caps revenue once the book is full: finding, training and keeping people. An empty grooming table in a 3-groomer salon doing ~$35,000 a month is roughly $11,000-$12,000 of monthly revenue not earned, so a hire made three weeks sooner is worth about $8,000 in sales, or roughly $3,400 after the new groomer's pay, supplies and card fees (unsourced estimate, assuming the table would be full).

Home-based solo groomers can skip most of this file, except HIR-08 and HIR-09 if you ever train a helper, and HIR-10 for practising your own phone and check-in lines.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## Legal lines (short version)

- **Do not let AI decide who gets hired.** Use it to write ads, questions and scorecards, and to organise your own notes. Automated screening or ranking of candidates is regulated in some places (New York City requires a bias audit and notice; Illinois has required notice since January 1, 2026; California has anti-discrimination and record rules; Colorado's SB 26-189 takes effect January 1, 2027, with enforcement paused by a court order). Detail in [legal-limits-on-ai-hiring.md](../ai-x-pet-grooming/ai-hiring-and-staffing/legal-limits-on-ai-hiring.md) and [risks-and-compliance](../risks-and-compliance/_overview.md).
- **Do not paste applicant resumes or staff personal details into a consumer chat tool** without thinking about where that data goes; see [privacy-and-client-data.md](../risks-and-compliance/privacy-and-client-data.md).
- **Offer letters, handbooks, pay plans and terminations** touch state employment law (overtime, tip rules, final pay, non-competes, contractor status). The prompts below produce drafts to take to an employment lawyer or your payroll provider's HR service. Start with [employee-vs-contractor-classification.md](../../02-pet-grooming/staffing-compensation/employee-vs-contractor-classification.md) and [non-competes-and-client-ownership.md](../../02-pet-grooming/hiring-training-retention/non-competes-and-client-ownership.md).

## Hiring

### HIR-01 Role scorecard

**Feed in:** the role and what your best person in it does. **Good output:** 4-6 outcomes with numbers, and must-have versus trainable skills. Do this before the ad.

```
I am hiring a [GROOMER / BATHER / RECEPTIONIST / MOBILE GROOMER]. Before I write the ad, help me define the job. Ask me five questions about what my best person in this role does differently. Then write a scorecard: the purpose of the role in one sentence; four to six outcomes expected by 90 days, each with a number (dogs per day, rebooking rate, redo rate, add-on rate, on-time starts); skills that are required on day one; skills I will train; and behaviours that would rule someone out. Do not tie any bonus to speed, dog count, reviews or having no injuries.
```

### HIR-02 Job ad

**Feed in:** the scorecard, pay range, schedule, what is good about working for you. **Good output:** 250-350 words that state pay, hours and dog count in the first third, and sound like a person. Channels in [recruiting-channels-and-job-ads.md](../../02-pet-grooming/hiring-training-retention/recruiting-channels-and-job-ads.md).

```
Write a job ad for the role in the scorecard below. Groomers are in short supply and skim ads, so put what they care about first: pay structure and realistic weekly earnings ([RANGE AND HOW IT IS CALCULATED]), schedule ([DAYS, HOURS]), dogs per day, whether there is a bather, equipment provided, and how the book is filled. Then a short honest description of the shop and team, what we expect, and how to apply in one step ([METHOD]). 250 to 350 words in my VOICE. No "rockstar", no "family", no requirement I did not list. Then give a 60-word version for Facebook groomer groups and Indeed's summary field.

SCORECARD: [PASTE]
```

### HIR-03 Screening questions

**Feed in:** the scorecard. **Good output:** 5 questions for a 10-minute phone call, each with what a strong and a weak answer sound like. You make the call.

```
Write five questions for a ten-minute phone screen for this role, based on the scorecard. Each question should reveal something the scorecard requires (speed, handling of difficult dogs, reliability, client manner, pay expectations). For each, describe what a strong answer and a concerning answer sound like. Keep every question job-related and avoid anything touching age, family, health, religion, national origin or other protected topics.
```

### HIR-04 Interview guide and working-test rubric

**Feed in:** scorecard and the dogs you will use for the test. **Good output:** 8 behavioural questions and a scoring sheet with 1-4 descriptions per criterion. Method in [interview-and-working-test.md](../../02-pet-grooming/hiring-training-retention/interview-and-working-test.md).

```
Create (1) eight interview questions that ask for real past examples ("tell me about a time...") tied to the scorecard, and (2) a scoring sheet for a paid working test where the candidate grooms [DOG TYPES]. Criteria: animal handling and safety, technique and finish, time, tool care and cleanliness, communication with me as the "owner", and attitude to feedback. For each criterion describe what a 1, 2, 3 and 4 look like so two people would score the same way. Add the three things that should end the test early for safety.
```

### HIR-05 Reference check script

**Feed in:** the candidate's stated history (no need for names in the chat). **Good output:** 6 questions that get past "they were fine".

```
Write a five-minute reference call script for a groomer candidate. Open with a line that makes a busy salon owner willing to talk. Ask six questions that draw out specifics: dogs per day, reliability, how they handled a difficult dog or an unhappy owner, why they left, whether the referee would rehire them, and what advice they would give me as the next manager.
```

### HIR-06 Offer letter draft

**Feed in:** pay, schedule, start date, status. **Good output:** a plain one-page draft with a list of items to confirm with a lawyer or payroll provider.

```
Draft a one-page offer letter: role, start date, employment status ([EMPLOYEE, W-2 / T4]), schedule, pay structure ([HOURLY / COMMISSION % / HYBRID, WITH EXAMPLE CALCULATION]), tips, tools provided, time off, paid trial period of [X] days, and how to accept. Plain friendly language. I am in [STATE/PROVINCE]. At the end list every clause I should have checked against local employment law before sending, and do not add a non-compete or non-solicit clause unless I ask.
```

### HIR-07 Explain the pay plan

**Feed in:** the plan and three example weeks. **Good output:** a one-page explainer with worked examples a new hire can check against a pay stub. Design in [commission-rates-and-math.md](../../02-pet-grooming/staffing-compensation/commission-rates-and-math.md).

```
Here is how I pay groomers: [PLAN]. Write a one-page explanation for a new hire with three worked examples (a slow week, a normal week, a busy week) showing each step from grooms done to gross pay. Use these numbers: [DOGS, AVERAGE TICKET]. Show the arithmetic so I can check it. In the slow week, flag it if pay divided by all hours worked is below minimum wage of $[X], or if overtime is due. Then tell me anything about the plan a groomer is likely to find unclear or unfair.
```

## Training

### HIR-08 First 30-60-90 days

**Feed in:** scorecard and your SOP list. **Good output:** week-by-week for month one, then milestones, each with a way to check it. See [onboarding-and-sops.md](../../02-pet-grooming/hiring-training-retention/onboarding-and-sops.md).

```
Build an onboarding plan for a new [ROLE] from the scorecard and my list of procedures. Week by week for the first four weeks, then milestones at 60 and 90 days. For each week: what they learn, who teaches it, what they do alone by Friday, and how I check it (observe, sign-off, a number). Day one should include safety, kennel and door rules and our handling standards before any dog is touched. Keep it to one page.

SCORECARD: [PASTE]   PROCEDURES: [LIST]
```

### HIR-09 Training module and quiz from an SOP

**Feed in:** one SOP (from OPS-01 in [operations-prompts.md](operations-prompts.md)). **Good output:** a 10-minute lesson, a demonstration checklist, and 8 questions with an answer key.

```
Turn this procedure into a ten-minute training module: why it matters (one short paragraph with a real consequence), the steps, the three most common mistakes, a checklist I use while watching the trainee do it, and a quiz of eight questions (mix of multiple choice and "what would you do if") with an answer key. Use only what the procedure says.

PROCEDURE: [PASTE]
```

### HIR-10 Role-play practice

**Feed in:** the scenario and your policy. **Good output:** the AI plays a realistic owner and then gives specific feedback. Works well in voice mode on a phone.

```
Play a pet owner so my receptionist can practise. Scenario: [PRICE SHOPPER ON THE PHONE / OWNER UPSET ABOUT A SHAVE-DOWN / OWNER REFUSING THE DEPOSIT / OWNER DECLINING TO REBOOK]. Stay in character, be realistic rather than easy, and respond to what the trainee actually says. After about six exchanges, stop and give feedback: what worked, what to change, and a better version of their weakest line. Tell them if they gave a time or price before asking about bites, health, age and vaccines, or did not send a hurt or ill pet to a vet first. Our relevant policy: [POLICY]. Begin with your first line as the owner.
```

### HIR-11 Rebooking and add-on huddle

**Feed in:** current rates and your scripts. **Good output:** a 15-minute session plan with a practice drill and a one-week target. Scripts in [rebooking-at-checkout-scripts.md](../../03-pet-marketing/rebooking-and-retention/rebooking-at-checkout-scripts.md).

```
Plan a 15-minute team training on rebooking at checkout and offering one add-on. Our current rebook rate is [X]% and add-on rate [X]%. Include: why it matters in dollars for the shop and for commission pay, the exact words to use ([MY SCRIPTS OR "suggest some"]), a two-minute paired practice, and a simple team goal and tally sheet for the coming week. No prizes or quotas, and add-ons are offered only when they suit the dog. The rebooking words end with "We'll check in about health before the day."
```

### HIR-12 Apprenticeship path, bather to groomer

**Feed in:** your services ranked by difficulty, time available for teaching. **Good output:** stages with skills, sign-offs, and pay steps. Background in [bather-to-groomer-apprenticeship.md](../../02-pet-grooming/hiring-training-retention/bather-to-groomer-apprenticeship.md).

```
Design a bather-to-groomer path over [X] months with [X] hours a week of teaching time. Stages from bathing and drying through sanitary trims, feet and faces, short all-over clips, to full breed-pattern grooms. For each stage: skills, the dogs to practise on, what I must see before sign-off, expected dogs per day, and a pay step of [MY IDEA OR "suggest"] tied to signed-off skill and safety, never to speed. Add how I protect client quality while they learn.
```

## Managing and keeping people

### HIR-13 Performance review

**Feed in:** your notes and the person's numbers. **Good output:** a balanced one-page review with specific examples and two goals. First names only.

```
Help me write a performance review for a [ROLE] who has been with me [X] months. My notes and their numbers are below. Structure: what they do well with specific examples, one or two areas to improve with examples, numbers against expectations, two goals for the next quarter, and what I will do to support them. Fair and direct, and based only on what I have written. Tell me where my notes are too vague to be fair.

NOTES AND NUMBERS: [PASTE]
```

### HIR-14 Prepare a difficult conversation

For rough handling, take the person off dogs first, then have the talk. **Feed in:** the issue, facts and dates, what you want to change. **Good output:** an opening line, the facts, the ask, likely reactions and your responses.

```
I need to talk to an employee about [LATENESS / ROUGH HANDLING / PHONE USE / ATTITUDE WITH CLIENTS / SPEED]. Facts with dates: [LIST]. The change I need: [SPECIFIC]. What happens if it does not change: [CONSEQUENCE]. Write my opening sentence, a factual description of the issue, the question I ask to hear their side, the specific request, and how I close. Then list three ways they may react and what I say to each. Afterwards, draft a short written summary of the conversation for my records.
```

### HIR-15 Stay interview

**Feed in:** nothing. **Good output:** 7 questions and a note template; the point is to hear problems before a resignation.

```
Write seven questions for a 20-minute "stay interview" with a groomer I want to keep: what they like, what wears them down physically or mentally, what would make them consider leaving, what they want to learn, how they feel about pay and schedule, and one thing I could change this month. Add a short note template and advice on what not to promise on the spot.
```

## How a groomer makes money with this

- **Hire faster.** HIR-01 and HIR-02 take one hour and produce an ad that states pay and dog count up front, which is what groomers screen for. If that fills a chair three weeks sooner, the 3-groomer salon example takes in roughly $8,000 of sales it would otherwise have missed, about $3,400 of it kept (unsourced estimate).
- **Hire better.** A scored working test (HIR-04) makes two candidates comparable. A bad groomer hire costs redo grooms, lost clients and another search; avoiding one is worth several thousand dollars (unsourced estimate).
- **Ramp sooner.** HIR-08 and HIR-09 on top of your SOPs can get a bather useful in two weeks instead of four. Two weeks of a bather freeing one extra groom a day at $78 is about $780 in sales, of which a commission salon keeps about $335 before the bather's wages.
- **Lift per-ticket numbers.** HIR-10 and HIR-11 practised monthly move rebooking and add-on rates; the dollar value is worked through in [client-communication-prompts.md](client-communication-prompts.md).
- **Keep people.** HIR-15 costs 20 minutes per person per quarter. Replacing a groomer who carries a $10,000-a-month book costs far more than fixing the schedule complaint you would have heard about.
- Keep a human in every decision. AI drafts the questions and the paperwork; you choose the person.
