---
title: Channel-by-channel prompts — website, GBP, ads, email, texts, flyers, menus
domain: ai
type: generative-copywriting
angle: channel-by-channel-prompts
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [_overview.md, brand-voice-setup.md, copy-frameworks-with-ai.md, editing-ai-copy-to-sound-human.md, ../../prompt-library/_overview.md, ../../risks-and-compliance/tcpa-and-ai-calls-texts.md, ../ai-paid-ads/ai-ad-creative.md, ../ai-for-local-seo/_overview.md, ../../../01-marketing/website-conversion-optimization/homepage-anatomy.md, ../../../03-pet-marketing/google-business-profile-local-seo/photos-and-posts.md, ../../../03-pet-marketing/reminders-email-sms-winback/rebook-nudge-templates.md, ../../../03-pet-marketing/price-increases-and-communication/announcement-templates.md, ../../../02-pet-grooming/service-menu/menu-architecture.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Channel-by-channel prompts

Every prompt here assumes your voice card and facts sheet are loaded ([brand-voice-setup.md](brand-voice-setup.md)). If they are not, paste the short version first. Replace the bracketed parts. This file holds the copywriting prompts only; the wider collection is in [prompt-library](../../prompt-library/_overview.md).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## Limits to design for

| Channel | Limit that matters | Source |
|---|---|---|
| Text (SMS) | 160 characters in one segment with plain characters; one emoji switches the encoding and drops the limit to 70; long messages split into 153-character or 67-character segments and you are billed per segment | [Twilio](https://www.twilio.com/docs/glossary/what-sms-character-limit) |
| GBP post | 1,500 characters maximum; only the opening shows before "more", so the offer and town go in the first 80-100 characters. Guides differ on the exact cutoff and Google does not publish one | [Search Engine Journal](https://www.searchenginejournal.com/google-my-business-changes-post-limit-to-1500-characters/272013/), [Whitespark](https://whitespark.ca/google-business-profile-guide/google-posts/) |
| Google responsive search ad | Headlines up to 30 characters, descriptions up to 90, up to 15 headlines and 4 descriptions per ad | [Google Ads Help](https://support.google.com/google-ads/answer/7684791) |
| Meta (Facebook / Instagram) ad | Primary text is recommended at about 125 characters before truncation; headline guidance varies between 27 and 40 characters by source | [Jon Loomer](https://www.jonloomer.com/qvt/recommended-ad-copy-length/), [Metadata help](https://help.metadata.io/portal/articles/what-are-the-limitations-for-ad-text) |
| Email subject | Studies disagree on ideal length (one found 9-13 words opened best, others recommend 36-50 characters). Write it to make sense when cut off at about 35 characters on a phone (unsourced estimate) | [BuzzStream](https://www.buzzstream.com/blog/email-subject-line-length/) |

Models miscount characters. Always ask for the count, then check it yourself in the tool you paste into.

## 1. Texts (highest return per minute)

A text that offers a slot, an add-on or a rebooking is marketing. Send it only to clients with a written opt-in, with your business name and "Reply STOP to opt out", 10am-7pm Monday to Saturday, never on a legal holiday. Check your opt-out list right before sending, and skip anyone who has since opted out and any pet marked deceased or with lapsed vaccines or a new bite or health flag (a person handles those) ([suppression list](../../risks-and-compliance/deceased-pet-and-suppression-list.md)). Full rules in [tcpa-and-ai-calls-texts.md](../../risks-and-compliance/tcpa-and-ai-calls-texts.md).

```text
Write 3 versions of a text to a client whose dog is overdue for grooming.
Use the placeholders {first_name} and {dog}; I will fill them in myself.
Breed: [BREED]. Last groom: [N] weeks ago.
Recommended cycle: [N] weeks. Two open slots: [SLOT 1], [SLOT 2].
Rules: under 200 characters including the business name, no emoji, no
exclamation marks, no discount, asks "Any health change or bite since?",
then "Reply STOP to opt out". The limit includes that line.
Give the character count for each.
```

Typical good output, once filled in: "Hi Dana, it's Jen at Maple Street Grooming. Biscuit is 3 weeks past his usual 6. Thu 2:30 or Sat 11:00? Any health change or bite since? Reply STOP to opt out" (158 characters).

Other texts worth generating with the same rule block: day-before reminder, "ready for pick-up", waitlist slot opened, rain-day fill-in for mobile, add-on offer the day before the appointment, thank-you plus rebook after a first visit. Keep the reminder and the pick-up text free of any offer; the add-on offer is its own marketing text. The reminder is a good place to ask: "Any change in health, or any bite, since last time?" Ready-made human-written versions are in [rebook-nudge-templates.md](../../../03-pet-marketing/reminders-email-sms-winback/rebook-nudge-templates.md); use AI to adapt them to your voice.

## 2. Emails

Before sending, remove anyone who has unsubscribed, any pet marked deceased and any open complaint. In Canada, email needs consent too ([rules](../../../01-marketing/legal-compliance/canada-casl.md)).

```text
Write a [welcome / win-back / price-increase / seasonal] email.
Goal: one action only: [BOOK LINK / REPLY / READ POLICY].
Audience: [who, e.g. clients not seen in 90+ days, 140 people].
Facts to include: [3 bullets from the facts sheet].
Format: 5 subject lines (under 45 characters, no ALL CAPS, no "!"),
one preview line, body under 120 words, one link, sign off with my first name.
Do not write a footer, postal address or unsubscribe line. My email
platform's locked template adds them.
If it invites a booking, add before the link: "Any change in your dog's health,
or any bite, since last time? Reply and tell us first."
Open with the reason I am writing, not a greeting about hoping they are well.
```

For a price increase, send it 30 to 60 days before the start date and add: "State the new price, that it applies to visits on or after [DATE], and one plain reason that is true: [REASON]. No apology, no more than one sentence of justification." Auto-renewing memberships have their own notice rules ([membership law](../../../03-pet-marketing/memberships-and-subscriptions/legal-and-cancellation.md)). Wording options and timing are in [announcement-templates.md](../../../03-pet-marketing/price-increases-and-communication/announcement-templates.md).

## 3. Google Business Profile posts

```text
Write 4 GBP posts for the next 4 weeks. Each 150-300 characters.
The first 80 characters must contain the service and [TOWN/NEIGHBORHOOD].
Topics: (1) [seasonal service], (2) an open-slot notice for [DAY] that says "New dogs: a few questions first",
(3) a short answer to a question clients ask: [QUESTION],
(4) [add-on] with its price.
Each ends with one call to action matching a GBP button: Book, Call or Learn more.
No hashtags, no emoji, no phone number in the text.
Then list what photo should go with each post (a real photo I will take, posted only with the owner's written yes).
```

Posts support real photos better than stock or generated images; see [photos-and-posts.md](../../../03-pet-marketing/google-business-profile-local-seo/photos-and-posts.md).

## 4. Website pages

Ask for one section at a time. A whole-page request produces filler.

```text
Write the hero section for my homepage.
Give 5 headline options under 9 words that state what we do and where,
a sub-headline under 20 words that states who it is for and the main proof
([RATING] from [N] Google reviews as of [DATE], only if in the facts sheet),
and button text under 4 words.
No "welcome", no "we are passionate", no question headlines.
```

```text
Write the service page section for [SERVICE].
Structure: what is included (bullets), who it is for (breeds/coat types),
how long it takes, price or "from" price, what could change the price
(matting, size, behavior), how often to book, one client quote [PASTE REAL REVIEW, used with permission],
button text. 180-250 words, 6th-grade reading level.
```

The reading-level instruction is worth keeping: in Unbounce's 2024 benchmark of 41,000 landing pages, pages written at a 5th-7th grade level converted at 11.1% against 5.3% for professional-level writing ([PR Newswire summary](https://prnewswire.com/news-releases/unbounces-2024-conversion-benchmark-report-proves-that-attention-spans-are-declining-and-so-are-conversion-rates-302239407.html)). That is a correlation from a landing-page vendor, not proof for a grooming site. Page structure is covered in [homepage-anatomy.md](../../../01-marketing/website-conversion-optimization/homepage-anatomy.md); do not mass-produce near-identical town pages (see [ai-for-local-seo](../ai-for-local-seo/_overview.md)).

## 5. Google Search ads

```text
Write assets for one responsive search ad for [SERVICE] in [CITY].
15 headlines, each 30 characters or fewer: 4 with the service + city,
3 with a concrete benefit, 3 with proof from the facts sheet,
3 with a call to action, 2 with the offer.
4 descriptions, each 90 characters or fewer, each able to stand alone.
Show the character count beside every line. No "best", "#1" or "guaranteed".
```

Note that Google may also generate its own text for your ads ("text customization", formerly automatically created assets) and, per Google, campaigns using it were scheduled to be upgraded into AI Max from September 2026 ([Google Ads Help](https://support.google.com/google-ads/answer/11259373)). Check what Google is writing on your behalf; settings and guardrails are in [ai-ad-creative.md](../ai-paid-ads/ai-ad-creative.md).

## 6. Meta ads

```text
Write 3 Facebook/Instagram ad variations for [OFFER] aimed at dog owners
within [N] miles of [TOWN]. Each: primary text under 125 characters,
headline under 35 characters, description under 30.
Variation A leads with the problem, B with the offer, C with a client quote
[PASTE REAL REVIEW, first name only, used with permission].
```

A client's pet photo in a paid ad needs a separate written yes, beyond the one for ordinary posts.

## 7. Service menu descriptions

```text
Here is my menu with prices: [PASTE].
For each service and add-on write: a name under 4 words that says what it is,
one line (max 14 words) on what the dog and owner get, and the price as given.
Do not rename services with cute names. Do not change any price.
Then suggest which 3 add-ons to print beside which base services, and why.
```

Example output line: "De-shed treatment, $20. Blow-out and undercoat rake. Lifts out loose undercoat before it lands on your couch." Structure and tiering advice lives in [menu-architecture.md](../../../02-pet-grooming/service-menu/menu-architecture.md).

## 8. Flyers, door hangers and counter signs

```text
Write copy for a [half-page flyer / door hanger / counter sign].
Seen from [distance] for about [N] seconds.
One headline of 6 words or fewer, one line of support, the offer with its
end date, one way to respond ([QR to booking page / phone]).
Maximum 35 words in total. Give 3 options.
```

Print is where invented details are most expensive, because you cannot edit 500 flyers. Check the phone number, the end date and the price twice.

## 9. Nextdoor and local Facebook groups

```text
Write a friendly post that is clear this is my own business. I am [NAME], I [groom dogs
from my home on / run the salon on] [NEIGHBORHOOD, not the street]. Mention one true local
detail: [DETAIL]. Say what I have open: [SLOTS], and that new dogs answer a few questions first. 60-90 words, first person,
no offer language, no emoji, no hashtags.
```

Read the group's rules on business posts first; many allow them only on set days.

## 10. Follow-up prompts that fix a draft

| Problem | Follow-up |
|---|---|
| Too long | "Cut by 40%. Keep the price, the date, the call to action, the health and bite question, the business name and the STOP line (in email, the postal address and unsubscribe link)." |
| Too salesy | "Rewrite as if texting a client you have known for 3 years. Keep the health and bite question, the business name and the STOP line." |
| Generic | "Replace every sentence that could appear on any groomer's site with a fact from the facts sheet, or delete it. Never delete the health and bite question, business name, STOP line, postal address or unsubscribe link." |
| Wrong reading level | "Rewrite at a 6th-grade level. No sentence over 14 words." |
| Need variety | "Give 5 more options, each with a different first word." |

## How a groomer makes money with this

- Start with section 1. An overdue-client text to 60 opted-in clients that brings back 6 dogs at $75 is $450 of revenue (about $195 kept in a commission salon) for about 15 minutes of work (unsourced estimate of a 10% response). That needs open slots, and some would have rebooked anyway: if half would, about $97 is extra.
- Use section 7 on your menu this month. Add-ons with a clear one-line benefit and a visible price sell at check-in without a staff pitch.
- Batch section 3 once a month: 4 GBP posts in 20 minutes keeps the profile active for searchers comparing you with the shop that last posted in March.
- Keep a file of the outputs you actually sent. Next month, paste the best three back in as examples; the drafts improve each cycle.
