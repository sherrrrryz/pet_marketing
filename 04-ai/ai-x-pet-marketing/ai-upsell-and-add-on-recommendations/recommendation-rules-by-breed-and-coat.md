---
title: Recommendation rules by breed, coat, season and history
domain: ai
type: ai-upsell-and-add-on-recommendations
angle: recommendation-rules-by-breed-and-coat
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: upsell
related: [_overview.md, playbook.md, scripts.md, checkout-and-booking-upsells.md, mistakes-and-failure-modes.md, ../personalized-pet-owner-messaging/_overview.md, ../../ai-x-pet-grooming/computer-vision-coat-breed-style/_overview.md, ../../../02-pet-grooming/add-ons-upsells/add-on-catalog-with-margins.md, ../../../02-pet-grooming/recurring-revenue-programs/maintenance-schedule-by-coat.md, ../../../03-pet-marketing/add-ons-and-upsells/add-on-menu-design.md, ../../../02-pet-grooming/breed-coat-knowledge/coat-type-system.md, ../../../02-pet-grooming/breed-coat-knowledge/double-coats-and-shave-down-debate.md, ../../../02-pet-grooming/health-findings-vet-referral/ears-anal-glands-nails-teeth-limits.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Recommendation rules by breed, coat, season and history

An "AI recommendation" for a grooming business with 300 to 2,000 pets on file is not machine learning. There is not enough data for a model to learn from. What works is a short rule table that you write once, plus a language model (ChatGPT, Claude, Gemini) that applies the rules to each pet's record and writes the offer in your voice. The rules carry your grooming judgment. The model does the matching and the wording.

This file gives the rule table. The step-by-step build is in [playbook.md](playbook.md) and the wording is in [scripts.md](scripts.md).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## The four inputs

| Input | Where it lives | Why it matters |
|---|---|---|
| Coat type (derived from breed) | Pet profile: breed field, groomer notes | Decides which add-ons are even relevant. De-shed on a Poodle is a wasted offer |
| Season and local weather | Calendar | Coat blow, mud, road salt, fleas, holidays |
| Visit history | Appointment and invoice export | What they bought, what they declined, how long between visits |
| Flags | Groomer notes | Matting, skin, anxiety, bite risk, senior, allergies: these block or trigger offers |

Use coat type, not breed, as the main key. There are roughly 200 AKC-recognized breeds (unsourced estimate) plus endless mixes, but only seven coat groups that change what you sell. Ask the model to map breed to coat group once, then correct its mistakes by hand (doodles and mixed breeds are where it errs; go by the groomer's note, not the breed label).

## Rule table: coat group to offer

Prices are example menu prices for a mid-market US salon (unsourced estimates). Published reference points for comparison: a 2026 consumer price guide puts teeth brushing near $10 and a blueberry facial near $5 on average ([Hepper](https://articles.hepper.com/dog-grooming-costs/)); Pet Supplies Plus roundups list de-shed upgrades at $25 to $30 and teeth brushing at $10 ([Dogster](https://www.dogster.com/lifestyle/how-much-does-pet-supplies-plus-grooming-cost), [The Vet Desk](https://thevetdesk.com/pet-health-wellness/dogs/pet-supplies-plus-grooming-prices/)).

| Coat group | Typical breeds | First offer | Second offer | Never offer |
|---|---|---|---|---|
| Double coat | Husky, German Shepherd, Golden, Lab, Corgi, Aussie, Pomeranian | De-shed treatment ($20-$35 by size) | Nail grind ($10-$15); seasonal de-shed package (2 visits) | A shave-down as a shedding fix. The AKC and most trade sources advise against shaving double coats ([AKC](https://www.akc.org/expert-advice/dog-grooming/how-to-groom-a-double-coated-dog/)) |
| Curly / wool | Poodle, doodles, Bichon, Portuguese Water Dog | Maintenance plan: bath and tidy between full grooms ($55-$70) | Conditioning treatment ($12-$18); brush-out lesson plus brush (retail) | De-shed. "Light de-matting" when the coat is pelted |
| Drop / silky | Shih Tzu, Yorkie, Maltese, Havanese, Lhasa | Face refresh: tear-stain facial ($8-$12) | Teeth brushing ($8-$12); face-feet-sanitary tidy between grooms ($30-$40) | De-shed |
| Short / smooth | Boxer, Pit mix, Beagle, Frenchie, Dachshund, Chihuahua | Nail grind ($10-$15) | De-shed for Beagles and Pugs; paw balm ($6-$10); wrinkle clean for bulldog types | Conditioning packages, long-coat language |
| Hairless | Chinese Crested (hairless variety), Xoloitzcuintli | Skin-care bath every 4-6 weeks | Nail grind; a home-bath lesson | De-shed, haircut packages, any claim to treat skin |
| Wire | Schnauzer, Westie, Scottie, Wire Fox, Airedale | Beard and face scrub ($8-$12) | Hand-strip surcharge only if you offer it; teeth brushing | De-shed |
| Combination / feathered | Cavalier, Cocker, Setter, Spaniel mixes | Ear cleaning plus feathering tidy ($10-$15) | Conditioning treatment; de-shed in coat-blow months | Shave-downs offered as a default |

Curly and other mat-prone coats are commonly put on a four to six week schedule ([iHeartDogs, "Ask a Groomer"](https://iheartdogs.com/ask-a-groomer-how-often-should-i-groom-my-dog/)). That makes the highest-value "add-on" for a doodle a shorter interval, not a $10 extra. See [membership-and-package-design.md](membership-and-package-design.md).

## Season rules

| Window (adjust to your climate) | Trigger | Offer |
|---|---|---|
| Mar-May and Sep-Nov | Double coat with an appointment in the window. Coat blow happens once or twice a year and the heavy phase lasts roughly two to four weeks ([PetSmart learning center](https://www.petsmart.com/learning-center/pet-care/how-to-get-your-dog-or-cat-ready-for-warmer-weather); [AKC](https://www.akc.org/expert-advice/dog-grooming/double-coated-dog-breeds/)) | De-shed treatment now, second de-shed visit in 3-4 weeks |
| Jun-Aug | Any coat; swimmers; hot-climate ZIPs | Paw pad trim and balm; ear cleaning for swimmers; shorter trim for curly coats (not double coats) |
| Dec-Feb in snow states | Any dog walked on salted sidewalks | Paw balm add-on; pad trim; retail balm |
| Mud months | Long or feathered coats | Between-groom bath |
| Two weeks before Thanksgiving, Christmas, Easter | Everyone | Holiday finish (bow or bandana, cologne, nail grind) as one bundle |

Flea and tick shampoo is a seasonal seller, but describe it by what the product label says and nothing more. Do not let the model write that a bath "prevents" or "treats" infestations.

## History rules

These decide more than breed does. Put them above the coat rules in priority.

1. **Bought it before: offer it again.** A client who took a de-shed last spring is your most likely yes. Wording: "Same as last time?"
2. **Bought it three visits running: stop asking, propose the package** that includes it.
3. **Declined twice: suppress that offer for six months.** Offer something different or nothing. Repeating the same ask is how clients come to feel "sold to".
4. **Groomer noted matting on the last visit:** offer the maintenance plan and a brush, not a conditioning treatment.
5. **Interval is 50% longer than the coat's recommended interval** (for example a doodle at 9 weeks when the plan is 6): the offer is a pre-booked next date, not an add-on.
6. **First visit:** one low-price, visible add-on only (nail grind or teeth brushing). No membership pitch until visit two.
7. **Senior flag (roughly 7+ years; 5 to 6+ for large and giant breeds):** nail grind on a shorter cycle, pad trim for traction. Keep it about comfort; make no medical claims.

## Blocks

A recommendation engine earns trust by what it does not offer.

| Flag in notes | Block |
|---|---|
| Pet has died, is ill or injured, or there is an open complaint | Every offer and every automated text |
| Bite risk, muzzle, "hates face handling" | Teeth brushing, facials |
| Any note about skin, ears, lumps or pain | Every offer on that body part, until the groomer has looked and decided |
| Skin allergy, vet-prescribed shampoo | Fragranced upgrades, colognes; let the groomer choose the shampoo |
| Anxiety, senior with limited standing time | Anything adding more than 5 minutes on the table |
| Owner said "budget" or declined all extras twice | All paid add-ons for six months. Offer the free rebook only |
| Unpaid balance, repeat no-show | Everything except the deposit policy |

## Priority and the "one offer" rule

Send one offer per visit, two at most. The order when several rules fire:

1. Blocks (remove offers)
2. Repeat of a past purchase
3. Schedule or plan offer (interval too long, matting)
4. Season offer
5. Coat default
6. Nothing. "No offer" is a valid output and should be 20-30% of your list (unsourced estimate).

## Prompt: apply the rules to an export

Paste your rule table and a CSV export (pet name, breed, weight, last three visit dates, last three invoices' line items, groomer notes, and any add-ons the owner declined at the last two visits; if you have never recorded that, start a "declined" column now). Strip owner names, phone numbers and addresses first, including from the notes; see [privacy-and-client-data.md](../../risks-and-compliance/privacy-and-client-data.md).

```
You are helping a dog grooming salon pick ONE add-on to offer each pet at its next visit.
Below are (A) our rule table and add-on menu with prices, and (B) a list of pets.
For each pet return a table row: pet name | coat group | offer | price | rule that fired | confidence (high/med/low) | one-sentence reason in plain words.
Rules:
- Apply blocks first. If a block applies, the offer is "none" unless another offer is allowed.
- Prefer an add-on the pet has bought before. If bought 3 visits in a row, offer the package instead.
- Never offer an add-on listed in the "declined" column for the last two visits.
- If a note mentions skin, ears, lumps, pain, illness, injury, death or a complaint, output "none, groomer to decide". Do not interpret it.
- Use today's date (____) and our location (____) for season rules.
- If the breed is a mix or the coat is unclear, set confidence to low and say what a groomer should check.
- Do not invent add-ons that are not on the menu. Do not make health claims.
- "None" is an acceptable answer.
```

Then spot-check 20 rows yourself. Expect the errors to cluster in three places (unsourced, from how language models typically fail on this kind of table): mixed breeds assigned the wrong coat group, notes the model misread ("no cologne" read as an interest in cologne), and offers that ignore a block. Fix the rule wording and rerun rather than hand-editing 400 rows.

## Worked example

Assumptions: 3-groomer salon, about 450 appointments a month, 520 active dogs. After mapping, the list splits roughly 28% double coat, 30% curly, 17% drop, 18% short, 7% other (unsourced estimate; your mix will differ).

Rules fire in April like this:

| Group | Dogs with an April visit | Offer | Price | Assumed acceptance | Revenue |
|---|---|---|---|---|---|
| Double coat, bought de-shed before | 40 | "Same as last spring?" | $28 | 50% | $560 |
| Double coat, never bought | 85 | De-shed intro | $28 | 15% | $357 |
| Curly, interval over 7 weeks | 60 | Pre-booked bath and tidy at week 4 | $60 | 12% | $432 |
| Drop coat | 75 | Face refresh | $10 | 20% | $150 |
| Short coat | 80 | Nail grind | $12 | 20% | $192 |
| Blocked or "none" | 110 | none | | | $0 |
| **Total** | 450 | | | | **$1,691** |

Acceptance rates are planning assumptions, not benchmarks; the only published reference I found is a salon-software vendor reporting about 25% acceptance of AI-suggested add-ons across its beauty and wellness customers ([Zenoti blog](https://www.zenoti.com/blog/the-add-on-your-guest-would-have-said-yes-to), vendor claim, not pet-specific). Measure your own with [metrics-and-revenue-impact.md](metrics-and-revenue-impact.md).

Check each rule against the [coat type system](../../../02-pet-grooming/breed-coat-knowledge/coat-type-system.md) and the [shave-down debate for double coats](../../../02-pet-grooming/breed-coat-knowledge/double-coats-and-shave-down-debate.md); keep ear, gland and teeth add-ons inside [service limits](../../../02-pet-grooming/health-findings-vet-referral/ears-anal-glands-nails-teeth-limits.md).

## How a groomer makes money with this

- Write the coat-to-offer table for your own menu this week. Seven rows, two offers each, one "never" column. It takes an hour and it is the whole intellectual property of the system.
- Export your pets and have a model tag each one with a coat group. Correct the doodles and mixes by hand.
- Turn on the two history rules first: "bought before, offer again" and "declined twice, stop". They lift acceptance and cut annoyance at the same time.
- Load the season rules into your calendar now: de-shed outreach, by text only to clients who agreed to marketing texts and have not opted out (10am-7pm Monday to Saturday, no legal holidays, business name and STOP line), starts two weeks before your local coat-blow window, paw balm the week of the first salted sidewalks.
- Cap it at one offer per visit and let "none" be an answer. The clients you do not pitch are part of why the others say yes.
