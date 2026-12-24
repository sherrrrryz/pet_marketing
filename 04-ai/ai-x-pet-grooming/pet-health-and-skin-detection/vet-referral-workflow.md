---
title: Vet referral workflow — from a finding on the table to a vet visit, a partner clinic and a returning client
domain: ai
type: pet-health-and-skin-detection
angle: vet-referral-workflow
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: referral
related: [_overview.md, groomer-scope-of-practice.md, prompts-and-templates.md, liability.md, ../ai-client-communication-and-records/difficult-conversation-scripts.md, ../../no-code-workflows/_overview.md, ../../../03-pet-marketing/local-partnerships/vets.md, ../../../02-pet-grooming/safety-animal-handling/incident-response-protocol.md, ../../../02-pet-grooming/safety-animal-handling/first-aid-and-cpr.md, ../../../01-marketing/partnerships-community-marketing/_overview.md, ../../../02-pet-grooming/health-findings-vet-referral/vet-partnerships.md, ../../../02-pet-grooming/health-findings-vet-referral/report-cards-and-referral-scripts.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Vet referral workflow

The referral is the part of health observation that actually helps the dog and actually earns money. A finding that ends at "you might want to get that looked at" is forgotten by the time the owner reaches the car. A finding that ends with a dated photo, a written note the vet can read in 20 seconds, and a follow-up text two weeks later turns into a vet visit, a grateful client and, over time, a clinic that sends you business.

The urgency tiers below are operational guidance from model knowledge, not veterinary triage. When unsure, move up a tier. Ask a partner vet to review the table for your shop. Your first-aid and incident procedures are in [incident-response-protocol.md](../../../02-pet-grooming/safety-animal-handling/incident-response-protocol.md).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## Step 1: sort the finding into a tier

| Tier | Examples of what you observe | What you do | Time frame you tell the owner |
|---|---|---|---|
| **Red: stop the groom** | Collapse, laboured or noisy breathing, pale or blue gums, seizure, heat distress, swollen hard belly with retching, uncontrolled bleeding, eye injury or a suddenly squinting or closed eye, sudden inability to stand, maggots, an open wound, swelling or a bad smell under matting, a mat circling a leg, tail, ear or neck (leave it unclipped) | Stop. Care first: press on bleeding; move an overheated dog somewhere cool and cool it with running water. If life is at risk (collapse, breathing, gums, seizure, heat, belly, bleeding), phone the nearest vet or emergency clinic first and start the trip, while someone else calls the owner; alone, call the owner next. For the other signs call the owner now, and the clinic if they do not answer. Act on the signed [emergency vet authorization](../../../02-pet-grooming/client-policies-forms/emergency-vet-authorization.md). Do not wait for a callback. Stay with the dog. Write the time of every step | "Now" |
| **Orange: finish only if the dog is comfortable; call before continuing near the area** | Painful red ear with discharge, moist raw skin patch, swelling beside the anus, a lump that is hot, ulcerated or bleeding, heavy flea or tick load, sudden strong pain reaction, a wobbly gait that is new | Phone or text the owner with a photo before pickup. Do not clean, express, shave close or apply product on the area; leave it as it is for the vet | "Today or tomorrow" |
| **Yellow: report at pickup** | Any lump a vet has not seen, weight change over about 10% since last visit, heavy tartar with red gum margin, recurring eye discharge, thinning coat, new reluctance to have legs handled, scooting reported | Photo, body-map mark, pickup conversation, written report | "Within the next week or two" |
| **Green: log only** | Mild wax in a normal-looking ear, a little dandruff, a lump the vet has already seen that measures the same as in your last record | Note in the record; mention briefly | "Same size as last time. I'll measure it again next visit; call your vet if anything changes" |

A dated record is what makes "unchanged" a legitimate statement. Without last visit's measurement you cannot say a lump is the same, and you should not.

## Step 2: write the referral note

One page or one text. Observation only. This is the note the vet reads; a trade guide on groomer-vet partnerships warns that a spoken casual diagnosis gets distorted when the client retells it at the clinic ([Groomer to Groomer, May 2026](https://digital.groomertogroomer.com/issue/may-2026/building-strong-partnerships-between-groomers-and-veterinarians/)).

```
GROOMER OBSERVATION NOTE (not a diagnosis)
From: [Salon], [groomer name], [phone]
Pet: Bella, 6-yr spayed F Cavalier, owner Dana Ruiz
Date/time observed: 2026-12-18, 10:40 am
Observed: Firm lump under the skin, right shoulder, about 1 cm
  (pea-sized). Skin over it looks normal. Moves slightly under
  the fingers. No reaction when touched.
Change: Not present in our record of 2026-11-06.
Also noted: Weight 23.4 lb (23.5 on 11-06). Nails long.
What we did: Groomed as normal; avoided clipper pressure on the area.
What we did not do: No products applied to the area.
Photos: 2 attached, coin for scale.
Owner told at pickup: yes, 12:15 pm, advised to show vet.
```

AI does the formatting. Dictate the findings; the prompt in [prompts-and-templates.md](prompts-and-templates.md) produces this layout and a second prompt checks it for disease names, causes and treatment advice. You read it before it goes out. Do not let the model add "possible" conditions; that word does not make a diagnosis legal.

**Who gets it.** The owner, always. The vet only when the owner says yes (a tick-box in your client agreement: "You may share grooming observations and photos with my veterinarian: [clinic]"). Privacy handling for client data is covered in [privacy-and-client-data.md](../../risks-and-compliance/privacy-and-client-data.md).

## Step 3: follow up

| When | Message | Purpose |
|---|---|---|
| Same day | Text the report and photos | Record that the owner was told |
| Day 3 (orange) / day 14 (yellow) | "Hi Dana, it's Sam at Tidy Paws. Has a vet been able to look at Bella's shoulder yet? If not, please do book it. Happy to resend the photo." | Care, and a second dated record |
| Next booking | Note on the appointment: "Ask about shoulder lump; re-measure" | Continuity |
| If the vet prescribes baths or a clip | "Bring the vet's instructions and we'll follow them" | Converts the finding into vet-directed work you can bill |

Scheduling the follow-up text can be a simple delayed send in your grooming software or an automation; recipes are in [no-code-workflows](../../no-code-workflows/_overview.md). Set it to stop if the pet has died, a complaint is open or the client has said stop. Appointment-related and care follow-up texts to an existing client are informational, but keep them free of offers; consent rules are in [tcpa-and-ai-calls-texts.md](../../risks-and-compliance/tcpa-and-ai-calls-texts.md).

Never chase more than twice. Whether to see the vet is the owner's decision; your job is to make sure they were clearly told and that you can show it.

## Step 4: build one vet partner

The same trade guide gives the opening move: call the practice, ask for the practice manager, and agree protocols such as whether you phone ahead or send the pet straight in, and what happens when no vet is on site ([Groomer to Groomer, May 2026](https://digital.groomertogroomer.com/issue/may-2026/building-strong-partnerships-between-groomers-and-veterinarians/)). The veterinary side has long seen grooming as a source of new clinic clients ([dvm360](https://dvm360.com/view/create-new-clients-while-their-pets-get-groomed)), so you are bringing something they want.

**What to bring to the first meeting (15 minutes, not at lunch rush):**

1. Two sample observation notes with photos (client details removed).
2. Your one-page "we do not diagnose" policy from [groomer-scope-of-practice.md](groomer-scope-of-practice.md).
3. Your vaccination policy and what you do in an emergency.
4. Three questions: How do you want to receive notes (email, client brings a printout)? Is there anything you would rather we never do before the dog is seen (clean ears, express glands, shave over skin lesions)? When a dog needs a medicated bath or a sanitary clip after treatment, may we be on your list?

**What you can say you already do (never as a trade for referrals):** clients without a vet are told about local clinics, theirs included; new puppy owners get told to book the first vet visit; you follow the vet's written instructions for prescribed baths without substituting products.

**Opening script for the practice manager:**
"Hi, I'm Sam from Tidy Paws Grooming on Elm. We see about 400 dogs a month and we regularly find things owners should show a vet. I'd like to make sure what we send you is useful and never steps on your toes. Could I have ten minutes with you or one of the doctors to show you the note we use?"

Do not pay or accept per-referral fees with a clinic, and give nothing of value to it or its staff: no gifts, lunches or free grooms. Veterinary ethics rules and some state rules restrict fee-splitting for referrals (model knowledge; check locally). Useful notes are the whole offer. The marketing side of vet partnerships, including co-promotion ideas, is in [vets.md](../../../03-pet-marketing/local-partnerships/vets.md).

## Worked example: what one partner clinic is worth

Assumptions (state them, change them): 3-groomer salon, 440 grooms a month, average ticket $80, an average client visits 8 times a year, so about $640 a year per client (unsourced estimate).

| Flow | Monthly volume | Value |
|---|---|---|
| Findings reported (orange + yellow) | About 10% of grooms = 44 (unsourced estimate) | Retention effect, counted in [revenue-impact-and-metrics.md](revenue-impact-and-metrics.md) |
| Notes shared with the partner clinic | 10-15 | Builds the relationship |
| New grooming clients the clinic sends back | 2 a month once trust exists (unsourced estimate) | 2 x $640 = $1,280 of first-year revenue added each month |
| Vet-directed baths and clips | 3 a month at $65 | $195 |

Two referred clients a month is 24 a year, or about $15,000 of first-year revenue at these assumptions (about $6,600 kept in a commission salon, if every one stays all year and you have the slots), for a cost of one meeting and a habit of writing clean notes. If the clinic sends none, you have lost fifteen minutes.

## Where AI is and is not used in this workflow

| Step | AI role | Human role |
|---|---|---|
| Observing | None | Hands and eyes |
| Tiering | None. Do not ask a chatbot whether something is urgent | Groomer judgment; when in doubt, move up |
| Writing the note | Formats dictated findings; checks wording | Reads and approves every note |
| Comparing with last visit | Summarizes the last three records and flags changes in size or weight | Confirms against the photos |
| Follow-up texts | Drafts and schedules | Approves the template once |
| Talking to the owner | None | Always a person for orange and red |

Build the relationship first with [vet partnerships](../../../02-pet-grooming/health-findings-vet-referral/vet-partnerships.md), then use the [referral scripts](../../../02-pet-grooming/health-findings-vet-referral/report-cards-and-referral-scripts.md).

## How a groomer makes money with this

- Use the tier table so staff act the same way every time; the red and orange calls are what clients remember and tell friends about.
- Send the written observation note with photos the same day; it is your proof, the owner's reminder and the vet's intake summary in one.
- Automate the day-14 check-in text, with the stops in step 3 (pet has died, complaint open, client said stop); it is the cheapest retention touch you have.
- Book one practice-manager meeting this month and ask the three questions; aim for two referred clients a month within a quarter.
- Add "vet-directed bath" to the menu at its own price, agreed with the owner before the bath, so prescribed-shampoo work is billed properly instead of squeezed into a standard bath.
