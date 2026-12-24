---
title: The puppy first-groom funnel — from "we're getting a puppy" to a standing appointment
domain: ai
type: ai-pet-lifecycle-marketing
angle: puppy-first-groom-funnel
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [_overview.md, fundamentals.md, prompts-and-templates.md, partner-referrals.md, ../ai-rebooking-and-winback/rebooking-cadence-by-coat-type.md, ../../no-code-workflows/new-client-welcome-sequence.md, ../../../05-lead-conversion/pet-industry-specifics/new-puppy-and-new-mover-triggers/new-puppy-leads.md, ../../../05-lead-conversion/pet-industry-specifics/first-groom-and-special-case-dogs/puppy-first-groom.md, ../../../02-pet-grooming/service-menu/puppy-intro-program.md, ../../../05-lead-conversion/pet-industry-specifics/first-visit-to-standing-appointment/_overview.md, ../../../03-pet-marketing/grooming-offers/puppy-packages.md, ../../../05-lead-conversion/pet-industry-specifics/meet-and-greets-and-salon-tours/puppy-intro-visits.md]
sourcing: mixed
last_updated: 2026-12-24
---

# The puppy first-groom funnel

A puppy lead is the most valuable lead a groomer gets and the easiest to lose, because the owner contacts you weeks before the dog can have a full groom. This file is the marketing funnel and the AI-timed messaging. Phone handling is in [new-puppy-leads.md](../../../05-lead-conversion/pet-industry-specifics/new-puppy-and-new-mover-triggers/new-puppy-leads.md); what happens on the table is in [puppy-intro-program.md](../../../02-pet-grooming/service-menu/puppy-intro-program.md).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## The timing facts that shape the funnel

- Common puppy vaccine schedules run at about 8, 12 and 16 weeks ([VCA](https://vcahospitals.com/know-your-pet/puppy---recommendations-for-new-owners-part-i---veterinary-care)).
- Sources disagree on when the first salon visit should happen. PetMD suggests a first professional visit by 12 to 14 weeks if boosters are current ([PetMD](https://www.petmd.com/dog/puppycenter/grooming/evr_dg_the_importance_of_grooming_your_puppy)); a groomer quoted by Adopt a Pet recommends it around 16 weeks ([Adopt a Pet](https://www.adoptapet.com/blog/health/puppy-grooming-tips)). Set your own rule with your vet partners and state it the same way every time.
- The behaviour window is earlier than the vaccine finish line. The American Veterinary Society of Animal Behavior says the first three months are the main socialization window and that puppies can start classes at 7-8 weeks, at least 7 days after a first set of vaccines ([AVSAB statement, Purdue copy](https://caninewelfare.centers.purdue.edu/resource/avsab-puppy-socialization-position-statement)). That is the argument for short, early, low-exposure intro visits rather than waiting for a full groom.
- The chains set the baseline. Petco requires at least two sets of puppy starter vaccines for dogs under 16 weeks ([Petco puppy grooming](https://www.petco.com/s/puppy-grooming)); PetSmart sells puppy-specific services for dogs up to five months ([PetSmart](https://services.petsmart.com/content/At-Your-Puppys-Service)).
- Coat change arrives at roughly 6-12 months and is when curly and drop coats mat fastest ([oodle coat-change guide](https://allgroom.co.nz/blogs/breed-guides/oodle-puppy-adult-coat-change)). A puppy that has not been to a groomer before then often ends up shaved.
- Rover's new-puppy guide estimates owners spend about $55-$170 on professional grooming in year one ([Rover](https://www.rover.com/blog/new-puppy-cost/); date of the figure unclear). That average is far below what a correctly scheduled curly-coat puppy needs, which is the education gap you are selling into.

## The funnel

| Step | Dog's age | Owner state | Your goal | Channel |
|---|---|---|---|---|
| 0. Awareness | Before pickup to 8 weeks | Researching | Be the groomer named in the breeder packet, shelter folder or vet handout | [partner-referrals.md](partner-referrals.md), Google Business Profile, puppy content |
| 1. Lead | 8-12 weeks | "When can she come in?" | Capture birth date, vaccine dates, bites and health; book intro visit 1 on this contact, for a date the puppy's vet agrees to | Phone, text, DM, web form |
| 2. Wait period | Lead date to intro 1 | Eager, busy, forgetful | Keep the booking; teach at-home handling | Automated sequence (below) |
| 3. Intro visits | 10-16 weeks, per your rule | Nervous | Two or three short positive visits; rebook at checkout | In person plus follow-up text |
| 4. First full groom | 4-6 months | Wants the "puppy cut" | Set expectations; photo; cadence agreed | In person |
| 5. Coat change | 6-12 months | Surprised by mats | Shorter interval; brushing lesson; no shave-down surprise | Automated sequence |
| 6. Graduation | 12-14 months | Settled | Standing appointment or membership; referral ask | In person plus message |

## The series offer

Sell a series, not a single visit. A typical structure (prices are unsourced estimates for a mid-cost US market; benchmarks are in [puppy-intro-program.md](../../../02-pet-grooming/service-menu/puppy-intro-program.md)):

| Visit | Age | Length | What happens | Price |
|---|---|---|---|---|
| Intro 1 "Meet the salon" | About 10-12 weeks, once your vaccine rule is met | 20-30 min | Table, dryer sound from a distance, nail tips, treats | $30 |
| Intro 2 "Bath and tidy" | 2-3 weeks later | 45 min | Bath, low dryer, face/feet/sanitary tidy | $45 |
| Intro 3 "Mini groom" | 3-4 weeks later | 60-75 min | Bath, dry, light body trim | $60 |
| Bundle price paid at visit 1 | | | | $128 (save $7, about 5%). An owner who grooms and has empty slots can go to $122 (just under 10%) |

Prepaying at visit 1 matters more than the discount: an owner who has paid is more likely to show up.

## The AI-timed message sequence

All dates key off two fields: `birth_date` and `intro1_date`. Email for the longer pieces; SMS only with written marketing consent, except plain reminders of a booked visit (P3). Every marketing text (P7, and P4 if it asks for a booking) carries your business name and "Reply STOP to opt out"; every marketing email carries your postal address and an unsubscribe link. Prompts that generate these are in [prompts-and-templates.md](prompts-and-templates.md).

| # | Trigger | Channel | Content |
|---|---|---|---|
| P1 | Lead created | SMS or email, within 5 minutes | Ask about age, health, bites and vaccines; "if {pet} is hurt or unwell, please call your vet now, don't wait for us"; confirm the intro 1 date only once a person has read the answers; photo request ("send us a picture of {pet}") |
| P2 | Lead + 2 days | Email | "Five 2-minute handling games before the first visit": paws, ears, brush on the body, hair dryer on low across the room, electric toothbrush near the feet |
| P3 | Intro 1 minus 2 days | SMS | Reminder; "Any change in health, or any bite? If {pet} is unwell, please call your vet and let us know"; bring vaccine record; do not feed a big meal just before |
| P4 | Intro 1 + 2 hours | SMS with photo | "{pet} did great. Next step is the bath visit on {date}. Any health change or bite before then, please tell us first." Only if true; never after an injury or complaint |
| P5 | Birth date + 16 weeks | Email | Brush-and-comb how-to for this coat group; link to book intro 3 or the first full groom, with "Any change in health, or any bite, since last time? We'll confirm once you reply" |
| P6 | Birth date + 5 months | Email | "Coat change is coming": what it is, why mats appear overnight, move to a 4-week interval until 12 months |
| P7 | Birth date + 7 months, no visit in 6 weeks | SMS | Short nudge with two open times; "Any change in health, or any bite, since last time? We'll confirm once you reply" |
| P8 | Birth date + 12 months | Email + card at visit | "Happy first birthday" plus standing-appointment or membership offer (a fixed slot and perks, not a discount), "Any change in health, or any bite, since last time?", and a referral ask |

Branch by coat group, not breed: a short-coat puppy skips P6 and gets a nails-and-bath cadence instead. Stop the sequence at once if the owner opts out or the dog dies or is rehomed. Also stop it the moment a standing appointment exists; the rebooking engine in [ai-rebooking-and-winback](../ai-rebooking-and-winback/_overview.md) takes over.

**Sample P6 (email; add your postal address and unsubscribe link in the footer):**

> Subject: Luna's puppy coat is about to change
>
> Hi Dana, it's Jess at Fetch & Fluff. Luna is 5 months old, which means her soft puppy coat will start giving way to her adult coat over the next few months. The loose puppy hair gets caught in the new coat and mats close to the skin, often behind the ears, under the collar and in the armpits. Two things make a shave-down much less likely: a comb to the skin three times a week (we'll show you at her next visit), and coming in every 4 weeks until her first birthday. Her next visit is May 14. Want us to hold June 11 as well? Reply YES, and any change in her health or any bite since last time, and we'll confirm.

## Where AI helps and where it does not

| Task | Use AI? |
|---|---|
| Drafting the eight messages in your voice, per coat group | Yes. One hour, once |
| Replying to "is 9 weeks too young?" in chat or DM | Yes, from a fixed approved answer; never let it improvise vaccine advice. See [ai-lead-capture-chat-and-dm](../../ai-x-marketing/ai-lead-capture-chat-and-dm/_overview.md) |
| Deciding whether a specific puppy is ready | No. Groomer judgement at the visit |
| Writing the "report card" after each intro visit | Yes, from three groomer bullet points plus a real photo |
| Generating a cute AI image of the puppy | Skip. Owners want the real photo |

## Worked dollar math

**3-groomer salon, about $35,000 a month.** Assume 6 puppy leads a month (unsourced estimate).

| | Before | After |
|---|---|---|
| Leads that attend a first visit | 50% = 3.0 | 75% = 4.5 |
| Of those, still a client at 12 months | 55% = 1.65 | 75% = 3.4 |
| Year-one revenue per retained puppy | $128 series + 5 full grooms x $85 = $553 | Same |
| Kept per retained puppy after commission, supplies and card fee (43%) | about $238 | Same |
| Year-one contribution from one month of leads | about $393 | about $803 |

Difference: roughly $410 per month of leads, or about $4,900 of first-year contribution from a year of leads (about $11,400 in revenue), if you have the table time. Each additional retained puppy then brings roughly $740 a year, about $320 of it kept. The conversion lifts are assumptions, not benchmarks; measure yours. Cost: a general AI assistant subscription (about $20 a month, as of Dec 2026, unverified — check vendor site) and two hours of setup.

**Solo mobile van, $110 per groom, 6 dogs a day.** A van does not need volume; it needs the right puppies on the right streets. Two puppies a month added inside existing route clusters, on a 5-week cadence, is 2 x 10.4 visits x $110 = about $2,290 a year per month of intake, about $1,960 after fuel, supplies and card fee, if those stops were open. Intro visits are hard to run profitably from a van at $30; use a 30-minute "driveway intro" at $55 scheduled next to an existing stop.

**Home-based solo, 5 dogs a day.** Capacity is the limit. Take one or two puppies a month and choose curly and drop coats on 4-6 week cadences over short coats that visit four times a year.

Offer design is in [puppy packages](../../../03-pet-marketing/grooming-offers/puppy-packages.md); the no-groom first visit is in [puppy intro visits](../../../05-lead-conversion/pet-industry-specifics/meet-and-greets-and-salon-tours/puppy-intro-visits.md).

## How a groomer makes money with this

1. Write your puppy rule in one sentence (minimum age, vaccines required) and use it on the phone, the website and in every message.
2. Create the three-visit series in your booking software with a prepaid bundle price. Prepaid visits do not expire; keep the money aside until each one is done.
3. Add `birth_date` and `coat_group` to the lead form, required.
4. Generate messages P1-P8 with the prompts in [prompts-and-templates.md](prompts-and-templates.md). Marketing texts go only to clients who opted in. Load them as date-triggered automations or, if your software cannot do date offsets, as a weekly task list an assistant builds from the export.
5. Never end a puppy contact without a date on the calendar. Ask about bites and health first, and pick a date that fits your vaccine rule and the vet's advice.
6. At 12 months, convert to a standing appointment and ask for one referral: puppy owners know other puppy owners from class and the vet waiting room.
7. Track puppy leads, intro 1 attended, visit 3 completed and "client at 12 months" in a simple sheet. See [metrics-and-revenue-impact.md](metrics-and-revenue-impact.md).
