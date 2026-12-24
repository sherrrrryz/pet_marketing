---
title: 30-day playbook, set up photo intake, AI second-read and before / after capture
domain: ai
type: computer-vision-coat-breed-style
angle: playbook
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: pricing
related: [_overview.md, prompts-and-templates.md, coat-and-matting-assessment.md, before-after-automation.md, revenue-impact.md, ../../adoption-roadmap/_overview.md, ../../no-code-workflows/_overview.md, ../ai-dynamic-pricing-and-quoting/playbook.md, ../../../05-lead-conversion/pet-industry-specifics/photo-based-quoting/playbook.md, ../../../05-lead-conversion/pet-industry-specifics/grooming-intake-before-quoting/progressive-intake-playbook.md, ../../../02-pet-grooming/pricing/surcharges-and-fees.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# 30-day playbook: photo intake, AI second-read, before / after capture

This is the setup sequence for the parts of computer vision that pay off for a small groomer in 2026 (see [what-is-real-vs-hype.md](what-is-real-vs-hype.md) for why the list is short). Total cost: $0 to $20 a month. Total setup time: about 5 hours spread over four weeks. Steps and time figures are from shop practice and model knowledge, not from a published study.

The order matters. Each week works without the next one, and weeks 1 and 3 involve no AI at all.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## Before you start: one-hour decisions

| Decision | Recommended default |
|---|---|
| Who reads incoming photos? | The owner or lead groomer for anything curly, wavy, long or doubtful. Front desk for everything else |
| Size bands | 5 bands by weight (example in [breed-and-size-identification.md](breed-and-size-identification.md)) |
| Coat types | 8 or fewer labels your whole team uses the same way |
| Condition scale | 0-4 scale in [coat-and-matting-assessment.md](coat-and-matting-assessment.md) |
| Fee and time per score | Write the table; fee guidance in [surcharges-and-fees](../../../02-pet-grooming/pricing/surcharges-and-fees.md) |
| Where photos live | In the pet record of your grooming software. If none: one dated cloud folder per day |
| Consent wording | One line on the intake form for record use, a separate tick box for marketing use; see [photo-consent-and-usage](../../ai-x-pet-marketing/ai-pet-photo-and-video-content/photo-consent-and-usage.md) |
| Which assistant | The one you already use. One login, no client names uploaded |

## Week 1: require photos at booking (no AI)

Day 1-2:

- [ ] Add a required photo upload to the new-client online booking form. If your software has no upload field, make the booking confirmation text ask for photos by reply.
- [ ] Add fields: age, any bites or health problems, vaccines up to date, any sores or mats circling a leg, tail, ear or neck, weight, date of last professional groom, "does a comb reach the skin at home? yes / no / not sure".
- [ ] Add the line: "We quote a range from photos. Final price is confirmed at check-in."
- [ ] Save the photo-request text as a quick reply on the phone used for texts and DMs (script 1 in [prompts-and-templates.md](prompts-and-templates.md)).

Day 3-7:

- [ ] Hurt or ill pet: "call your vet now", no photo request. Every other new inquiry gets the photo request before a price. No photo, no firm time slot for coated breeds.
- [ ] Reader assigns size band, coat type and provisional score, and writes them in the pet record.
- [ ] Any score 2+: first ask about sores, swelling, bad smell, maggots, or a mat circling a leg, tail, ear or neck. If any, vet first, no slot. If none, send the matting pre-warning message and book the longer time block.
- [ ] Start the accuracy log (template 10): photo score, later table score, minutes booked, minutes actual.

Expected friction: 10-20% of owners do not send usable photos on the first ask (unsourced estimate). One polite retake request, then book them into a longer first-visit slot at your "unseen coat" rate rather than losing the lead. Conversion effects of asking for photos are covered in [photo-based-quoting](../../../05-lead-conversion/pet-industry-specifics/photo-based-quoting/benchmarks.md).

## Week 2: add the AI second reader (optional)

Only worth doing if you see roughly 15+ new-dog photo sets a week, or the person reading photos is not a groomer.

- [ ] Paste the setup block (prompt 2) into the assistant as custom instructions or a saved project.
- [ ] For each photo set, run the intake prompt (prompt 3). Time it: it should take under a minute including upload.
- [ ] Log the AI score next to the staff score.
- [ ] Rule for staff: the AI note is a draft. If the AI and the human differ by 2 points, a groomer looks.
- [ ] Use the breed-uncertain prompt only when the breed field is blank or implausible.

End-of-week check: on 20 dogs, how often did the AI's scheduling flag (standard / extra time) match what happened on the table? Under 16 of 20, drop the AI step and keep the human read; the photos are still doing the work. Re-test in three months.

If the same person will do this many times a day, a no-code automation can send form uploads to the assistant and write the note back to a spreadsheet; patterns are in [no-code-workflows](../../no-code-workflows/_overview.md). Do not automate anything that sends a message to the client without a person approving it.

## Week 3: before / after on every dog (no AI needed)

- [ ] Choose one photo spot per table or one shared spot: plain wall or backdrop, good light, phone mount at dog height. Cost: $15-$40 for a mount and a backdrop (unsourced estimate).
- [ ] Rule: "before" as soon as the dog is on the table, plus close-ups of anything unusual; "after" in the same spot before the dog goes to the kennel.
- [ ] Shoot from inside the appointment or report-card screen of your grooming software so photos attach automatically (platform notes in [tools-and-vendors.md](tools-and-vendors.md)).
- [ ] Turn on the report card with: both photos, two-line note, next recommended date, the same public review link for every client (rate yourself low to test it), and a rebook link only for clients who ticked the marketing-text box ([why](before-after-automation.md)). Hold the automatic report after any injury or complaint and call.
- [ ] Track capture rate daily for the first two weeks: dogs with both photos divided by dogs groomed. Post the number where staff can see it.

Target: 90% capture by day 10. The usual reason for missing it is the "after" being skipped at pickup rush. Fix: the dog does not leave the table until the after photo is taken.

## Week 4: consult briefs, previews and review

- [ ] Add the style brief template (template 7) to the pet record notes.
- [ ] For new long-coat clients and style changes, write the brief by body area and send the confirmation text.
- [ ] Try a style preview on three willing clients using the edit prompt (prompt 6), after the hands-on assessment, with the spoken disclaimer. Keep it if it shortens the conversation; drop it if it lengthens it.
- [ ] Run the monthly log review (review prompt in template 10) and adjust: time blocks per score, fee tiers, and which coat types need the parted-coat photo as a required upload.
- [ ] Pick the week's five best real before / after pairs with marketing consent, crop and post. Posting guidance: [before-after-content](../../../03-pet-marketing/social-media-content/before-after-content.md).

## Daily routine once it is running

| When | Who | Task | Minutes |
|---|---|---|---|
| As inquiries arrive | Front desk / owner | Send photo request; read photos; tag size, coat, score; quote range | 2 per new dog |
| Check-in | Groomer | Comb test with owner; before photo; confirm price; record table score | 2 per dog |
| End of groom | Groomer | After photo; two-line note; send report card | 1 per dog |
| Friday | Owner | Pick 5 pairs, check consent, post; glance at capture rate | 20 |
| Monthly | Owner | Review the log; adjust time blocks and fees | 30 |

## What to say to staff

- "Photos first, then a price range. No exceptions for doodles."
- "The AI note is a draft. You are the groomer."
- "Before photo before you touch the dog. After photo before the dog leaves the table."
- "We describe what we see. We never name a medical condition." (Scope: [pet-health-and-skin-detection](../pet-health-and-skin-detection/_overview.md).)
- "We never post an edited coat or an AI-made dog as our work."

## Go / no-go checks at day 30

| Measure | Keep going if | Otherwise |
|---|---|---|
| New clients with a usable photo before booking | 70%+ | Simplify the ask to one side photo plus one parted photo |
| Photo score within 1 point of table score | 80%+ | Add the parted-coat photo as required; retrain the reader |
| Matting fee collected when table score is 2+ | 80%+ | Check the pre-warning message is being sent |
| Before / after capture rate | 90%+ | Tie it to the checkout step |
| Overrun days per month | Down from baseline | Review the time table per score |
| AI second-read flag accuracy | 16 of 20 or better | Drop the AI step; keep the rest |

Full metric definitions and the dollar model are in [revenue-impact.md](revenue-impact.md).

## Variations by business type

- **Mobile:** photos matter more because an overrun breaks the route. Require the four-photo set before assigning any route slot. Take before / after at the van door in daylight. See [mobile-route-optimization](../mobile-route-optimization/_overview.md).
- **Home-based solo:** skip week 2. You are the groomer and the reader. Do weeks 1, 3 and 4.
- **Multi-location:** standardize the scale, the photo spot and the report-card template across sites first. Then add AI pre-labelling into a central review queue. See [ai-multi-location-and-franchise-ops](../ai-multi-location-and-franchise-ops/_overview.md).

## How a groomer makes money with this

- **Week 1 alone pays.** A required photo, a range quote and a pre-warned fee are where most of the matting-fee and scheduling money comes from.
- **Week 3 brings rebooking and reviews.** Every report card gives the owner a picture and a reason to reply; ask for the next date at pickup too.
- **Spend at most $20 a month.** If someone proposes more for "AI vision", run the 20-dog test first.
- **Keep the log.** In 30 days you will have your own numbers for how long each coat score takes and what it should cost, which is worth more than any tool.
- **Drop any step that does not pass its day-30 check.** The playbook is designed so that removing the AI layer leaves a working system.
