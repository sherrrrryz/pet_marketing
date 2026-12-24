---
title: AI-built training plans, quizzes and role-plays for bathers, groomers and front desk
domain: ai
type: ai-staff-training-and-sops
angle: training-plans-and-quizzes
applies_to: [salon, mobile, multi-location]
revenue_lever: capacity
related: [_overview.md, sop-generation.md, custom-gpt-or-project-as-salon-brain.md, breed-standard-coaching-limits.md, revenue-impact.md, ../../prompt-library/hiring-and-training-prompts.md, ../ai-hiring-and-staffing/_overview.md, ../../../02-pet-grooming/hiring-training-retention/onboarding-and-sops.md, ../../../02-pet-grooming/hiring-training-retention/bather-to-groomer-apprenticeship.md, ../../../05-lead-conversion/general/front-desk-training-and-accountability/training-program.md, ../../../05-lead-conversion/general/objection-handling/_overview.md, ../../../02-pet-grooming/breed-coat-knowledge/breed-specific-risks.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Training plans, quizzes and role-plays

Once the SOPs exist ([sop-generation.md](sop-generation.md)), AI turns them into a training program in an afternoon: a dated plan per role, a quiz per SOP, scenario questions for judgment, and role-play partners for front-desk conversations. This file gives the system and the prompts. Shorter versions of some prompts are catalogued as HIR-08 to HIR-12 in the [prompt library](../../prompt-library/hiring-and-training-prompts.md); the ones here are tied to the sign-off system.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## Why quizzes, not just reading

Being tested on material improves later recall more than re-reading it. In Roediger and Karpicke's 2006 experiments, students who re-studied did better on a test five minutes later, but students who had been tested did better two days and one week later ([paper](https://psychology.ecu.edu/wp-content/pv-uploads/sites/216/2019/03/Roediger-Karpicke-2006.pdf)). Effect sizes vary across later studies, and that research used students and prose passages, not bathers and dryer rules. The practical reading is modest: a new hire who has read the manual once on day one will not remember it in week three; short quizzes spaced over the first month help.

A quiz proves recall only. Sign-off has three gates:

| Gate | What it proves | Who |
|---|---|---|
| 1. Read | Has seen the SOP | Employee initials |
| 2. Quiz | Can recall the rules (100% on red-tier, 80% on others) | AI generates, employee takes, manager records score |
| 3. Observed | Does it correctly on a real dog or client, once with coaching and once without | Senior groomer or owner initials |

## Step 1: the 30-60-90 plan

The trade content of a grooming onboarding plan is in [onboarding and SOPs](../../../02-pet-grooming/hiring-training-retention/onboarding-and-sops.md). The prompt below personalizes it to the hire and your SOP list.

```
Build a 30-60-90 day training plan for a new [bather / groomer / front desk]
at my grooming business.

About the hire: [experience, e.g. "6 months at a corporate salon as a bather,
never used our software, nervous with large dogs"].
Schedule: [days and hours]. Trainer: [name, role], available [when].
Our SOP list with tiers: [paste the index].
Production targets at full load: [e.g. bather 10 baths/day; groomer 6 dogs/day].

Output a table by week for weeks 1-4, then by fortnight to day 90:
- SOPs to read and be quizzed on that week (red tier first)
- Tasks to shadow, tasks to do under observation, tasks to do alone
- Dog types allowed that week, copied from my list only: [e.g. week 1: calm
  small dogs, no seniors, no flat-faced breeds under the dryer without a
  senior groomer present]. Do not decide which dogs are safe for the hire
- Production target for the week as a % of full load
- Check-in meeting agenda (15 min) for the trainer
Rules: no solo work on any task before its SOP is signed off at all 3 gates.
Do not invent SOPs that are not in my list; if something is missing for this
role, list it under "SOPs we need to write".
```

The trainer reviews and changes the plan before the hire sees it, and decides each day which dogs the hire handles. Ask for a spreadsheet-ready table and paste it into the tracker (Step 5).

## Step 2: a quiz per SOP

```
Using ONLY the attached SOP, write a quiz for a new [role].
- 10 questions: 6 multiple choice (4 options, one correct), 2 true/false,
  2 short answer.
- At least 4 questions must test the "Never" and "Stop and get the owner
  when" sections.
- Wrong options must be plausible things a new person might actually do.
- No trick questions. Grade-6 reading level.
- Then give the answer key with the SOP line each answer comes from.
- Flag any question you could not ground in the SOP.
Also produce a second, different 10-question version for a retake.
```

**Sample output for a dryer safety SOP (the facts come from the shop's SOP, shown here with placeholders):**

> 4. A pug has finished its bath. According to our SOP, which dryer set-up is allowed?
> A. Cage dryer on low heat, checked every 15 minutes
> B. Hand or stand drying with a person present the whole time
> C. Cage dryer with no heat, door closed, while you start the next bath
> D. Whichever is free
> *Key: [per your SOP], line 3 of "Never".*

Read every key before using it. An assistant occasionally marks the wrong option as correct, most often when the SOP itself is ambiguous. That is useful information: fix the SOP.

**Delivery options, cheapest first:**

| Method | Cost | Good for |
|---|---|---|
| Paste the quiz in the salon brain project and have the employee take it in chat, one question at a time | $0 extra | 1-5 staff |
| Google Forms quiz with auto-grading (AI writes the questions, you paste them) | Free | Keeping scores in a sheet |
| NotebookLM quiz and flashcard generation from the uploaded SOPs | Free tier; one third-party guide lists daily caps on quizzes and flashcards ([Elephas](https://elephas.app/blog/notebooklm-free-vs-plus.md)), unverified | Self-study on a phone |
| ChatGPT study mode, which quizzes one question at a time and builds flashcards ([OpenAI](https://openai.com/index/chatgpt-study-mode/)) | Included in plans | Self-study; make sure the SOP is attached so it is not quizzing from general knowledge |
| Training platform with built-in tests (Trainual, Connecteam) | See [tools-and-vendors.md](tools-and-vendors.md) | 10+ staff, multi-location |

## Step 3: scenario questions for judgment

Rules are the easy half. Scenarios train the "what would you do" half and are where AI saves the most writing time.

```
Using our SOPs (attached) write 12 realistic scenarios for a [role] with
[N] months of experience. Mix: 4 safety, 3 client conversation, 3 "the SOP
does not quite cover this", 2 where the right answer is to stop and get
the owner. For each: the situation in 3-4 sentences with a named dog (breed,
age, temperament), then "What do you do, in order?", then a model answer
that cites the SOP, then the most common wrong answer and why it is wrong.
Do not include medical diagnoses or treatments in the model answers.
```

Example of what comes back:

> *Biscuit, a 12-year-old Shih Tzu, is halfway through a face trim when he starts panting hard and his tongue looks darker than usual. His owner mentioned a heart murmur at check-in. Your next dog is due in 20 minutes.* What do you do, in order?

The right answer starts: stop the groom, get the senior person, call the vet now. Reject any AI model answer that finishes the trim or waits to see.

Use two scenarios in each weekly 15-minute check-in. The trainer reads, the trainee answers out loud, and the trainer scores against the model answer. A senior groomer should review the model answers once before use; the AI's version of "correct" is your SOP restated, so a gap in the SOP shows up as a weak model answer.

## Step 4: role-play for front desk and difficult conversations

Voice mode in the major assistant apps makes this practical: the employee talks, the AI plays the client.

```
Role-play. You are a client phoning [Salon Name]. Persona: [pick one]
- price shopper comparing three salons for a goldendoodle
- owner of a matted dog who insists on "just a trim, don't shave him"
- upset client whose dog came home with clipper irritation
- no-show from last week who wants to rebook without a deposit
- owner whose dog has been limping since the groom
- regular cancelling because the dog is ill (vet first, no fee, no new date)
Stay in character. Be realistic, not cartoonish. Push back twice before
agreeing to anything. I am the staff member.

After I say "end scene", grade me against the attached phone script and
policy: (1) did I greet with the salon name and my name, (2) did I ask
breed, weight, coat condition and last groom date before quoting,
(3) did I give a range not a single price, (4) did I ask about bites, health,
age and vaccines before offering two specific slots, and send a hurt or ill pet
to a vet first, (5) did I state the deposit policy correctly.
Give me one thing I did well and the one thing to fix first. Quote my
exact words when you do.
```

Fifteen minutes of this before a new receptionist takes live calls is cheap. Scripts and benchmarks for what "good" looks like are in [front desk training program](../../../05-lead-conversion/general/front-desk-training-and-accountability/training-program.md) and [objection handling](../../../05-lead-conversion/general/objection-handling/_overview.md). The AI grader is a rough coach: it checks whether script elements were present, not whether the tone was warm. A manager should listen to a few real calls as well; recording them needs [the caller's consent in some states](../../risks-and-compliance/call-recording-consent.md).

## Step 5: the tracker

One spreadsheet, one row per employee per SOP.

| Employee | SOP | Tier | Read (date, initials) | Quiz score / date | Observed 1 (coached) | Observed 2 (solo) | Signed off by | Re-cert due |
|---|---|---|---|---|---|---|---|---|
| J.M. | 02 Dryer and heat safety v1.2 | Red | 3 Jan | 10/10, 4 Jan | 6 Jan | 9 Jan | Owner | July |

Prompt to keep it honest (initials only; a manager checks the answer against the sheet, and no one is disciplined on the AI's word):

```
Here is my training tracker [paste]. List (a) anyone doing solo work on a
task that is not signed off at all three gates, (b) red-tier re-certs due in
the next 30 days, (c) SOPs nobody has been quizzed on since they changed.
```

Keep the tracker after an employee leaves. If there is ever a claim, dated proof that the person was trained on the relevant procedure can help your defence; see [incident legal exposure](../../../02-pet-grooming/insurance-liability/incident-legal-exposure.md).

## Ongoing: five-minute huddles and refreshers

- **Weekly huddle question.** Ask the salon brain: "Give me one scenario question from the SOP that staff asked about most this week." Two minutes at the Tuesday open.
- **Six-month red-tier retake.** Use the second quiz version.
- **After any incident.** Generate a three-question debrief quiz on the SOP involved, once the SOP has been reviewed.
- **Bather-to-groomer path.** For the long skill ladder, the structure is in [bather-to-groomer apprenticeship](../../../02-pet-grooming/hiring-training-retention/bather-to-groomer-apprenticeship.md); AI's part is the theory checkpoints, and its limits on trim knowledge are in [breed-standard-coaching-limits.md](breed-standard-coaching-limits.md).

## What this does not replace

- A mentor at the next table. Skill transfer in grooming is still apprenticeship.
- External certification and safety courses. The AKC S.A.F.E. program, for example, is built around a Safety in the Salon course and test ([AKC](https://www.akc.org/products-services/akc-safe-grooming-program/)). An in-house AI quiz is not a credential.
- Pay. Under federal wage law, time employees are required to spend on training is generally paid time (model knowledge). State rules and commission pay add complications, so ask your payroll provider or an employment lawyer how to pay it. Do not ask staff to do quizzes at home unpaid.

A strong quiz topic with real safety value is [breed-specific risks](../../../02-pet-grooming/breed-coat-knowledge/breed-specific-risks.md).

## How a groomer makes money with this

- Shorten ramp-up. If a structured plan gets a new groomer from 60% to full load two weeks sooner, a shop with a $2,250-a-week column recovers about 2 x $2,250 x 40% = $1,800 of revenue per hire, about $740 kept (assumptions from [turnover cost math](../../../02-pet-grooming/hiring-training-retention/turnover-cost-math.md); the two-week gain is an unsourced estimate).
- Role-play the price-shopper call ten times before the first live one. At an $80 ticket and four visits in the first year, each extra new client is worth about $320 of revenue, about $135 kept in a commission salon.
- Use the three-gate tracker to decide who can work alone. That is what lets the owner leave the building.
- Reuse everything. For the second hire the plan, quizzes and scenarios only need a quick update.
