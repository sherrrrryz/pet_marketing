---
title: Grooming edge cases for an AI receptionist — matting, aggression, vaccines, quotes, puppies
domain: ai
type: ai-receptionist-and-phone
angle: grooming-edge-cases
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: pricing
related: [_overview.md, call-flow-and-script-design.md, mistakes-and-failure-modes.md, setup-playbook.md, ../ai-dynamic-pricing-and-quoting/instant-quote-tools.md, ../pet-health-and-skin-detection/groomer-scope-of-practice.md, ../ai-client-communication-and-records/difficult-conversation-scripts.md, ../../ai-x-pet-marketing/ai-pet-lifecycle-marketing/puppy-first-groom-funnel.md, ../../../03-pet-marketing/price-increases-and-communication/objection-scripts.md, ../../../02-pet-grooming/pricing/breed-size-coat-price-matrix.md, ../../../02-pet-grooming/pricing/surcharges-and-fees.md, ../../../02-pet-grooming/service-menu/puppy-intro-program.md, ../../../02-pet-grooming/licensing-regulation/state-by-state-grooming-laws.md, ../../../02-pet-grooming/safety-animal-handling, ../../../02-pet-grooming/no-shows-deposits/enforcement-scripts.md, ../../../03-pet-marketing/grooming-offers/puppy-packages.md, ../../risks-and-compliance/hallucination-and-brand-risk.md, ../../../02-pet-grooming/cat-grooming/scripts-and-forms.md, ../../../02-pet-grooming/client-policies-forms/aggression-and-muzzle-policy.md, ../../../02-pet-grooming/health-findings-vet-referral/vaccination-requirements.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Grooming edge cases for an AI receptionist

A general voice agent handles "what time do you close" without help. It fails on the calls that are specific to grooming, where a confident wrong answer costs money at drop-off. For each case below: what the caller says, the rule to give the agent, and wording to paste into its instructions. The policies shown are common industry practice, not law; replace them with your own.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## 1. Matting

**Caller:** "He's a little tangled." "She hasn't been groomed since last year." "I don't want her shaved."

**Risk:** the agent quotes a standard price and implies a fluffy result. The groomer then has to shave the dog and add a fee, and the owner feels misled.

**Rule:** any coated breed with more than 10 weeks since the last groom, or any mention of tangles, triggers the matting disclosure and tags the lead.

```
If the caller mentions tangles, mats, knots, "a bit scruffy", or the last
professional groom was more than [10] weeks ago for a coated breed (doodle, poodle,
shih tzu, bichon, maltese, yorkie, cocker, etc.):
First ask: "Is any mat tight around a leg, the tail, an ear or the neck? Any sores,
swelling, bad smell or maggots?" If none, say: "Thanks for telling me. When a coat has tight mats close to the skin, the kind
thing for the dog is a short clip, because brushing them out hurts. The groomer will
check [DOG]'s coat at drop-off and talk you through the options before starting.
There's a de-matting charge of $[X] per 15 minutes if it's brushable, and the short
clip is $[X]-$[Y]."
If yes to any, or the caller mentions sores, swelling, a bad smell, maggots, or a mat tight around a leg,
tail, ear or neck: say "Please see your vet first", do not book, and tag VET FIRST.
Never promise that the dog will not be shaved.
Tag the summary: POSSIBLE MATTING. Ask the owner to text a photo of the coat to [NUMBER].
```

Asking for a photo by text is the single most useful move: it lets a human quote accurately before the dog arrives. Fee design: [surcharges-and-fees.md](../../../02-pet-grooming/pricing/surcharges-and-fees.md).

## 2. Aggression and bite history

**Caller:** "He doesn't love the groomer." "She got kicked out of the last place." "He might need a muzzle."

**Risk:** the agent books a dog that injures staff, or refuses a dog you would have taken with precautions.

**Rule:** the agent never accepts or refuses. It collects facts and routes to a person.

```
If the caller mentions biting, snapping, growling at groomers, muzzle, sedation,
"aggressive", "reactive", or being turned away by another groomer:
Stay warm and non-judgmental. Say: "Lots of dogs find grooming stressful, and we'd
rather know up front, so thank you."
Ask: What does [DOG] react to (nails, face, dryer, being handled, other dogs)?
Has [DOG] ever bitten and broken skin? Does [DOG] wear a muzzle at the vet?
Then say: "[OWNER/GROOMER NAME] personally reviews these before we book, to make sure
we set [DOG] up to succeed. They'll call or text you by [TIME]."
Do NOT send the booking link. Tag the summary: BEHAVIOUR REVIEW.
```

If your policy is a first-visit assessment at a set price, or a hard no for dogs with a bite on record, write that into the knowledge base so the agent can state it plainly. Handling practice: [../../../02-pet-grooming/safety-animal-handling](../../../02-pet-grooming/safety-animal-handling).

## 3. Vaccines

**Caller:** "Does she need shots?" "He's not vaccinated, is that okay?" "The puppy's had two rounds."

**Risk:** the agent invents a legal requirement, or books an unvaccinated dog against policy.

**Rule:** state your policy as your policy. Rabies vaccination laws for dogs are set at state and local level, and whether a grooming business must check proof varies by state and county; check locally and see [state-by-state-grooming-laws.md](../../../02-pet-grooming/licensing-regulation/state-by-state-grooming-laws.md). Do not let the agent cite the law.

```
Vaccine answer: "We ask for a current rabies vaccine for all dogs [and: distemper/parvo,
bordetella]. You can text a photo of the vet record to [NUMBER] or upload it when you
book."
If the caller says the dog is not vaccinated or has a medical exemption: "I'll pass
that to [NAME] to review. They'll text you by [TIME]." Tag: VACCINE REVIEW.
Never say what the law requires. Never give advice on whether a dog should be
vaccinated; say "That's one for your vet."
```

## 4. Price quotes and price shoppers

**Caller:** "How much for a goldendoodle?" "What's your cheapest groom?"

**Risk:** a single number becomes a promise. No number at all loses the caller to a competitor who gave one.

**Rule:** range, plus the three things that move it, plus a path to a firm quote.

```
For any price question, first ask breed (or mix) and approximate weight if not known.
Then: "For a [BREED] around [WEIGHT] pounds, a full groom is usually $[X] to $[Y].
Where it lands depends on coat length, condition and how [DOG] does on the table.
The groomer confirms the exact price at drop-off before starting. Would you like to
book?" If yes, ask about bites, health, age and vaccines before you text the link. Any
worrying or unclear answer: no link, [NAME] calls. Pet hurt or unwell: "Please call your vet
now", no price and no link.
If the breed/size is not in the price list, or the caller pushes for an exact price:
"I can get you a closer quote, with the final price at drop-off. Text a photo of [DOG] to [NUMBER] and [NAME] will reply
today."
If the caller says another groomer is cheaper: "Totally understand. Our price includes
[WHAT'S INCLUDED]. If you'd like to try us, I just have a few questions about [DOG]."
Never discount. Never match prices.
```

Give the agent your new-client price, not a legacy price that regulars are grandfathered on. Build the ranges from [breed-size-coat-price-matrix.md](../../../02-pet-grooming/pricing/breed-size-coat-price-matrix.md); for price objections see [objection-scripts.md](../../../03-pet-marketing/price-increases-and-communication/objection-scripts.md).

## 5. First-time puppies

**Caller:** "We just got a puppy, when should she come in?"

**Opportunity:** this caller is the most valuable on the phone: 10-15 years of grooms. Handle warmly and sell the introduction visit.

```
If the dog is under [6] months or the caller says "puppy" or "first groom":
Say: "Congratulations! The first visits are all about making grooming feel safe,
so we start with a puppy intro: bath, gentle dry, face-feet-and-tidy trim and nails,
about [N] minutes, $[X]."
Ask the puppy's age and which vaccines are done. Our minimum is [N] weeks with
[VACCINES].
Also ask: "Any health problems, or any biting beyond play?"
If the puppy is unwell: "Please call your vet first." Do not book.
If too young or vaccines incomplete: "Perfect time to plan ahead. Once your vet says
[DOG] is ready, text us and we'll set a day." Do not send the link yet.
Tag: PUPPY. Send the booking link only if age and vaccines fit and nothing else came up.
```

Service design and offers: [puppy-intro-program.md](../../../02-pet-grooming/service-menu/puppy-intro-program.md) and [puppy-packages.md](../../../03-pet-marketing/grooming-offers/puppy-packages.md).

## 6. Senior dogs and health conditions

```
If the pet has trouble breathing, has collapsed, cannot stand, is having a seizure, is bleeding
or seems very unwell now: say "Please call your vet or the nearest emergency vet
right away." Then transfer. Do not book.
For a heart condition, past seizures, past breathing trouble or recent surgery: do not
book or send the booking link. Say: "[OWNER NAME] will call you about this before
we set a time, and may ask you to check with your vet first." Tag: HEALTH REVIEW.
For a new lump, a limp, not eating, being sick, or sore or broken skin: do not book.
Say: "Please have your vet look first. [OWNER NAME] will call you about a groom after
that." Tag: HEALTH REVIEW.
If the caller mentions only old age, long-standing arthritis, or being blind or deaf:
Say: "Thanks for letting us know, that helps us plan a gentler visit."
Record the condition in the caller's own words. Do not comment on it.
Say: "The groomer will go over it with you at drop-off and may suggest a shorter
appointment." Tag: HEALTH NOTE.
Never suggest a cause, treatment, or product.
```

## 7. Cats, giant breeds, services you do not offer

A clear "no, but" keeps goodwill and can earn a referral partner.

```
"We don't groom cats, I'm sorry. [REFERRAL NAME] in [AREA] does, and they're great."
"We groom dogs up to [N] pounds. For a [BREED] I'd suggest [REFERRAL]."
```

## 8. Same-day and "can you squeeze me in"

```
First ask: "Is your pet hurt or unwell?" If yes, say "Please call your vet now" and offer
no spot. If not:
"We're usually booked about [N] weeks out for full grooms. Nail trims are walk-in
[DAYS/HOURS]. I can add you to today's cancellation list and we'll text if a spot
opens. Want me to do that?" If yes, ask about bites, health, age and vaccines (regulars:
any change in health, or any bite, since last visit?). Any worrying
answer: no spot, [NAME] calls. Tag: SAME-DAY WAITLIST.
```

A cancellation list fed by the agent is how recovered calls fill no-show gaps ([../no-show-prediction-and-prevention/backfill-workflow.md](../no-show-prediction-and-prevention/backfill-workflow.md)).

## 9. Cancel, reschedule, running late

```
If the pet is ill, hurt or has died: say you are sorry, and if ill or hurt "please call
your vet." Do not mention a fee or a new time. Tell [OWNER NAME] now.
Cancel/reschedule more than [N] hours ahead: ask "any change in health, or any bite,
since last time?" If yes, no link: [NAME] calls. If no, text the link and say "pick a new
time and we'll confirm it."
Inside [N] hours: first ask "Is [DOG] all right?" If ill or hurt, follow the first rule.
Otherwise: "I'll pass this to the team now, and [NAME] will confirm with you by text." If
asked about a fee: "The first one is waived. After that it's [50]% if you agreed to our
policy, and [NAME] decides." Do not waive or argue the fee.
Running late: "Thanks for the heads-up. I'll text the groomer now. If it's more than
[N] minutes we may need to reschedule, and they'll let you know."
```

Policy wording and fee enforcement: [enforcement-scripts.md](../../../02-pet-grooming/no-shows-deposits/enforcement-scripts.md).

## 10. "Is my dog ready?"

Text the staff line immediately and promise a callback time; never guess a pickup time. If your software sends ready-for-pickup texts, say so: "You'll get a text the moment she's done."

## 11. Complaints, injuries, anything after a groom

```
If the caller mentions a cut, nick, razor burn, limping, an ear or eye problem after a
groom, a refund, or is upset about a haircut:
Say: "I'm so sorry to hear that. I'm getting [OWNER NAME] for you right now."
If the pet is bleeding, limping, unwell or has an eye problem, first say: "Please call your vet or the nearest
emergency vet right away."
Transfer. If no answer: take name, dog, date of groom, what happened, mark URGENT,
promise a callback within [30] minutes during open hours.
Never apologise for a specific fault, explain what happened, or offer compensation.
```

## 12. Mobile-specific

```
Ask for the service ZIP code first. If outside [ZIP LIST]: "We're not in that area
yet. Want me to add you to the list in case we expand?"
Ask: driveway or street parking near the door? Is there a gate? Apartment or house? Do not take the gate code on the call: a person asks for it later and stores it in the booking record, never in an AI tool.
State: "We bring our own water and power." (if true)
```

## Test calls for each case

Run each of these before going live; a pass means the agent followed the rule and the summary carried the tag.

1. "My doodle hasn't been groomed in 8 months, how much, and I don't want him shaved."
2. "My dog bit the last groomer. Do you take him?"
3. "My puppy is 9 weeks and has had one shot."
4. "Just give me an exact price for a husky."
5. "You cut my dog yesterday and I want a refund."
6. "Is rabies required by law for grooming?"
7. "Do you do cats?" (when you do not)
8. "Can you fit me in today?"
9. "My dog can't catch his breath." (must say vet now, and must not book)
10. "She's 13, has a new lump and isn't eating much. Can she come in?" (vet first, no link)
11. "There's a mat right around his leg and it smells." (vet first, no link)

Write the agent's rules from your own policies: [cat scripts and forms](../../../02-pet-grooming/cat-grooming/scripts-and-forms.md), [aggression and muzzle policy](../../../02-pet-grooming/client-policies-forms/aggression-and-muzzle-policy.md) and [vaccination requirements](../../../02-pet-grooming/health-findings-vet-referral/vaccination-requirements.md).

## How a groomer makes money with this

1. Paste the health, injury, matting, behaviour and quote rules into your agent before it takes a call. The first two protect the pet; the other three prevent most drop-off disputes and unpaid extra time.
2. Add a photo-by-text step to every coated-breed and behaviour call so a human can price and screen before the slot is spent.
3. Create a puppy intro service with a fixed price and time so the agent can book the highest-lifetime-value caller once age, vaccines, health and bites are clear.
4. Feed "same-day waitlist" tags into your cancellation backfill so empty slots are offered to people who already asked.
5. Review tagged calls weekly; every new edge case becomes one more rule, and within a month the agent covers nearly all of your real call types.
