---
title: The "How Did You Hear About Us" Question
domain: marketing
type: marketing-analytics-attribution
angle: how-did-you-hear
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [fundamentals.md, attribution-models-and-limits.md, call-and-booking-attribution.md, kpi-dashboard.md, scripts-and-templates.md, ../referrals-word-of-mouth/tracking-referrals.md, ../booking-funnel/new-client-intake.md, ../market-research-segmentation/customer-surveys-and-interviews.md, ../marketing-automation-crm/data-hygiene-and-fields.md, ../partnerships-community-marketing/partner-types-and-prospecting.md]
sourcing: mixed
last_updated: 2026-12-24
---

# The "How Did You Hear About Us" Question

Self-reported attribution: asking every new client where they first heard of you. It is free, works for calls, walk-ins and bookings alike, and is the only method that sees word of mouth, vets, drive-by traffic and the van. For a grooming business it is the primary attribution system; software is the cross-check.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## Why it outperforms software for a local shop

Software records the final click. Clients remember the cause. In a published comparison of 620 conversions, software attributed 78% to web search while 85% of self-reported mentions named social, podcasts, word of mouth or communities ([Refine Labs](https://www.refinelabs.com/blog/attribution-mirage)). That is B2B data from one firm, so only the pattern transfers: tools over-credit search, people credit what prompted the search.

## Wording

Ask about the first moment, not the booking step.

| Use | Avoid | Why |
|---|---|---|
| "How did you **first** hear about us?" | "How did you find us?" | "Find" invites "Google", which is the step, not the cause |
| "Who can we thank for sending you?" (when a referral is likely) | "Were you referred?" | Yes/no loses the name |
| "What made you pick us today?" (optional second question) | "Why us?" | Captures the trigger: reviews, price, distance, a specific service |

The follow-up that makes the data useful is one more beat: when the answer is "Google", ask **"Were you searching for a groomer, or looking us up by name?"** A name search means something else introduced them. Then: "What made you look us up?"

## The answer list

Keep it to about ten options plus a detail box. Too many options and people stop reading; too few and "Other" swallows the data.

| # | Option shown to client | Detail to capture | Maps to channel |
|---|---|---|---|
| 1 | Friend, family or neighbor | Name of referrer | Referral |
| 2 | Vet, trainer, daycare, pet store or shelter | Which one | Partner |
| 3 | Google search or Google Maps | Searching for a groomer or for us by name | Google organic / GBP (or Google Ads if tracked) |
| 4 | Drove or walked by / saw the sign | | Location and signage |
| 5 | Saw the grooming van | Where | Vehicle (mobile) |
| 6 | Facebook or Instagram | Post, ad, or local group | Social |
| 7 | Nextdoor or neighborhood group | | Community |
| 8 | Yelp | | Directory |
| 9 | Postcard, flyer or door hanger | Offer code if any | Print |
| 10 | Event, rescue or community sponsorship | Which | Community |
| 11 | Other | Free text | Review monthly |

Rules:

- **Single choice for first-hear.** One answer per client keeps the monthly table adding up. The detail box holds nuance.
- **Same list everywhere**: online form, paper card, phone script, booking software. Identical spelling, so the spreadsheet can count it.
- **Prune quarterly.** If "Other" exceeds about 10% (unsourced target), read the free text and add the missing option. Remove options with zero answers for two quarters.
- **Staff must not guess.** A blank is better than an assumed "Google".

## Where and when to ask

| Moment | How | Capture rate to expect |
|---|---|---|
| Online booking, new-client intake | Required dropdown + optional detail | Near 100% when the field is required. Not every tool allows it: Square's booking fields are always optional ([Square](https://squareup.com/help/us/en/article/8271-collect-customer-profile-fields-in-online-booking)) |
| Phone booking | Last question before confirming the appointment | High if scripted; falls when the desk is busy (unsourced) |
| First check-in | Fallback: "I don't have down how you first heard about us" | Catches blanks |
| Text or DM | Second message, after answering their question | Moderate |

Ask at booking, not after the groom. Memory fades, and people who never show are still data about which channels bring flaky leads.

Do not ask existing clients on every visit. Ask once; backfill blanks at their next appointment.

## Dropdown or free text?

- **Dropdown**: easy to count, slightly biased toward the first options and toward "Google".
- **Free text**: richer ("my neighbor Carla with the two doodles"), harder to count, and people answer in two words.
- **Best for a small shop**: dropdown plus one optional detail box. On the phone, staff hear free speech and choose the category.

If you ever want an unbiased read, run free text only for one month and compare the mix with the dropdown months.

## Known biases and how to offset them

| Bias | What happens | Offset |
|---|---|---|
| Last-step answer | "Google" when a friend told them | The name-or-category follow-up |
| Memory | "I don't remember" | Ask at booking; accept "Unknown" |
| Familiar-channel bias | People name well-known channels over the real one | Cross-check with tracked data ([attribution-models-and-limits.md](attribution-models-and-limits.md)) |
| Order effect | First dropdown options chosen more | Put referral first deliberately only if you accept the tilt, or alphabetize |
| Staff shortcut | Front desk picks the top option to save time | Review source mix by staff member; a mix that differs sharply is a training issue |
| Multiple causes | Saw the van, then a friend confirmed | First-hear is single choice; note the second in detail |

## Coding answers

Decide once and write it on the lead log's first row:

- "Google" + searched by name + no other memory → **Google (brand)**. Report separately from category search.
- "Google" + searched "groomer near me" → **Google (search/maps)**.
- "Facebook" + in a neighborhood group where someone recommended you → **Referral**, detail "FB group".
- "My vet" → **Partner**, with the clinic name. Tell the clinic; it sustains the relationship ([partner-types-and-prospecting.md](../partnerships-community-marketing/partner-types-and-prospecting.md)).
- Named referrer → trigger the referral thank-you ([tracking-referrals.md](../referrals-word-of-mouth/tracking-referrals.md)).

## Using the answers beyond the dashboard

- Thank referrers within a week, by name.
- A cluster of "drove by" answers justifies better signage; a cluster from one vet justifies a thank-you call or card. Give a vet or clinic staff no food, gifts or money for referrals.
- "What made you pick us" answers are raw material for ad and website copy ([voice-of-customer-copy](../copywriting-persuasion/voice-of-customer-copy.md)).

## How a groomer makes money with this

- Make the question required on new-client intake today; this one field turns every future new client into a data point at zero cost.
- Add the name-or-category follow-up for "Google" answers to stop crediting Google for clients your referrers and your van produced.
- Review the "Other" text and source mix by staff member monthly so the data stays trustworthy enough to move budget on.
- Use named referrers and partners from the detail box to send thank-yous the same week. For a vet clinic, send a card or a call only: no food, gifts or money.
