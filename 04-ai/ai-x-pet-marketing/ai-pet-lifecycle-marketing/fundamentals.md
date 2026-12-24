---
title: Pet lifecycle marketing fundamentals — stages, data and what AI does
domain: ai
type: ai-pet-lifecycle-marketing
angle: fundamentals
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [_overview.md, puppy-first-groom-funnel.md, senior-pet-care.md, prompts-and-templates.md, ../personalized-pet-owner-messaging/pet-profile-data-model.md, ../../ai-x-marketing/ai-crm-and-marketing-automation/lifecycle-flows.md, ../../../02-pet-grooming/customer-types-expectations/client-lifetime-value.md, ../../../05-lead-conversion/pet-industry-specifics/new-puppy-and-new-mover-triggers/lifetime-value-math.md, ../../../01-marketing/customer-lifetime-value-unit-economics/clv-calculation.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Pet lifecycle marketing fundamentals

Generic customer lifecycle marketing tracks the customer: lead, first purchase, repeat, lapsed. Pet lifecycle marketing adds a second subject, the dog, whose needs change on a known schedule. You can predict in January what a puppy born in November will need in March, June and next November. That predictability is what makes the work automatable.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## The six pet stages

Ages are for planning. Size and breed shift them; the AVMA notes that small dogs are generally considered senior at about seven and larger breeds at five to six ([AVMA senior pets brochure](https://ebusiness.avma.org/files/productdownloads/SeniorPets_En.pdf)).

| Stage | Age (typical) | What the owner worries about | What you sell | Main message job |
|---|---|---|---|---|
| 0. Pre-arrival | Before pickup or adoption | "What do I need?" | A booked first visit | Get on the calendar before a competitor |
| 1. Puppy | 8-16 weeks | Vaccines, biting, "is it too early?" | Intro visits (short, cheap, positive), once your vaccine rule is met | Build the habit and the dog's tolerance |
| 2. Adolescent | 5-14 months | Matting, behaviour regression, first haircut | First full groom, brushing lesson, cadence | Survive coat change without a shave-down |
| 3. Adult | 1-7 years | Convenience, price, consistency | Standing appointment, add-ons, membership | Protect cadence; raise ticket |
| 4. Senior | 7+ (5-6 for large breeds) | Stress, pain, lumps, "is this safe?" | Comfort groom, shorter visits, more often | Keep the dog coming; show extra care |
| 5. End of life and after | Final months; after loss | Grief | Nothing | Sympathy; stop all marketing; re-entry later |

Coat-change timing in stage 2 comes from groomer and breeder guidance, which generally puts it between 6 and 12 months ([AKC on puppy coat shedding](https://www.akc.org/expert-advice/health/what-does-it-mean-when-your-puppy-sheds-his-coat/); [a groomer supplier's oodle guide](https://allgroom.co.nz/blogs/breed-guides/oodle-puppy-adult-coat-change)).

## The four household events

| Event | How you find out | Window | First action |
|---|---|---|---|
| New dog (adoption or purchase) | Lead says so; shelter or breeder partner; a second pet added to a client record | First 2-8 weeks | Intro offer; puppy or adopter sequence |
| Move in (new to your area) | Lead says so; mover list; ad platform life event | About 2 months either side of the move ([Nextdoor mover research](https://blog.nextdoor.com/new-nextdoor-research-movers-stay-in-purchase-mode-for-months.-heres-how-they-decide-what-to-buy)) | Welcome offer with a clear next opening |
| Move out (client leaving) | Address change; client tells you | Before the last visit | Ask for a review and a referral; hand over groom notes |
| Loss of a pet | Client tells you; a vet partner; cancelled standing slot | Immediately | Suppress marketing; send a card |

## Fields you need

The full pet profile model lives in [pet-profile-data-model.md](../personalized-pet-owner-messaging/pet-profile-data-model.md). Lifecycle marketing needs only nine fields.

| Field | Why | Where it comes from |
|---|---|---|
| Pet birth date (or estimated birth month) | Drives every stage | Intake form; ask "birthday or best guess" |
| Breed or mix, and weight | Sets senior threshold and coat-change risk | Intake |
| Coat group (drop, curly, double, short, wire) | Sets cadence and adolescent messaging | Groomer assigns at first visit |
| First visit date | Tenure; "first year with us" | Software |
| Last visit date and next booking | Cadence health | Software |
| Acquisition source | Shelter, breeder, vet, mover mail, etc. | Intake dropdown, required |
| Gotcha date for adopted dogs | Birth date often unknown | Intake |
| Deceased or inactive flag | Suppression | Staff sets it the day they hear |
| Marketing consent (email, SMS) with date | Legal basis for anything promotional | Intake, with consent wording |

**Check your completeness first.** Export pets to a CSV and count blanks. If birth date is under 50% filled, add it to the intake form and have the front desk ask at each checkout for one full cycle (six to eight weeks) before building automations. An AI model can estimate a missing age band from a groom note ("senior, cloudy eyes, stiff back legs") but it cannot invent a birth date.

## What AI actually does

| Job | How | Good enough today? |
|---|---|---|
| Tag stage from a client export | Paste or upload the CSV to a general assistant (ChatGPT, Claude, Gemini) with the stage rules; it returns a stage column | Yes. Spot-check 20 rows. A spreadsheet formula also works once dates are clean |
| Infer missing data from free-text notes | The model reads groomer notes and flags "likely senior", "puppy", "deceased?" for staff to confirm | Yes as a flag, never as an automatic change |
| Draft stage-specific sequences | Prompts in [prompts-and-templates.md](prompts-and-templates.md) | Yes, with an owner edit for voice |
| Time the sends | Date-based triggers in the grooming software or CRM (birth date + N weeks) | This is automation, not AI. Whether your software supports date-offset triggers varies (unverified — check vendor site); see [grooming-software-ai-features](../../ai-x-pet-grooming/grooming-software-ai-features/_overview.md) |
| Build partner lists and outreach | A research-capable assistant lists local vets, trainers, rescues; drafts a first letter | List quality is uneven; verify every name and address |
| Draft mover and adopter creative | Postcard copy, ad variants, shelter inserts | Yes |
| Predict which adult clients will lapse | See [predictive-analytics-and-churn](../../ai-x-marketing/predictive-analytics-and-churn/_overview.md) | Only with a few hundred clients and clean history |

Rule of thumb: AI writes and classifies; your booking software or CRM schedules; a person approves anything about health, death or price.

## What each stage is worth

Assumptions (state yours and redo the math): a 3-groomer salon doing about $35,000 a month at a $75 average ticket, so roughly 465 grooms a month and about 700 active dogs at a 6.5-week average cadence (unsourced estimate).

| Stage | Share of active dogs (unsourced estimate) | Dogs | Typical annual revenue per dog | Where the money leaks |
|---|---|---|---|---|
| Puppy and adolescent (under 14 months) | 8% | 56 | $400-$650 in year one (3 intro visits plus 4-5 full grooms) | Lead never books; owner waits until matted; one bad first groom |
| Adult (1-7) | 47% | 329 | $600-$650 at 8 visits x $75-$80 | Cadence drift from 6 to 9 weeks; no add-ons |
| Senior (7+) | 45% | 315 | $450-$700 depending on whether cadence holds | Owner stops grooming "because it stresses him"; long grooms priced as normal |

The senior share is set near the household figures cited in [_overview.md](_overview.md); your own count from the export replaces it.

Two numbers frame every decision in this folder:

- **A puppy won and kept is worth thousands.** At $85 per groom every 6 weeks (8.7 visits a year), a curly-coat dog brings about $740 a year. Kept for 8 of its 12.5 years, that is about $5,900 before price increases and add-ons. Detailed LTV math is in [lifetime-value-math.md](../../../05-lead-conversion/pet-industry-specifics/new-puppy-and-new-mover-triggers/lifetime-value-math.md).
- **A senior kept two more years is worth $1,000-$1,400.** Seniors churn quietly: the owner decides grooming is too hard on the dog and switches to baths at home. A comfort-groom offer is retention, not upsell.

## Stage rules for tagging (copy into your prompt or spreadsheet)

```
age_months = months between birth_date and today
stage =
  "pre-arrival"  if lead has no first visit and expected pickup date is in the future
  "puppy"        if age_months < 5
  "adolescent"   if age_months >= 5 and < 14
  "adult"        if age_months >= 14 and below senior threshold
  "senior"       if age_years >= 7 (weight < 50 lb) or >= 6 (50-90 lb) or >= 5 (over 90 lb)
  "inactive"     if deceased flag or no visit in 18 months
  "unknown"      if birth_date is blank
```

The weight cut-offs are a working simplification of the AVMA guidance above (unsourced estimate for the exact pound thresholds). Re-run the tagging monthly; dogs change stage without telling you.

## Limits and compliance in two lines

Promotional texts need prior express written consent, and stage-based offers are promotional; see [tcpa-and-ai-calls-texts.md](../../risks-and-compliance/tcpa-and-ai-calls-texts.md). Uploading a client export to an AI assistant is a data-sharing decision; strip surnames, phone numbers and addresses before upload and read [privacy-and-client-data.md](../../risks-and-compliance/privacy-and-client-data.md).

## How a groomer makes money with this

1. Export pets, add an `age_months` column, tag stages with the rules above (prompt in [prompts-and-templates.md](prompts-and-templates.md)). Thirty minutes.
2. Count each stage. If "unknown" is over 40%, your first project is intake, not automation.
3. Make acquisition source and birth date required fields on the new-client form today.
4. Pick the leakiest stage using the table above. For most shops it is puppy leads that never book, then seniors who fade out.
5. Build one sequence for that stage, run it for 60 days, and compare the stage's rebook rate against the previous 60 days before building the next.
