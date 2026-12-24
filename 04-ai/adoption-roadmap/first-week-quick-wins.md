---
title: First-week AI quick wins for a grooming business - a 7-day plan, about 6 hours total
domain: ai
type: adoption-roadmap
angle: first-week-quick-wins
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [_overview.md, fundamentals.md, roadmap-by-business-type.md, ai-policy-template.md, ../prompt-library/_overview.md, ../foundations/_overview.md, ../no-code-workflows/missed-call-text-back.md, ../ai-x-marketing/ai-review-management/response-prompts-by-scenario.md, ../../03-pet-marketing/reminders-email-sms-winback/win-back-campaigns.md, ../../02-pet-grooming/no-shows-deposits/reminder-cadence.md, ../../03-pet-marketing/reviews-and-reputation/review-request-system.md, ../../06-skills/strategy-and-planning/anthropic-small-business--marketing-monday.md]
sourcing: mixed
last_updated: 2026-12-24
---

# First-week quick wins

Seven days, 30-60 minutes a day, one paid subscription at most. Each day ends with something live or sent, not something learned. The week is built so a solo groomer can do it between dogs and after close. If you run a team, do days 1-3 yourself, tell staff what is changing before day 3 goes live (script: [team-change-management.md](team-change-management.md)), and hand days 4-7 to your front desk lead.

This plan overlaps the setup week in [../foundations/playbook.md](../foundations/playbook.md). Do one, not both: if you finished that one, skip days 1 and 2 here.

Late December and January are a good time to run this: the holiday rush has passed and the calendar has gaps to fill.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## What you need

| Item | Cost as of Dec 2026 | Note |
|---|---|---|
| One general AI assistant | Free tier works for the week. Paid: Claude Pro $20/month, Google AI Pro $19.99/month; ChatGPT Plus $20/month ([Claude pricing](https://claude.com/pricing), [Gemini subscriptions](https://gemini.google/subscriptions/), [ChatGPT pricing](https://chatgpt.com/pricing/)) | Pick one. Comparison in [../tools-landscape/_overview.md](../tools-landscape/_overview.md) |
| Your grooming software login | Already paying | You will change settings, not buy add-ons |
| Google Business Profile login | Free | |
| Client list export (CSV) | Free | Needed on day 5 |

Privacy setting first: on a personal ChatGPT plan, your chats can be used for training unless you switch off "Improve the model for everyone" under Settings > Data controls ([OpenAI help center](https://help.openai.com/en-us/articles/5722486-how-your-data-is-used-to-improve-model-performance)). Do that first, and still delete names, phone numbers, emails and addresses before pasting anything about clients. More in [ai-policy-template.md](ai-policy-template.md).

## The week at a glance

| Day | Task | Time | Result you can see |
|---|---|---|---|
| 1 | Baseline numbers and business profile | 60 min | A saved "business brain" the AI reuses |
| 2 | Reply to every unanswered Google review | 45 min | Zero unanswered reviews |
| 3 | Turn on or fix reminders and the review-request text | 45 min | No-show and review machinery running |
| 4 | Missed-call text-back | 45 min | Missed callers get a text in under a minute |
| 5 | Win-back message to lapsed clients who agreed to marketing texts | 60 min | First 25-100 messages sent, replies coming in |
| 6 | Three Google Business Profile posts and a services cleanup | 45 min | Fresh profile content scheduled |
| 7 | Review results, write the 3-line AI rule, pick next step | 30 min | A number per change and a next action |

## Day 1: baseline and business profile (60 min)

Pull the five baseline numbers listed in [fundamentals.md](fundamentals.md) and write them down with today's date. Then build the profile every later prompt depends on. Paste this into your assistant and answer its questions:

```
I own a pet grooming business. Interview me to build a one-page business profile
you will reuse in every future chat. Ask me one question at a time about:
business name and type (salon / mobile / home-based), town and service area,
services and prices, breeds or sizes we do not take, hours, booking method,
cancellation and no-show policy, vaccination rules, what clients praise us for,
and how I like to sound (warm, plain, funny, formal).
When done, write the profile in under 400 words, then a 5-line "voice guide"
with 3 phrases I would say and 3 I would never say.
```

Save the result into the assistant's persistent memory (a Project in Claude or ChatGPT, a skill in Gemini). How those work: [../foundations/_overview.md](../foundations/_overview.md). The fuller setup prompts are in [../prompt-library/_overview.md](../prompt-library/_overview.md).

## Day 2: clear the review backlog (45 min)

Open your Google reviews, copy every review without an owner reply (go back 12 months), and paste them in:

```
Using my business profile and voice guide, draft a reply to each review below.
Rules: 2-4 sentences. Use the reviewer's first name and the pet's name if they gave it.
Mention a service only if the reviewer named it. Never add a pet, service, visit,
date or booking the reviewer did not mention. Never repeat a phrase across replies.
For any review of 3 stars or lower: do not argue, do not admit fault in detail,
thank them, name one concrete thing, and invite them to call me at [number].
Flag any review that mentions an injury, a health issue or a legal threat with
"OWNER MUST WRITE THIS ONE" instead of drafting.
```

Read each one, fix facts, post by hand. Do not ask AI to write reviews or to offer anything in exchange for one; the FTC rule on fake reviews carries civil penalties (see [../risks-and-compliance/ftc-reviews-and-endorsements.md](../risks-and-compliance/ftc-reviews-and-endorsements.md)). Scenario prompts: [../ai-x-marketing/ai-review-management/response-prompts-by-scenario.md](../ai-x-marketing/ai-review-management/response-prompts-by-scenario.md).

## Day 3: reminders and review requests (45 min)

In your grooming software, check three settings:

1. **Reminder sequence.** A confirmation at booking, a reminder 48-72 hours ahead that asks for a reply, and a morning-of or day-before nudge. Cadence detail: [../../02-pet-grooming/no-shows-deposits/reminder-cadence.md](../../02-pet-grooming/no-shows-deposits/reminder-cadence.md).
2. **Review request.** One text 1-3 hours after pickup with your direct Google review link, sent to every client, not just the happy ones. If your software asks for a rating first, rate yourself low as a test: unless low raters get the same public link, turn that feature off and send the plain link. Hold the automatic text while an injury or complaint is being handled by a person.
3. **Rebook prompt.** If your software can text a "time to book Bella's next groom" nudge at a set interval, switch it on at 5 weeks for now. It invites a booking, so it is marketing: send it only to clients who agreed to marketing texts, with your business name and "Reply STOP to opt out", between 10am and 7pm Monday to Saturday, never on a legal holiday. Tune by coat type later ([../ai-x-pet-marketing/ai-rebooking-and-winback/_overview.md](../ai-x-pet-marketing/ai-rebooking-and-winback/_overview.md)).

Have the assistant rewrite the default wording in your voice, then read all three before you save them:

```
Rewrite these three default text messages in my voice. Each under 300 characters.
Keep the merge fields exactly as written: {client_first_name}, {pet_name},
{date}, {time}. Put my business name in every text.
The reminder must ask for a reply of C to confirm, ask "Any change in health, or any
bite, since last time? If ill, call your vet and tell us, no fee", and must not sell anything.
If the rebook text names a time or a link, it must ask the same health and bite question.
The review request and the rebook text must each end "Reply STOP to opt out."
[paste the software's default reminder, review request and rebook texts]
```

## Day 4: missed-call text-back (45 min)

When a call goes unanswered, the caller gets a text within a minute. Vendor data from Quo (a phone-system company) says roughly half of inbound calls to small businesses go unanswered ([Quo](https://www.quo.com/blog/business-call-answer-rate/)), and only about 16% of missed business-hours callers leave a voicemail ([Quo](https://www.quo.com/blog/why-callers-dont-leave-voicemail/)); treat both as vendor figures. A groomer with wet hands misses more than most.

Check your grooming software or phone app for a built-in "missed call auto-reply" first. If there is none, follow the build in [../no-code-workflows/missed-call-text-back.md](../no-code-workflows/missed-call-text-back.md). Starter wording:

```
Hi, this is [Name] at [Business]. Sorry we missed you - we're probably mid-groom.
Pet hurt or ill? Go to a vet now. To book, reply with your dog's breed, age,
vaccines, any bites or health problems, and what you need.
```

Keep it a reply to their call, with no promotion, and do not add the number to a marketing list. That keeps it on the low-risk side of texting rules ([../risks-and-compliance/tcpa-and-ai-calls-texts.md](../risks-and-compliance/tcpa-and-ai-calls-texts.md)). A full AI voice receptionist is a month-two decision, not a week-one one.

## Day 5: win-back to lapsed clients (60 min)

Export clients, sort by last visit, and pull everyone last seen 10 or more weeks ago who has agreed in writing to marketing texts and has not opted out since. Keep two groups: 10-26 weeks, and longer than that. Remove pets you know have died or moved, clients you fired, and anyone with an open complaint or injury. Check opt-outs again before each batch. Then:

```
Write 3 versions of a short win-back text for grooming clients we have not seen
in 10+ weeks. Under 280 characters. Use {client_first_name} and {pet_name}.
Include my business name.
No discount in version 1 (just "we have openings the week of [date]"),
a soft add-on in version 2 (free nail grind with a full groom this month),
version 3 for clients gone 6+ months (ask if anything went wrong last time).
Each asks "Any health change or bite since last time?"
and ends with "Reply STOP to opt out." Sound like my voice guide.
```

Send version 1 to the 10-16 week group first, in batches of 25 so you can keep up with replies (a hurt or ill pet first: phone and send them to a vet; for a yes, ask about any change in health or any bite before you confirm), and only between 10am and 7pm Monday to Saturday, never on a legal holiday. A promotional text needs marketing consent, not just a phone number on file, and sending it by hand from your own phone does not change that. For clients without consent, call them yourself or send an email with your postal address and an unsubscribe link (in Canada, email needs consent too). Templates and sequence timing: [../../03-pet-marketing/reminders-email-sms-winback/win-back-campaigns.md](../../03-pet-marketing/reminders-email-sms-winback/win-back-campaigns.md).

Expected return (unsourced estimate): 3-8% of recipients book. On 300 lapsed clients at an $85 ticket, 5% is 15 grooms, or $1,275 in sales (about $570 kept in a commission salon after groomer pay and product), from an hour of setup and the replies that follow. At 25 to 50 texts a day, 300 takes one to two weeks. It needs 15 open slots.

## Day 6: Google Business Profile refresh (45 min)

```
Using my business profile, write 3 Google Business Profile posts (each 80-120 words)
for the next 3 weeks: one about a seasonal service (winter coat and paw care),
one before/after story about a [breed] using only these true details: [paste], one answering the question clients ask most.
Each ends with "Book at [link] or call [number]". Then list every service a groomer
in [town] should have in the GBP services section with a one-line description,
and mark which ones I am missing based on my profile.
```

Post the first one with a real before/after photo the owner has agreed in writing to share, schedule the others, and add the missing services. Deeper work: [../ai-x-marketing/ai-for-local-seo/_overview.md](../ai-x-marketing/ai-for-local-seo/_overview.md) and [../ai-x-marketing/ai-search-and-aeo/_overview.md](../ai-x-marketing/ai-search-and-aeo/_overview.md).

## Day 7: check, write the rule, choose the next step (30 min)

Record: reviews replied to, review requests sent and new reviews received, missed-call texts sent and replies, win-back messages sent and bookings, no-shows this week against your baseline. Then write three lines for yourself or your staff:

1. We do not paste client phone numbers, addresses or card details into AI tools.
2. A person reads every AI draft before a client sees it.
3. AI never quotes matted, aggressive or medical cases; those go to [name].

That is your starter policy. The full version is [ai-policy-template.md](ai-policy-template.md). For week two onward, go to the plan for your business type in [roadmap-by-business-type.md](roadmap-by-business-type.md).

## What a good first week looks like

Illustration for a 3-groomer salon at about $35,000 a month and an $85 average ticket (all outcomes are unsourced estimates):

| Change | Realistic first-month result | Dollars |
|---|---|---|
| Win-back to 300 lapsed clients | 15 bookings | $1,275 |
| Missed-call text-back | 5 extra new clients | $425 first visits |
| Reminder with reply-to-confirm | No-shows from 8% to 6% of about 410 appointments | 8 saved grooms, $680 |
| Review requests on every pickup | 8-15 new Google reviews | Indirect |
| **Total** | | **about $2,400 in sales, about $1,100 kept** after 50% commission and product, against $0-$50 in tools |

The win-back number is a one-time harvest; the other rows repeat monthly.

## How a groomer makes money with this

1. Block seven 45-minute slots in your own calendar this week and treat them like appointments.
2. Do day 5 (win-back, to opted-in clients only) even if you skip everything else. It is the fastest cash and needs no new tool.
3. Do day 4 if you ever groom alone. A new client is worth roughly $156 to a salon, $322 to a home-based groomer or $501 to a van over the first year, after costs (our planning averages, which allow for clients who do not return).
4. On day 7, compare each number with your day-1 baseline and keep only what moved.
5. Then start the 30/60/90 plan for your business type.
