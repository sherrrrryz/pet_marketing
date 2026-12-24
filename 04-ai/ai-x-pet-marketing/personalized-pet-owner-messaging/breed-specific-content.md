---
title: Breed- and coat-specific message content
domain: ai
type: personalized-pet-owner-messaging
angle: breed-specific-content
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [_overview.md, pet-profile-data-model.md, seasonal-and-weather-triggers.md, prompts-and-templates.md, ../ai-rebooking-and-winback/rebooking-cadence-by-coat-type.md, ../ai-pet-lifecycle-marketing/_overview.md, ../../ai-x-pet-grooming/computer-vision-coat-breed-style/_overview.md, ../../../02-pet-grooming/service-menu/breed-standard-and-pet-trims.md, ../../../02-pet-grooming/service-menu/puppy-intro-program.md, ../../../02-pet-grooming/service-menu/senior-and-special-needs.md, ../../../05-lead-conversion/pet-industry-specifics/breed-and-species-specific-leads/doodle-leads.md, ../../../02-pet-grooming/breed-coat-knowledge/coat-type-system.md, ../../../02-pet-grooming/breed-coat-knowledge/double-coats-and-shave-down-debate.md, ../../../02-pet-grooming/breed-coat-knowledge/doodles-and-poodle-mixes.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Breed- and coat-specific message content

The goal of breed-specific content is one thing: the owner reads the message and thinks "they know my dog". That belief is what justifies a shorter visit interval, a de-shed package or a higher price than the chain store. This file gives the coat-group mapping, a content block for each group, the lifecycle moments that deserve their own message, and the limits of what a groomer should say.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## Map breeds to ten coat groups

Write content per coat group and drop the breed name in as a merge field. Ten groups cover nearly every pet on the books.

| coat_group | Typical breeds | What the owner worries about | Typical interval (weeks) |
|---|---|---|---|
| clip-curly | Poodle, doodles, Bichon, Portuguese Water Dog, Lagotto | Matting, shave-downs, cost | 4 to 6 |
| clip-silky | Shih Tzu, Maltese, Yorkie, Havanese, Lhasa, Cavalier (trim) | Face and eye hair, tangles, tear stains | 4 to 8 |
| double-heavy | Husky, Malamute, Samoyed, Newfoundland, Great Pyrenees, Bernese, Chow | Shedding, heat, "can you shave him?" | 6 to 10 |
| double-medium | Golden, Lab, German Shepherd, Aussie, Corgi, Border Collie | Shedding, feathering tangles, smell | 6 to 12 |
| smooth-short | Frenchie, Bulldog, Boxer, Pit mixes, Beagle, Dachshund (smooth), Chihuahua (smooth) | Skin folds, smell, nails, shedding they did not expect | 6 to 12 (bath and nails) |
| hairless | Chinese Crested (hairless variety), Xoloitzcuintli, American Hairless Terrier | Oily skin, sun, what to use at home | 4 to 6, plus weekly baths at home |
| wire | Schnauzer, most terriers, Wirehaired Pointer | Coat texture, beard, hand-strip or clip | 6 to 10 |
| corded-specialty | Komondor, Puli, show coats, hand-strip clients | Specialist skill | by arrangement |
| cat-long | Persian, Maine Coon, Ragdoll, long-haired domestics | Mats, hairballs, lion cut | 6 to 12 |
| cat-short | Domestic shorthair | Shedding, nails, dandruff | 8 to 16 |

Intervals are working ranges from trade practice (unsourced estimates), consistent with published guidance where it exists: the AKC suggests a professional groom every four to six weeks for a Golden Retriever's coat and feet ([AKC](https://www.akc.org/expert-advice/health/how-to-groom-golden-retriever/)) while PetSmart says six to eight ([PetSmart](https://www.petsmart.com/learning-center/dog-care/golden-retriever-grooming-tips)); for Goldendoodles most consumer guides say six to eight weeks ([Dogster](https://www.dogster.com/dog-health-care/grooming/goldendoodle-grooming)) with curlier coats closer to four to six ([MoeGo blog](https://www.moego.pet/blog/goldendoodle-haircuts)). Set each pet's own target_interval_weeks from what your groomer sees. Cadence detail lives in [rebooking-cadence-by-coat-type.md](../ai-rebooking-and-winback/rebooking-cadence-by-coat-type.md).

## Know your own mix first

National popularity is a poor guide to your book. The AKC's 2025 registration ranking, released in March 2026, runs French Bulldog, Labrador, Golden Retriever, German Shepherd, Dachshund, Poodle, Beagle, Rottweiler, German Shorthaired Pointer, Bulldog ([AKC](https://www.akc.org/expert-advice/dog-breeds/most-popular-dog-breeds-2025/)), and it counts registered purebreds only, so it leaves out doodles and other mixes entirely. A typical suburban salon's revenue skews hard toward clip coats: doodles, Shih Tzus, Yorkies, poodle mixes (unsourced estimate: 50% to 65% of grooming revenue).

Run this once: export pets with visits in the last 12 months, count pets and revenue by coat_group. Write content for the top three groups first. If doodles are 28% of revenue, the doodle block gets the most care.

## Content blocks

Each block has a hook (what the owner notices), a fact (why it happens), and an ask. Keep the fact to one sentence. These are raw material for the model, not finished messages.

**clip-curly (doodles, poodles, bichons)**
- Hook: "The coat looks fine on top and is felting underneath: behind the ears, armpits, collar line, tail base."
- Fact: curly hair that sheds into itself tangles instead of falling out, so mats form at the skin where brushing misses.
- Ask: stay on a 4 to 6 week cycle, or add a brush-out bath at the halfway point.
- Do not say: "hypoallergenic". No dog is reliably so, and it is a medical-adjacent claim.
- One guide warns that stretching a Goldendoodle to twelve weeks makes matting almost certain ([Petful](https://www.petful.com/dog-breeds/goldendoodle-grooming/)). That is the honest reason for the shorter cycle.

**clip-silky (Shih Tzu, Yorkie, Maltese)**
- Hook: hair in the eyes, a damp beard, tangles where the harness sits.
- Fact: fine hair grows continuously and knots with friction.
- Ask: a face, feet and sanitary tidy between full grooms ("the mini"), priced at about a third of a full groom.

**double-heavy and double-medium (huskies, goldens, shepherds)**
- Hook: tumbleweeds on the floor; a dull, clumpy coat.
- Fact: the undercoat releases in spring and fall; loose undercoat that stays in traps heat and moisture.
- Ask: a de-shed blow-out at the start of each coat change, and no shave-down. See [seasonal-and-weather-triggers.md](seasonal-and-weather-triggers.md).

**smooth-short (Frenchies, bulldogs, labs counted here if short)**
- Hook: "Short coat, so no grooming needed" is the belief to change.
- Fact: short coats still shed, nails still grow, and facial folds and ears hold moisture.
- Ask: a bath, nails and ear clean every 6 to 8 weeks; a nail-only membership.
- Careful: say "we clean and dry the folds", never "prevents infection".

**hairless (Chinese Crested, Xolo)**
- Hook: "No hair, so nothing to groom" is the belief to change.
- Fact: the AKC advises weekly bathing for these dogs ([AKC](https://www.akc.org/expert-advice/health/groom-hairless-dog/)).
- Ask: a skin-care bath and nails every 4 to 6 weeks, with a home routine in between. Never offer a de-shed or a haircut package.
- Careful: never name a skin problem. Say what you saw and suggest the vet.

**wire (schnauzers, terriers)**
- Hook: beard smell, a coat going soft or pale.
- Fact: clipping softens a wire coat over time; hand-stripping keeps texture and color.
- Ask: choose the finish on purpose; offer hand-stripping if you do it ([hand-stripping-and-carding.md](../../../02-pet-grooming/service-menu/hand-stripping-and-carding.md)).

**cats**
- Hook: mats along the back and hips, especially in older or heavier cats that have stopped grooming there.
- Ask: a comb-out or lion cut on a schedule rather than an emergency.

## Lifecycle moments by breed

These are high-value triggers because the timing is predictable from fields you already hold. They are marketing: text only clients who agreed to marketing texts and have not opted out, 10am-7pm Monday to Saturday, no legal holidays, with your business name and a STOP line.

| Moment | Who | When to send | Message | Revenue effect |
|---|---|---|---|---|
| First groom after puppy intro | Puppies whose vet-advised vaccines are up to date | 3 to 4 weeks after the intro visit | "Next step in getting {{pet_name}} used to the table" | Builds the habit before the coat needs it |
| Puppy coat change | clip-curly, clip-silky | Age 6 to 7 months, before most start | "The adult coat is coming in under the puppy fluff. This is when mats start overnight. Let's go to every 4 weeks until it's through" | 2 to 4 extra visits in the first year; avoids the shave-down that loses clients |
| First summer / first winter | All, first year with you | Season start | Coat-group seasonal block | Add-on attach |
| Adult interval check | Any pet whose actual interval runs 3+ weeks over target | After two late cycles | "{{pet_name}} has been coming every {{actual}} weeks; the coat is telling us {{target}} would be easier on her" | Frequency |
| Senior comfort | Senior life stage | Birthday month or first visit after the threshold | Shorter sessions, morning slots, non-slip mat, warm drying | Retention through the oldest years; often a small senior surcharge, with 30-60 days' notice to existing clients and their written agreement |

On timing the coat change: puppies generally start losing the puppy coat at four to six months, with long and double coats sometimes holding it to about a year ([AKC](https://www.akc.org/expert-advice/health/why-does-your-puppy-shed-their-coat/)); a grooming-supplier guide puts the doodle coat change anywhere from 6 to 14 months, most often 9 to 12 ([AllGroom](https://allgroom.co.nz/blogs/breed-guides/oodle-puppy-adult-coat-change)). So send the warning at 6 to 7 months. This single message matters most for doodles: the first matted shave-down is when many owners blame the groomer and leave (unsourced observation). New-puppy handling at the lead stage: [new-puppy-leads.md](../../../05-lead-conversion/pet-industry-specifics/new-puppy-and-new-mover-triggers/new-puppy-leads.md).

Puppy coat-change script:
> Hi {{owner_first}}, {{groomer}} at Wag & Co. {{pet_name}} is {{age_months}} months, about when the adult coat starts growing in and mats form fast. I'd suggest every 4 weeks until it's through, plus a quick brushing lesson at pickup. Want me to set up the next two visits? Any health change or bite since last time? Reply STOP to opt out.

## Mixed breeds and unknowns

- Use the coat, not the label. "Lab mix" can be smooth-short or double-medium; the groomer decides at the first visit and sets coat_group.
- Use the owner's own words for the breed. If they say "goldendoodle", write goldendoodle, not "Golden Retriever x Poodle cross".
- If breed_primary is UNKNOWN, the template drops the breed and says "{{pet_name}}'s coat". Never guess. A wrong breed in a message is worse than none.
- Rescue mixes: owners enjoy "one of a kind" language; avoid "mutt".

## What a groomer should not claim

| Tempting line | Problem | Say instead |
|---|---|---|
| "Poodles are prone to ear infections, so..." | Health claim; alarming | "We clean and dry {{pet_name}}'s ears every visit and tell you if anything looks off" |
| "Hypoallergenic coat" | Not reliably true | "Low-shedding coat" |
| "Shaving will ruin the coat forever" | Overstated | "I can't promise how a double coat grows back; some come in patchy. It also shields from sun and heat, so we suggest a de-shed instead" |
| "{{breed}}s need X" as a universal | Individuals vary | "Most {{coat words}} coats do best with..." |
| Anything about a lump, limp, weight or teeth as a diagnosis | Veterinary territory | "We noticed X on the left hip today. Worth showing your vet" (sent as a one-to-one note, never a campaign) |

## How AI helps, and its limits

- **Good at:** turning a block into ten differently worded messages in your voice; adapting one block to email length, text length and a caption; explaining a coat fact in plain words.
- **Unreliable at:** breed facts in detail. Language models state grooming folklore with confidence. The groomer reviews every content block once before it enters the library; after that the model only rephrases approved facts. Use the "facts only from this block" instruction in [prompts-and-templates.md](prompts-and-templates.md).
- **Photo-based breed or coat detection** exists but is not needed here; the groomer has hands on the dog. See [computer-vision-coat-breed-style](../../ai-x-pet-grooming/computer-vision-coat-breed-style/_overview.md).

## Worked math: the puppy coat-change message

3-groomer salon, 900 active pets. Assume 9% are under 12 months in a given year (80 puppies) and 55% of those are clip coats: 44 puppies. Unsourced estimates throughout.

- Without the message: 30% hit a matted shave-down in year one (13 dogs), and a third of those owners do not return (4 clients lost). At $78 a visit and 8 visits a year, each lost client is about $624 a year: $2,500 a year, compounding.
- With the message: half accept the 4-week cycle for four months, adding about 1.5 visits each: 22 x 1.5 x $78 = $2,570. If shave-down losses halve, that keeps another $1,250.
- Total: about $3,800 in sales in the first year from 44 text messages, of which a commission salon keeps about $1,600.

Get the facts from the trade pages first: [coat type system](../../../02-pet-grooming/breed-coat-knowledge/coat-type-system.md), [double coats and shave-downs](../../../02-pet-grooming/breed-coat-knowledge/double-coats-and-shave-down-debate.md) and [doodles and poodle mixes](../../../02-pet-grooming/breed-coat-knowledge/doodles-and-poodle-mixes.md).

## How a groomer makes money with this

- Count pets and revenue by coat group this week, and write content blocks for the top three.
- Have the lead groomer approve each block's facts once; lock them as the only facts the AI may use.
- Turn on the puppy coat-change message for clip coats at 6 to 7 months, to opted-in clients only. On the estimates above it is worth more per message than any other send here.
- Use breed content to justify interval, not to decorate. Every breed message ends with a specific next step: a date, a cycle, or an add-on.
- Add the senior comfort message for opted-in clients at the senior threshold and offer morning slots.
- Keep health observations out of campaigns. They go in a personal note from the groomer on the day.
