---
title: The 75-minute weekly batch - from phone photos to a scheduled week
domain: ai
type: ai-social-media-management
angle: batch-production-workflow
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: cost
related: [_overview.md, content-calendar-system.md, prompts-and-templates.md, scheduler-ai-features.md, mistakes-and-failure-modes.md, ../../no-code-workflows/social-content-pipeline.md, ../../ai-x-pet-marketing/ai-pet-photo-and-video-content/before-after-capture-system.md, ../ai-short-video/_overview.md, ../../../03-pet-marketing/social-media-content/consent-and-photo-releases.md, ../../../03-pet-marketing/social-media-content/before-after-content.md, ../../../02-pet-grooming/capacity-scheduling/_overview.md]
sourcing: mixed
last_updated: 2026-12-24
---

# The 75-minute weekly batch

Batching means doing all of one kind of work in one sitting: all photos during the grooming day, all captions in one AI session, all scheduling in one go. It is the difference between social media costing 75 minutes a week and costing 20 interruptions a day.

This is the manual version, which is where everyone should start. The automated version (form, Zapier, drafts appearing on their own) is in [no-code-workflows: social content pipeline](../../no-code-workflows/social-content-pipeline.md). Automate only after you have run this by hand for a month and know what good output looks like.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## The time budget

| Stage | When | Minutes per week | Who |
|---|---|---|---|
| 1. Capture | During grooms, all week | 15 (about 1 minute x 15 dogs) | Every groomer |
| 2. Select and note | Friday, end of day | 10 | Owner or lead |
| 3. Caption session with AI | Friday or Sunday | 20 | Owner |
| 4. Review and fix | Same sitting | 10 | Owner |
| 5. Schedule | Same sitting | 10 | Owner |
| 6. Reply check | Hourly glance, or between dogs if solo | (15 a day, counted under [community-management.md](community-management.md)) | Front desk or owner |
| **Total production** | | **65-75** | |

Compare with posting ad hoc: 4 posts x 25 minutes of finding a photo, staring at a blank caption, and posting = 100 minutes. Add the lost time from stopping and starting and it is nearer 2.5 hours (unsourced estimate). The batch saves about an hour a week and, more importantly, makes the posts actually happen.

## Stage 1: capture (during the day)

The AI cannot fix a missing "before" photo. Capture is a grooming-floor habit, not a marketing task. Full method in [before-after capture system](../../ai-x-pet-marketing/ai-pet-photo-and-video-content/before-after-capture-system.md). The minimum:

- Same spot, same background, same angle for before and after. A strip of tape on the floor marks where the phone stands.
- Before photo at check-in, before the dog is wet. After photo on the table, before the bandana if the cut is the point.
- One 5-second clip of the finished dog turning or shaking. That clip is a Reel or story later.
- **A 10-second voice note or three typed facts** per dog you intend to post: name, breed, what was hard or interesting. Example: "Biscuit, cavapoo, 10 weeks since last groom, pelted behind ears, saved the body at half inch." This is the raw material that makes an AI caption specific instead of generic.
- A shared album per week ("2027-W02") that every groomer's phone adds to.

Consent: only shoot for posting if the client ticked the photo box at intake. Paid ads need a separate yes. Mark non-consent dogs on the appointment so nobody posts them by accident. See [consent and photo releases](../../../03-pet-marketing/social-media-content/consent-and-photo-releases.md).

## Stage 2: select and note (10 minutes)

Open the week's album. Pick:

- 1 transformation (the most dramatic honest one)
- 1 spotlight (a regular whose owner shares things)
- 2-3 extras for stories
- 1 clip

Rename or star them. Type each dog's three facts into the calendar sheet's Angle column ([content-calendar-system.md](content-calendar-system.md)). If a groomer left a voice note, any chat assistant with voice input or the phone's built-in dictation will turn it into text.

Selection rules that protect you:

| Rule | Why |
|---|---|
| No visible skin problems, wounds or parasites | Owners feel exposed; commenters diagnose |
| No severe matting "before" without the owner's explicit OK | It reads as shaming the client |
| No muzzles, restraints or a visibly distressed dog | Taken out of context in a screenshot |
| No other client's dog or a staff member's face in the background without consent | Same consent rule applies |
| The after photo must be the real result | Do not use AI to "improve" the groom; see [mistakes-and-failure-modes.md](mistakes-and-failure-modes.md) |

## Stage 3: the caption session (20 minutes)

One chat, one sitting, the whole week. Using a general assistant (ChatGPT, Claude, Gemini; see [tools-landscape: general assistants](../../tools-landscape/general-assistants.md)) rather than a scheduler's built-in writer gives better results because you can paste your voice card and fact sheet. A saved project or custom assistant that already holds both removes the pasting.

Order of work:

1. Paste the voice card and fact sheet (or open the saved project).
2. Paste this week's rows from the calendar: slot, angle, the three facts.
3. Upload the photos if your assistant accepts images. A vision-capable model can describe coat, colour and expression, which improves the caption. Tell it not to guess breed, age or health from the photo.
4. Ask for the week using the batch caption prompt in [prompts-and-templates.md](prompts-and-templates.md). It returns, per post: a first line, the caption, a call to action, alt text, and a shortened Google Business Profile version.
5. Ask for two alternative first lines for the transformation post. The first line decides whether anyone reads the rest.

Platform variants in the same pass:

| Platform | Variant |
|---|---|
| Instagram | Full caption, 3-5 local and breed hashtags at the end |
| Facebook | Same caption, no hashtags, booking phone number written out |
| Google Business Profile | 2-3 sentences, service and neighbourhood named once, a Book or Call button |
| Nextdoor | Rewrite as a neighbour would talk: no hashtags, no emoji strings, what and where. Limits in [local-facebook-groups-and-nextdoor.md](local-facebook-groups-and-nextdoor.md) |
| TikTok / Reels | An on-screen text hook of 7 words or fewer and a one-line caption; editing lives in [ai-short-video](../ai-short-video/_overview.md) |

## Stage 4: review (10 minutes) - the quality gate

Every caption is read by a human before it is scheduled. Checklist:

- [ ] Right dog name, right breed, right pronoun. This is the most common AI error and the most embarrassing.
- [ ] Every fact (price, hours, lead time, policy) matches the fact sheet.
- [ ] No health claims: "cured", "treats", "hypoallergenic", "vet recommended". A groomer describes what was done, not a medical outcome.
- [ ] No comment on the owner's care of the dog.
- [ ] Reads like you. Cut the tells: openers such as "Meet Biscuit!" on every post, strings of emoji, three adjectives in a row, a closing question nobody will answer. More in [generative-copywriting](../generative-copywriting/_overview.md).
- [ ] One call to action, and it works (link live, number right).
- [ ] Consent column says Y.
- [ ] If any image was AI-generated or heavily AI-altered and looks realistic, it is labelled. Meta announced on Dec 2, 2026 that unlabeled realistic AI content loses eligibility for recommendations ([TechCrunch](https://techcrunch.com/2026/12/02/instagram-cracks-down-on-undisclosed-realistic-ai-generated-content/)). Real photos of real grooms avoid the issue entirely.

Expect to edit about one caption in three (unsourced estimate). If you are rewriting most of them, the voice card is the problem, not the model.

## Stage 5: schedule (10 minutes)

- Free route: Meta Business Suite planner for Facebook and Instagram, Google Business Profile posted by hand, Nextdoor by hand.
- Paid route: one scheduler for everything it supports. Comparison in [scheduler-ai-features.md](scheduler-ai-features.md).
- Times: post when your clients are on their phones, typically early morning, lunch, and 7-9 pm local (unsourced estimate). Use the scheduler's own best-time suggestion once you have a month of data; Buffer's 2026 engagement report treats timing as secondary to the content itself ([Buffer](https://buffer.com/resources/state-of-social-media-engagement-2026/)).
- Leave the Monday openings post unscheduled. It is written Monday morning from the real calendar; a scheduled "two spots left!" that is no longer true is worse than no post.
- Mark rows Scheduled in the sheet.

## Batch monthly, not just weekly

Once a month add 30 minutes:

- Plan next month's Trust, offer and seasonal rows ([content-calendar-system.md](content-calendar-system.md)).
- Write all four Trust posts at once. They do not depend on this week's photos, so they can be scheduled a month ahead.
- Run the monthly review prompt on the Result column.

Trust posts batched monthly plus transformations batched weekly cuts the weekly session to about 50 minutes.

## Worked example: what the hour is worth

Solo mobile groomer, $110 per groom, 6 dogs a day, about 75 minutes per stop including driving (assumptions; see [02-pet-grooming capacity](../../../02-pet-grooming/capacity-scheduling/_overview.md)).

| | Ad hoc posting | Weekly batch with AI |
|---|---|---|
| Time per week | ~2.5 hours, scattered | ~1.25 hours, one sitting |
| Posts actually published | 1-2 (the rest never happen) | 4 + daily stories |
| Time freed per month | - | ~5 hours |
| If 2 of those hours become grooms | - | 1 extra dog = $110 a month, about $94 after fuel and supplies |
| Tool cost | $0 | $0-$30 a month (assistant subscription optional) |

Scattered minutes do not turn into paid grooms one-for-one. The more reliable gain is that the posting happens at all, without it eating evenings.

## How a groomer makes money with this

- Start capture tomorrow: tape mark, before and after, three facts per dog. No tool needed, and nothing later works without it.
- Block one fixed 75-minute slot a week in the appointment book, the same way you would block a dog. If it is not on the calendar it will be skipped by week three.
- Pay a bather or receptionist an extra 30 minutes a week to do Stages 1-2 and you keep only the 40-minute caption, review and schedule pass. At $18 an hour that is about $40 a month to hand off the part that does not need the owner.
- Never skip Stage 4. One wrong-dog or wrong-price post costs more goodwill than a month of posts earns.
- After a month of manual batches, move to the automated pipeline in [no-code-workflows](../../no-code-workflows/social-content-pipeline.md) only if the caption step is still the bottleneck.
