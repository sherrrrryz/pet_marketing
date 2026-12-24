---
title: Messaging Cat Owners With AI - Sequence, Templates and Prompts
domain: ai
type: ai-for-cat-grooming
angle: cat-owner-messaging-and-prompts
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [_overview.md, cat-intake-and-risk-screening.md, cat-booking-and-pricing.md, ../../../02-pet-grooming/cat-grooming/scripts-and-forms.md, ../ai-client-communication-and-records/report-cards-and-post-groom-messages.md, ../../ai-x-pet-marketing/ai-rebooking-and-winback/message-templates.md, ../../ai-x-pet-marketing/personalized-pet-owner-messaging/tone-for-pet-parents.md, ../../risks-and-compliance/tcpa-and-ai-calls-texts.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Messaging cat owners

Many cat owners worry about the trip as much as the groom. A 2026 US survey by the CATalyst Council found that owners who do not take their cat to the vet regularly name stress, for cat and owner, as a barrier, and that carrier strategies and calmer settings help ([Business Wire](https://www.businesswire.com/news/home/20260312381406/en/), search summary). That is vet data; I found no equivalent grooming survey. The reasonable reading is that messages about the carrier and the quiet room should do more for you than messages about style.

Phone scripts, the pickup report and the next-day text already exist in [scripts and forms](../../../02-pet-grooming/cat-grooming/scripts-and-forms.md). This file adds the timing, the versions AI can personalise, and the prompts.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## Set up the assistant once

```
You draft texts for [SALON], which grooms cats.
Facts you may use: [cat days and times]; [no dogs in the room during cat
slots]; one trained person handles each cat; prices [paste].
Style: short, calm, plain. Use the cat's name. No jokes about angry cats.
No "fur baby" unless the owner says it. Under 300 characters for texts.
Never: give medical advice; mention medicine or calming products; promise a
stress-free visit; say a cat is safe to groom; describe skin or health
beyond the exact words I give you; blame the owner for mats.
Any text offering a time asks "Any change in health, or any bite or scratch,
since last time?" and says we confirm once they reply. A cat new to us gets no
time: ask about bites, health, age, vaccines and mats first.
If a cat may be ill or hurt, or has a mat round a leg, tail, ear or neck, sores,
swelling, a bad smell or maggots, write only: call your vet now.
If a cat has died, write nothing and tell me.
If a fact is missing, leave a [BLANK].
Never shorten away the salon name, a price or "Reply STOP to opt out".
```

"We don't put cats in the room with dogs" is a promise. Include it only if it is true at every cat visit.

## The sequence

| When | Purpose | Automatic? |
|---|---|---|
| Within minutes of enquiry | Acknowledge, collect details | Yes |
| Same day | Confirm, ask more or decline | **Person decides**, AI may draft |
| 7 days before | Carrier preparation | Yes |
| Day before | Time, parking, quiet arrival | Yes |
| During | "She's settled" or "we stopped" | Person sends |
| Pickup | Report and next date | AI drafts from your dictation |
| Next day | Check-in | Yes, except after a stopped groom, injury or complaint: a person calls. Replies go to a person |
| 2 weeks before next due | Rebooking | Yes, but it is marketing: only clients who agreed to marketing texts, opt-outs and deceased pets checked at sending, 10am-7pm Mon-Sat, no legal holidays |

## Templates

**Enquiry received**
> Thanks for asking about [Miso]. We groom cats on [Tue and Thu mornings], with no dogs in the room. A few questions first: [link]. [Dana] reads every cat request herself and will reply by [6 pm]. If [Miso] is unwell or hurt now, please call a vet first.

**Carrier prep, 7 days before**
> [Miso]'s visit is [Tue 9:30]. If you can, leave the carrier out and open this week with a familiar blanket inside, so it isn't a surprise on the day. If she seems unwell or hurt, call your vet first. If anything about her health has changed, or she has bitten anyone, since last time, reply here and [Dana] will call you.

Leaving the carrier open in the living space with comfortable bedding is advice from veterinary research on carriers (search summary of owner studies; the individual paper was not opened). Do not let AI add feeding, fasting or medication tips.

**Day before**
> See you tomorrow at [9:30]. Please keep [Miso] in her latched carrier until you're in the cat room. Text when you've parked and we'll open the door. If she's unwell or hurt, please call your vet instead and let us know. Any other change in her health, or any bite? Reply before you set off.

How to find those clients in your list: [quiet cat block](quiet-cat-block.md#find-the-cats-you-already-know-about).

**Dog client cross-sell** (marketing, so only to people with the right consent; see [texting rules](../../risks-and-compliance/tcpa-and-ai-calls-texts.md))
> Hi [Sam], it's [Biscuit]'s groomer at [SALON]. You told us you also have a cat. We now keep [Tuesday mornings] for cats only. Baths from $[95], nails $[25]. Want details? Reply CAT. Reply STOP to opt out.

**Rebooking** (marketing: opted-in clients only, and only where the record shows current vaccines and no bite or health flag; before confirming, ask about any change since last time)
> Hi [Sam], it's [SALON]. [Miso] was last in [8 weeks] ago. Regular visits help keep her coat from matting. [Tue 9:30] or [Thu 11:00]? Reply 1 or 2, with any change in her health, or any bite, since then. We'll confirm once we've read it. Reply STOP to opt out.

**Lapsed, over 6 months** (marketing: opted-in clients only)
> Hi [Sam], it's [SALON]. We haven't seen [Miso] since [March]. Would you like a quiet morning for her? Tell me about any change in health, or any bite, since then and [Dana] will send times. Reply STOP to opt out.

**Multi-cat household** (an offer, so marketing: opted-in clients only, and never inside an appointment reminder)
> [SALON]: [Miso] is due [Tue]. Would you like [Pepper] looked at on the same morning? Each cat has its own time, and the second is $[5] less. If [Pepper] is new to us, [Dana] will ask about health, age, vaccines and biting first. Reply STOP to opt out.

## After a stopped groom

This message carries the most risk of a lost client or an argument, so a person writes the facts and sends it. AI may only tidy.

```
Turn my notes into a text to the owner, under 450 characters.
Order: how the cat is now, what we finished, that we stopped and why in my
words, today's charge, next step.
Use only my facts. Do not name a condition or suggest medication. If I
wrote that they should see a vet, keep that sentence first and unchanged.
If my notes say the cat is hurt, panting or unwell, write no text: tell me to
get it to a vet now and phone the owner on the way.
NOTES: [dictate]
```

Example result:
> Miso is resting in her carrier and ready when you are. We finished her nails and two mats on her back. She'd had enough after that, so we stopped. Today is $40. I'd like to see her for a short visit in two weeks, or your vet can talk through other options. I'll explain at pickup.

If the cat is hurt or unwell, get it to a vet at once and phone the owner on the way. Do not text, and do not wait for a draft.

## Pickup report from a voice note

```
From my dictation, fill in: Done / Not done and why / How she coped (my
words) / Noticed / At home / Next visit in [N] weeks.
Under "Noticed", copy my description exactly and add "Not a diagnosis;
please ask your vet if it concerns you." Do not guess causes. If I mention a cut,
an injury or an unwell cat, write no report: tell me to phone the owner now, vet first.
```

"Flaky patch, left hip, size of a quarter" is right. "Possible ringworm" is not ([scope of practice](../pet-health-and-skin-detection/groomer-scope-of-practice.md)).

## Rebooking intervals to load

| Coat | Starting interval |
|---|---|
| Long hair, bath clients | 6 to 8 weeks |
| Short hair, bath and de-shed | 8 to 16 weeks |
| Nail trims | 4 to 6 weeks (unsourced estimate) |

The first two rows follow the ranges in [breed-specific content](../../ai-x-pet-marketing/personalized-pet-owner-messaging/breed-specific-content.md) and the [02 pricing file](../../../02-pet-grooming/cat-grooming/services-and-pricing.md). The groomer's own note overrides the table. A cat marked "do not rebook without a call" must be excluded from every automatic message, and so must a cat reported deceased ([suppression list](../../risks-and-compliance/deceased-pet-and-suppression-list.md)).

## Checks before anything goes out

- [ ] Right cat, right name, right sex. Mixed-up pets in one household are the commonest merge error to test for.
- [ ] Dog wording removed: "pup", "walk", "good boy".
- [ ] No promise about how the cat will feel.
- [ ] Replies reach a person, especially to the next-day check-in.

## How a groomer makes money with this

- Send the cross-sell to dog clients who said they have a cat and agreed to marketing texts. If 80 say yes and 8 book three visits at $122.50, that is $2,940 a year in revenue, about $1,080 left after a commission groomer with payroll cost, supplies and card fees (assumptions in [revenue-impact.md](revenue-impact.md)).
- Load a cat interval so opted-in clients get the rebooking text without anyone remembering.
- Send the carrier message a week ahead. Compare cancellations for the month before and after.
- Offer the second cat by name; most of the setup is already done.
