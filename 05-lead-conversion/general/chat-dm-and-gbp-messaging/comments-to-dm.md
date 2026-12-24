---
title: Turning public comments into DMs and bookings
domain: lead-conversion
layer: general
type: chat-dm-and-gbp-messaging
angle: comments-to-dm
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [./instagram-and-facebook-dm.md, ./fundamentals.md, ./templates.md, ./mistakes.md, ./marketplace-and-directory-messages.md, ../lead-sources-and-intent/intent-ladder.md, ../calling-texting-compliance/tcpa-and-consent.md, ../conversion-automation-and-ai/human-handoff-rules.md, ../lead-tracking-crm-pipeline/minimum-viable-tracker.md]
builds_on: []
sourcing: mixed
last_updated: 2026-12-24
---

# Turning public comments into DMs and bookings

A comment under a post, reel or ad is the only kind of lead other prospects can watch you handle. [Fundamentals](./fundamentals.md) states the rule (reply publicly in one line, then DM, never quote in public) and [templates](./templates.md) holds the public reply wording. This file is the full procedure: which comments are leads, the platform rules that limit what you can send, the manual routine, when automation is worth it, and how to count the result.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [house rules](../../pet-industry-specifics/grooming-booking-policies-at-first-contact/house-rules-at-a-glance.md).

## Which comments are leads

Use the [intent ladder](../lead-sources-and-intent/intent-ladder.md). Most comments are rung 2 and should get a human reply and nothing else.

| Comment | Rung | Action |
|---|---|---|
| "So cute!" "Love this" | 2 | Like and reply like a person. No pitch, no DM |
| "Do you do [service / type of client]?" | 3 | Public yes or no in one line, then DM |
| "How much?" "Price?" | 3–4 | Public one-liner without a number, then DM |
| "Where are you located?" "Are you taking new clients?" | 4 | Answer publicly (it helps every reader; if you work from home, name your area only), then DM: the bite, health, age and vaccine questions first, then two times |
| "I need this! How do I book?" | 5 | Public reply, DM within minutes: the bite, health, age and vaccine questions, then two times |
| Friend tagging a friend ("@sam this is the place") | 3 | Reply to the thread warmly; DM only if the tagged person responds |
| Complaint | — | Pet may be hurt: tell them to see a vet now, and phone them. Otherwise a short public acknowledgment, move private, owner handles ([templates](./templates.md)) |

## The rules that shape what you can send (Instagram)

Meta's developer documentation for private replies to comments sets these limits for anything sent through its API, which is what every automation tool uses ([Meta](https://developers.facebook.com/documentation/instagram-platform/private-replies.md)):

- **One private reply per comment.** You get a single message.
- **Within 7 days** of the comment. For Instagram Live, only while the broadcast is running.
- **No follow-up until they answer.** After the person replies you have 24 hours from their reply to continue.
- **It may land in Requests.** If the commenter does not follow you, the message goes to their Request folder, not the main inbox, and carries a link to the post they commented on.

Typing a DM by hand from the app is not bound by the API's one-message rule, but the practical lesson holds either way: the first DM has to do the whole job, because you may not get a second, and because a message sitting in Requests is read late or never. That is also why the public reply matters. It tells the person to go and look.

Consent note: a comment or a DM is not permission to text or call. Ask for the mobile number inside the DM and get the opt-in there ([tcpa-and-consent](../calling-texting-compliance/tcpa-and-consent.md)). Not legal advice.

## The manual routine (what most single-location shops need)

At each inbox sweep ([instagram-and-facebook-dm](./instagram-and-facebook-dm.md) has the schedule):

1. Open the comments view in Meta Business Suite and sort by newest. Include comments on ads; they sit under the ad, not on your grid, and are the ones most often missed.
2. For each rung 3–5 comment, post the public line first.
3. Send the DM immediately after, using the first-DM formula below.
4. Label or flag the DM thread "from comment" so you can count later.
5. Log name, source ("IG comment") and status in the tracker ([minimum-viable-tracker](../lead-tracking-crm-pipeline/minimum-viable-tracker.md)).

Target: same day for rung 3, within 15 minutes for rung 4–5 during open hours, or 2 hours if you groom alone ([by-channel-targets](../speed-to-lead/by-channel-targets.md)).

### First-DM formula

One message that (1) names the comment, (2) answers what can be answered, (3) asks at most two things, (4) offers a next step.

> Hi [Name], thanks for your comment on our [reel about X]! Yes, we do [service]. Price depends on [two factors]; most are [$X–$Y]. Send me [detail 1] and [detail 2] (a photo works) and I'll get you an exact price. We have openings this week. If your pet is hurt or unwell, please call your vet now, don't wait for us.

Second message, once they reply. A bite that broke skin: refer to a vet clinic that grooms. Sick or hurt: vet first.

> Perfect, that would be [$price]. So I can find a time: how old is [pet], any health problems or bites, and are vaccines up to date?

Third message, once the answers are clear:

> Thanks! I have [Thu 10:00] or [Sat 1:30]. Which is better? And what's your mobile number for the confirmation? OK if I text you a few times about [pet]?

Getting the number and the booking inside the DM thread matters more than sending a link; offer the link as the alternative, not the answer.

### If they do not answer the DM

You cannot send a second automated message, and a second manual DM to someone who has not replied looks like chasing. Do one of two things after 24–48 hours: reply to their original comment again ("Sent you the details, [Name], check your message requests!"), or leave it. Then stop ([stopping-rules](../follow-up-cadences/stopping-rules.md)).

## Comment-to-DM automation

**Built into Meta Business Suite (free).** A "comment to message" automation sends a DM when a comment contains a keyword. Meta says it is set up on desktop only and describes the trigger as a hashtag in the comment ([Meta](https://www.facebook.com/business/help/395965998733706)). For its keyword automations on messages, Meta lists up to five keywords, exact and case-sensitive matching, and a 15-minute delay that is skipped if you reply first; a third-party guide says the same limits apply to comments ([Planoly](https://www.planoly.com/blog/free-instagram-comment-to-dm-meta-business-suite)). Check the current behavior in your own account.

**Third-party tools.** Products such as ManyChat add flexible matching, an automatic public reply and multi-step flows. ManyChat is free up to 25 contacts; paid plans start at $17 a month ($14 on annual billing) for 250 contacts, then $39 ($29) for 2,500 ([ManyChat](https://manychat.com/pricing)).

**When to use it.** Only for a post that asks for a keyword:

> "We just opened 6 Saturday spots for March. Comment SATURDAY and we'll message you the times. We ask a few health and safety questions before we confirm."

The automated DM then sends the times and a booking link, and adds: "Please answer the bite, health, age and vaccine questions when you book; we confirm once we've read them. If your pet is hurt or unwell, call your vet or [emergency clinic] now." A person takes over as soon as the lead replies ([human-handoff-rules](../conversion-automation-and-ai/human-handoff-rules.md)).

**When not to.** Do not attach a keyword trigger to ordinary words like "price" or "cute" across all posts. The match is literal, so "Price?" and "price" may be treated differently, a joke containing the word triggers a sales DM, and a comments section full of one-word prompts reads as spam. Organic "how much?" comments deserve the manual routine.

| | Manual | Keyword automation |
|---|---|---|
| Best for | Ordinary questions under any post | One offer post with a call to comment |
| Speed | As fast as your sweeps | Minutes |
| Personal | Yes | First message is generic |
| Risk | Missed comments | Misfires, spam look, nobody watching replies |
| Cost | Staff time | Free in Business Suite; paid tools vary |

## Facebook, groups and other platforms

- **Facebook Page posts and ads**: same routine. Meta Business Suite shows Page comments and lets you message the commenter from the comment.
- **Local Facebook groups**: you are a guest. Reply once in the thread as a person, do not paste a price list, and let the asker message you. Group rules often ban self-promotion; read them.
- **Nextdoor threads**: see [marketplace-and-directory-messages](./marketplace-and-directory-messages.md).
- **TikTok and YouTube**: reply publicly and point to the link in bio or your text number; whether you can message a commenter directly depends on their privacy settings (general knowledge, unsourced).
- **Google reviews and Q&A** are not comments to convert; they belong to reputation work in [01-marketing](../../../01-marketing/_taxonomy.md).

## Counting it

Add one line to the weekly scorecard:

| Week | Lead comments (rung 3–5) | Public reply same day | DM sent | DM answered | Booked |
|---|---|---|---|---|---|
| Example | 9 | 9 | 9 | 5 | 3 |

No public benchmark for comment-to-booking conversion in local services was found; vendor case studies are the only numbers in circulation. Build your own from four weeks of this table.

**Worked math (illustrative assumptions).** A salon posting four times a week gets 9 lead comments a week. Before: 3 are noticed and answered, 1 books. After the routine: 9 answered, 5 reply in DM, 3 book. That is 2 more first appointments a week, about 8 a month. At $322 of first-year revenue per booked new client ([standard assumptions](../funnel-metrics-and-benchmarks/standard-assumptions.md)), that is about $2,576 a month in sales (about $1,080 after direct costs), of which about $600 is first visits after no-shows. Time cost: roughly ten minutes a day.

## How a groomer makes money with this

1. Scroll your last 30 days of posts and ads now. Answer every unanswered "how much?", "where are you?" and "do you take [breed]?" with a public line and a DM. Instagram's API window is seven days, but a manual reply to an older comment still shows later viewers you respond.
2. Add "comments, including ad comments" to the midday and closing inbox sweeps.
3. Save the first-DM formula as a saved reply, with the two details set to breed/weight and date of last groom; ask about bites, health, age and vaccines before you offer a time, and ask for a photo ([photo-based-quoting](../../pet-industry-specifics/photo-based-quoting/_overview.md)).
4. Never post an individual price in public. A range in the DM, an exact price after details.
5. Try one keyword post a month for a specific opening or offer, with the free Business Suite automation, and make sure a person watches the replies that day.
6. Count lead comments, DMs answered and bookings weekly for a month before deciding whether a paid automation tool is worth anything.
