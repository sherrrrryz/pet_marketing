---
title: Selling add-ons in online booking and pre-visit messages
domain: pet-marketing
type: add-ons-and-upsells
angle: online-booking-upsells
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: upsell
related: [add-on-menu-design.md, check-in-scripts.md, benchmarks.md, ../website-and-online-booking-conversion/_overview.md, ../grooming-marketing-software-stack/_overview.md, ../reminders-email-sms-winback/_overview.md, ../marketing-compliance-and-legal/_overview.md, ../../02-pet-grooming/_taxonomy.md, ../../04-ai/_taxonomy.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Online booking upsells

An online booking page asks every client, every time, without awkwardness, and it never forgets. For a shop where staff are shy about selling, switching add-ons on in the booking flow is the lowest-effort gain in this whole type.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## Evidence that it works (and its limits)

No grooming platform has published a clean, add-on-specific lift figure that we could find. The best available evidence is from human salons and spas, which share the appointment-plus-add-on structure:

- Edgeless Beauty Group told Zenoti in 2025 that [about three in ten guests who book services add an add-on, with 60% of guests at one of its salons booking online or in the app](https://www.zenoti.com/blog/edgeless-beauty-group-drives-add-ons-with-zenoti). The executive quoted called in-app add-ons the brand's top growth strategy over the prior six months.
- Boulevard reports that its highest-profiting businesses [include an add-on in 34% of appointments, against 5% for everyone else](https://www.joinblvd.com/blog/boosting-revenue-with-add-ons).
- Third-party listings repeat MoeGo marketing claims of about 10% more revenue per ticket; we found no method or sample behind that number and do not rely on it.

All of these are vendor-sourced. Use them as a plausible ceiling (around 30%), not a promise.

## Platform setup

| Platform | How add-ons reach the client | Notes |
|---|---|---|
| MoeGo | [Online Booking > Settings > Services > Add-Ons tab; toggle each add-on on and choose a price display](https://help.moego.pet/en/articles/13704211-online-booking-grooming-service-setting) | Price can be hidden, fixed, "Starting at" or "Varies". Filtering add-ons by pet type, breed, weight and coat requires the Growth plan or above. Add-ons follow the parent service's staff availability. Settings are desktop only. |
| MoeGo (limiting) | [Each add-on can be restricted to chosen services so clients only see relevant ones](https://www.moego.pet/blog/upsell-with-add-ons) | Use this to keep de-shed off poodle grooms. |
| Square Appointments | [Create a modifier set with name, price and duration; enable the Online Booking channel; attach it to a service as Optional or Required](https://squareup.com/help/us/en/article/8677-set-up-booking-add-ons-for-square-appointments) | Total price and appointment length update as the client selects. Multiple sets per service show as separate groups. Older community posts say this did not work in online booking; Square's help article now documents it. Confirm in your own dashboard. |
| Gingr | [PreCheck form lets clients buy add-ons before drop-off](https://www.gingrapp.com/precheck); a la carte services published for booking; [Booking Performance Report shows how often each add-on is applied](https://www.gingrapp.com/blog/a-guide-to-managing-add-ons-at-your-dog-grooming-business) | Gingr's own example is a grooming client adding a nail grind and teeth brushing. The setup screen was not seen. |
| PocketSuite | [Preset add-on menu; staff with booking access can add to the invoice; add-on income reported separately](https://pocketsuite.io/post/letting-staff-apply-add-on-upsells-at-check-in/) | Role permissions control who can apply add-ons. |

Other grooming systems (DaySmart Pet, Pawfinity, PetLinx and others) were not checked for this file; see [`../grooming-marketing-software-stack/_overview.md`](../grooming-marketing-software-stack/_overview.md). If your system has no add-on step, add a question to the booking form: "Would you like to add any of these today?" with checkboxes, prices and a "No thanks" choice.

## Ten setup rules

1. **Show three or four add-ons per service, not the full list.** Same rule as the printed menu ([add-on-menu-design.md](add-on-menu-design.md)).
2. **Limit by service and by pet.** De-shed on double coats, detangle mask on long coats. Irrelevant options teach clients to skip the step.
3. **Show the price.** Use a fixed price for quick add-ons and "Starting at" for size-scaled ones. Hidden prices lower trust and create pickup disputes.
4. **Write the one-line result** in the description field. The booking page has no groomer to explain.
5. **Add duration to each add-on** so the calendar stays honest. Five minutes for teeth or nail filing, 15 to 20 for de-shed (unsourced estimates; time your own).
6. **Order by acceptance.** Put the universal quick add first, the bundle second.
7. **Never pre-check an optional add-on.** See the compliance note below.
8. **Do not make add-ons "Required"** unless the item really is a choice between included options (for example, shampoo scent).
9. **Mirror the names** used at the counter and on the estimate sheet.
10. **Test the flow on a phone** as a new client and as a returning one. Count taps from service to confirm; each add-on step should add one screen at most.

## Booking-page copy (paste and edit)

```
Make it a spa day (optional)

[ ] Fresh Breath Brush  +$12
    Toothpaste brush and breath spray. Kisses improve immediately.
[ ] Smooth Nails  +$12
    Clipped, then filed round. Kinder to floors and legs.
[ ] Soft Coat Deep Condition  +$18
    Moisture mask for dry or tangle-prone coats. Easier brushing at home.
[ ] The Favorite: all three  +$34 (save $8)

Not sure? Skip this. Your groomer will recommend what fits at check-in.
```

The last line matters. It tells clients that skipping is fine and sets up the check-in recommendation.

## Pre-visit messages

The confirmation and reminder are a second booking moment, especially for clients booked by phone or on a standing schedule who never see the booking page.

An add-on offer can turn a confirmation text into marketing. Send the versions below only to clients with a separate [marketing-text opt-in](../marketing-compliance-and-legal/sms-tcpa.md); everyone else gets the date and time alone.

**Confirmation add-on line**
"[Business]: you're booked, [Pet Name], [date] at [time]. Tell us first if [he/she] has been ill, hurt or has bitten anyone. Want to add a Fresh Breath Brush ($12) or Shed-Less Treatment (from $25)? Reply ADD and we'll text you options. Reply STOP to opt out."

**Two-day reminder with link**
"[Business] reminder: [Pet Name]'s groom is [day] at [time]. Tell us first if [he/she] has been ill, hurt or has bitten anyone. Add a spa upgrade here: [link]. Reply C to confirm or STOP to opt out."

**Pre-check-in form** (Gingr PreCheck or any form tool): include the same three checkboxes next to the vaccine and contact confirmations.

Edgeless's experience suggests timing and framing matter more than discounts: its schools sent [Sunday-evening messages framed around convenience rather than price and saw a lift of 10% or more in a week](https://www.zenoti.com/blog/edgeless-beauty-group-drives-add-ons-with-zenoti) (the article does not say whether that was revenue or bookings).

Sequence design and consent: [`../reminders-email-sms-winback/_overview.md`](../reminders-email-sms-winback/_overview.md) and [`../marketing-compliance-and-legal/_overview.md`](../marketing-compliance-and-legal/_overview.md). A text that promotes a paid upgrade is marketing content, so it needs the right level of consent under TCPA in the US and CASL in Canada; do not assume a service-reminder consent covers it. Check the compliance type before sending.

## Compliance note: pre-checked boxes and surprise totals

- The FTC's 2021 enforcement policy statement on negative-option (recurring) offers says [a pre-checked box does not amount to affirmative consent](https://www.ftc.gov/system/files/documents/public_statements/1598063/negative_option_policy_statement-10-22-2021-tobureau.pdf) (footnote 46). That statement is about recurring charges, not one-time add-ons, but the principle is the safe standard: the client actively chooses every paid extra.
- Show the running total before the client confirms, including any add-ons.
- Canada: the Competition Act treats advertising a price that is unattainable because of mandatory added fees ("drip pricing") as deceptive ([Competition Bureau](https://competition-bureau.canada.ca/en/node/662)). Optional add-ons are fine; mandatory fees must be in the headline price.
- State consumer-protection laws vary; check locally.

## Measuring

Weekly, from the booking system's report:

| Metric | Formula |
|---|---|
| Online attach rate | Online bookings with at least one add-on / online bookings |
| Add-on revenue per online booking | Online add-on dollars / online bookings |
| Counter attach rate | Same, for phone and in-person bookings |
| Item mix | Units per add-on |

Compare online with counter. If online is far higher, the counter script needs work; if far lower, the page needs fewer, clearer options. AI recommendation features that pick the add-on per pet are covered in [`../../04-ai/_taxonomy.md`](../../04-ai/_taxonomy.md).

## How a groomer makes money with this

- Spend one hour this week switching on three add-ons and one bundle in your booking flow, limited to the right services, prices shown, durations set.
- Add one add-on line to the confirmation text, only for clients with a marketing-text opt-in.
- If 40% of your bookings are online and 20% of those add a $14 item, that is 0.40 x 0.20 x $14 = $1.12 per visit across the whole book: $1,344 a year in sales on 1,200 visits, $5,040 on 4,500 (before commission and product), for an hour of setup.
- Review item mix monthly and swap the weakest item.
