---
title: Image and design prompts for grooming marketing graphics
domain: ai
type: generative-images-and-design
angle: prompts-and-templates
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [_overview.md, tool-comparison.md, brand-kit-and-consistency.md, print-and-signage.md, playbook.md, licensing-and-authenticity.md, ../../prompt-library/image-and-video-prompts.md, ../generative-copywriting/channel-by-channel-prompts.md, ../../ai-x-pet-marketing/ai-pet-photo-and-video-content/prompts-and-templates.md, ../../../03-pet-marketing/seasonal-and-holiday-campaigns/annual-calendar.md, ../../../03-pet-marketing/grooming-offers/, ../../../06-skills/design-and-brand/canva--create-flyer.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Image and design prompts

The master collection is [prompt-library/image-and-video-prompts.md](../../prompt-library/image-and-video-prompts.md) (IMG-01 to IMG-16), which covers shot lists, Reel scripts, a seasonal background, a mascot, template frames and a print brief. Pet-photo prompts are in [ai-pet-photo-and-video-content/prompts-and-templates.md](../../ai-x-pet-marketing/ai-pet-photo-and-video-content/prompts-and-templates.md). This file adds what those do not: how an image prompt is built, a reusable style block, and design-specific prompts for layout, menus, signage, QA and iteration. All prompts are written from model knowledge and tested logic, not from a vendor guide; results vary by tool and version.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## Anatomy of an image prompt

Image generators respond to description, not persuasion. Seven slots, in this order:

| Slot | Example | Common mistake |
|---|---|---|
| 1. Use | "Background for a 4x6 postcard" | Not saying what it is for, so composition is wrong |
| 2. Subject | "Autumn leaves and two small pumpkins" | Asking for a dog when you should use a real one |
| 3. Style | "Flat vector illustration, thick rounded outlines" | "Make it nice" |
| 4. Palette | "Only #1F6F78, #F4A259, #FFF8F0, #2B2B2B" | Color names instead of hex |
| 5. Composition | "All detail in the bottom third; top two-thirds empty for text" | No room left for the headline |
| 6. Format | "Portrait 4:5" | Square by default, then cropped badly |
| 7. Exclusions | "No text, no letters, no logos, no animals, no people" | Letting the model draw words |

## Your style block (write once, paste every time)

Fill this in after [brand-kit-and-consistency.md](brand-kit-and-consistency.md) and save it in your notes app:

```
STYLE BLOCK — [Business name]
Flat vector illustration with thick rounded outlines and soft shapes.
Palette strictly limited to [#primary], [#accent], [#background] and
[#dark]. No gradients, no shadows, no photorealism. Friendly, clean,
uncluttered. No text, letters, numbers, logos or watermarks anywhere.
No people. No animals unless I ask for our mascot.
```

Every prompt below ends with `[STYLE BLOCK]`: paste yours there.

## Graphics prompts (image generator)

**GD-01 Offer-card background**

```
Background for a social post, portrait 4:5. Subject: [spring flowers /
snowflakes / beach scene / plain abstract shapes] concentrated along the
bottom edge and right edge only. The centre and top-left must be empty
flat [#background] so I can add a headline and a price. [STYLE BLOCK]
```

**GD-02 Service icon set**

```
A set of 8 simple matching icons on a plain [#background] grid, 4 by 2,
equal size and spacing: bath tub, scissors, nail clipper, toothbrush,
blow dryer, bow, paw with sparkle, ear. Single colour [#primary],
identical line weight. [STYLE BLOCK]
```

Crop them apart in Canva. If one icon is off-style, ask: "Regenerate only icon 5 to match the others."

**GD-03 Mascot from your real shop dog** (upload a photo)

```
Turn the dog in this photo into a simple cartoon mascot. Keep the real
dog's breed, coat colour, markings and ear shape so clients recognise
[name]. Standing, facing three-quarters left, happy, mouth closed.
Plain [#background]. It must look clearly drawn, not like a photograph.
[STYLE BLOCK, but allow this one animal]
```

Follow-ups in the same chat: "Same mascot, same style, now holding a comb" / "wearing a Santa hat" / "waving". Save the first good one as your reference image and re-upload it for every later session; generators drift.

**GD-04 Story template frame**

```
A frame for an Instagram story, 9:16. Solid [#primary] band across the
top 15% and bottom 15%. Middle 70% left as a plain [#background]
rectangle with rounded corners where I will place a photo. Small paw
motif in the corners only. [STYLE BLOCK]
```

Simple frames like this are often faster to build from shapes in Canva. Use the generator only when you want illustration in the frame.

**GD-05 Logo concepts (ideas only)**

```
Six different logo concepts on one white sheet, 3 by 2, for a dog
grooming business called "[NAME]". Each: one simple icon plus the name.
Two colours maximum: [#primary] and [#dark]. Must work at 1 inch wide
and in one colour. Flat, no gradients, no fine detail, no mock-ups, no
realistic dogs. Vary the idea: one lettermark, one dog silhouette, one
scissors-based, one abstract, one badge, one wordmark only.
```

Then take the best to a designer for a vector redraw. Why: [licensing-and-authenticity.md](licensing-and-authenticity.md). Spelling of the name in generated logos is unreliable; judge the idea, not the lettering.

**GD-06 Van or storefront mockup** (upload a side photo)

```
Using this photo of my [white Ford Transit van / shopfront], show a
mock-up of [a partial wrap on the side panel / a window graphic]. Put
the business name "[NAME]" large, "[Mobile dog grooming]" under it, and
"[phone]" near the rear. Colours [#primary] and [#accent] on white.
Leave the windows and door handles clear. Keep the vehicle exactly as
photographed. This is a concept sketch for a sign shop.
```

Verify every digit of the phone number in the result. Expect errors.

## Layout prompts (chat assistant, then build in Canva)

**GD-07 Design brief before you open Canva**

```
I need a [door hanger 4.25x11 / EDDM postcard 6.5x9 / A-frame sign
24x36] for my dog grooming business. Goal: [new clients on Maple St /
fill Tuesdays / announce nail-trim walk-ins]. Offer: [$15 off first
groom, expires March 31]. Audience: [description].
Give me a layout brief: (1) the one thing a person should understand in
2 seconds, (2) text for each zone, top to bottom, with a maximum word
count per zone, (3) which single photo to use and how to crop it,
(4) where the QR code and phone go, (5) what to leave out.
Total words on the piece must be under [40].
```

**GD-08 Price menu hierarchy**

```
Here is my service list with prices: [paste]. Design a one-page counter
menu layout as a table of sections. Order the full-groom packages
good / better / best with the middle one visually emphasised. Put
add-ons ([list]) in a separate box titled "Make it a spa day" with
prices. Give each service a description of 8 words or fewer. Tell me
which 3 items to make largest. Do not change any price.
```

Menu strategy: [menu-architecture.md](../../../02-pet-grooming/service-menu/menu-architecture.md). Check every price against your real list afterward; assistants transpose numbers.

**GD-09 One design, five sizes**

```
I have one offer graphic (attached). List exactly what to change when I
resize it to: Instagram feed 4:5, story 9:16, Facebook event cover,
Google Business Profile post, and a 4x6 counter card. For each: what
moves, what gets cut, minimum text size, and whether the QR code stays.
```

## QA and iteration prompts

**GD-10 Critique before posting** (upload the draft)

```
Critique this graphic as a pet owner scrolling on a phone would see it.
In order: (1) what do you understand in 2 seconds? (2) what is the
offer and how do I book? (3) anything hard to read at phone size?
(4) anything that looks AI-generated, distorted or off-brand?
(5) any spelling error, in the image art as well as the text?
List the 3 changes that matter most. Do not redesign it.
```

**GD-11 Fix one thing without changing the rest**

```
Keep this image exactly as it is. Change only: [make the pumpkins
#F4A259 / remove the bone in the top-left / extend the empty area at
the top by 20%]. Do not alter anything else.
```

If the tool keeps changing other parts, stop iterating and do the fix in Canva (recolor, crop, erase). Three failed attempts is the limit.

**GD-12 Variants for a test**

```
Give me 3 headline-and-layout variants of this door hanger for a split
test. Keep the offer, photo and QR position identical. Change only the
headline angle: (A) neighbour proof (street or area only, never a client's name), (B) convenience, (C) dog's
comfort. Max 7 words each.
```

Use a different QR tag for each variant so the result is measurable ([revenue-impact.md](revenue-impact.md)).

## Seasonal starter list

Subjects that work as GD-01 backgrounds without needing a dog. Campaign timing: [annual-calendar.md](../../../03-pet-marketing/seasonal-and-holiday-campaigns/annual-calendar.md).

| Month | Background subject | Typical offer |
|---|---|---|
| Jan | Snowflakes, mittens | Winter paw-care add-on |
| Feb | Hearts, bows | Valentine bandana, photo spot |
| Mar-Apr | Flowers, rain boots, eggs | Spring de-shed |
| May-Jun | Sun, sprinklers, graduation caps | Summer cut booking push |
| Jul | Stars, fireworks shapes (no flags of specific brands) | Pre-holiday bath |
| Aug-Sep | Leaves, backpacks | Back-to-routine standing appointments |
| Oct | Pumpkins, bats | Costume photo day |
| Nov-Dec | Pine, lights, gift boxes | Holiday booking deadline, gift cards |

## What not to prompt

- A dog "after grooming" to stand in for your work.
- Named characters, teams, brands or artists.
- Any words you need spelled right. Add text in Canva.
- A client's dog without the owner's written yes. Paid ads need a separate yes.

## How a groomer makes money with this

- **Save the style block and GD-01 today.** That pair produces every seasonal offer graphic for the year in about five minutes each.
- **Run GD-10 on every piece before it posts or prints.** It catches the unreadable phone number and the missing call to action, which are the errors that cost bookings.
- **Use GD-07 before any printed piece** to force one offer, one deadline, one action.
- **Use GD-12 with tagged QR codes** when printing 500+ pieces, so the next run uses the winner.
- **Keep one mascot reference image** and reuse it; a recognizable shop character on cards, stickers and bandana tags is cheap brand memory.
