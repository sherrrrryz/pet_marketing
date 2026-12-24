---
title: Seven agent recipes for a grooming business, with copy-paste instructions
domain: ai
type: agentic-marketing-workflows
angle: example-agent-recipes
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [_overview.md, human-in-the-loop-design.md, agent-platforms.md, playbook.md, revenue-impact.md, ../../no-code-workflows/_overview.md, ../../prompt-library/marketing-prompts.md, ../../ai-x-pet-marketing/ai-rebooking-and-winback/_overview.md, ../../../06-skills/crm-and-automation/anthropic-small-business--reactivate.md, ../../../06-skills/reviews-referrals-and-reputation/anthropic-small-business--review-reputation.md, ../../../01-marketing/lapsed-customer-reactivation/win-back-sequences.md, ../../../02-pet-grooming/capacity-scheduling/waitlists-and-fill-the-gaps.md, ../../../03-pet-marketing/rebooking-and-retention/_overview.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Seven agent recipes for a grooming business

Each recipe is a short job that ends in a list or drafts for you to approve. They are written to run in a general assistant with scheduled tasks and connectors (see [agent-platforms.md](agent-platforms.md)); none requires a developer. Fixed trigger-and-step versions of several of these exist in [no-code-workflows](../../no-code-workflows/_overview.md); use those when the steps never vary. Packaged versions of recipes 2 and 3 exist as agent skills in [06-skills](../../../06-skills/crm-and-automation/anthropic-small-business--reactivate.md).

The recipes and expected results are my own design and estimates (unsourced estimate throughout); dollar math is in [revenue-impact.md](revenue-impact.md). Every recipe assumes the standing rules in [human-in-the-loop-design.md](human-in-the-loop-design.md) are already in the agent's instructions.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## Two files every recipe reads

**Business Facts** (one page; the agent may state nothing that is not here):

```
Name, address or service area, hours, phone, booking link
Services and price ranges by size (and what triggers a custom quote)
Policies: deposit, no-show, late, matting, vaccination, aggressive dogs
Owner name and how you sign messages
Voice: 3 example texts you have really sent
Never say: [guarantees, medical opinions, "cheapest", competitor names]
```

**Weekly export** (a Google Sheet tab named `clients`, refreshed from your booking software):

```
client_name | mobile | sms_marketing_consent (yes/no) | pet_name | breed |
last_groom_date | usual_cycle_weeks | next_appt_date | last_ticket | notes
```

Until an agent sends texts itself (level 3), put only the last four digits in `mobile`; you send from your own phone, so the agent never needs the full number. Take addresses, gate codes and card details out of `notes`, and connect the sheet and Gmail only to an AI tool you have approved for client data. If your software cannot schedule an export, do it by hand on Sunday night; it takes about five minutes. Access options are in [grooming-software-integration-access](../../no-code-workflows/grooming-software-integration-access.md).

## Recipe 1: Monday growth brief (level 1, read-only)

**Schedule:** Monday 6:00 am. **Tools:** Sheets, Gmail, Calendar. **Approval:** none; it changes nothing.

```
Every Monday, read the `clients` sheet, my calendar for the next 14 days, and emails
from the last 7 days labelled "leads" or sent from my website form.
A full day for me is [N dogs, or N grooming hours].
Produce a one-screen brief:
1. Open slots this week and next, by day. Flag any day under 80% of a full day.
2. Clients overdue: last_groom_date + usual_cycle_weeks is more than 7 days ago AND
   next_appt_date is blank. Count, and list the 15 with the highest last_ticket.
3. New leads last week: count, how many I answered, how many have no reply after 24h.
   Put any that mention a hurt or ill pet at the very top of the brief: CALL NOW, VET FIRST.
4. Rebooked rate last week: clients whose last_groom_date was last week and who
   already have a next_appt_date, divided by all clients groomed last week.
5. One recommendation, stated as a specific action with the names involved.
Show your arithmetic for items 2 and 4. If a column is missing or looks wrong, say so
and stop. Do not send anything to anyone.
```

**Check:** recount item 2 by hand the first two Mondays.

## Recipe 2: Lapsed-client rebooking drafter (level 2)

**Schedule:** Monday 6:15 am, after the brief. **Approval:** red; you send each text from your own phone or business texting tool, 10 am-7 pm Monday to Saturday, no legal holidays. Just before sending, check again for a STOP, a new booking or a new note.

```
From the overdue list in today's brief, select up to 15 clients where
sms_marketing_consent = yes (blank means no) and notes contain none of the skip words
in my rules.
Read `sent_log` first: skip anyone texted in the last 30 days or who replied STOP
(a STOP covers every pet on that number).
Rank by (weeks overdue x last_ticket), but put anyone more than 26 weeks overdue in a
separate "long-lapsed" group of at most 5.
For each, draft one text under 300 characters in my voice (see Business Facts):
- use the client's first name and the pet's name, and say it is [my name] at [business name]
- offer two real open slots from my calendar in the next 10 days
- ask "Any health change or bite since last time?" (I confirm only after the answer)
- no discount for clients under 12 weeks overdue
- for long-lapsed clients, a warm check-in with no offer and no guilt
- end with "Reply STOP to opt out"
Output each as an approval item in the format in my rules. List anyone you skipped and why.
```

**Why an agent and not a mail-merge:** choosing who is worth contacting, matching real open slots, and skipping the client whose notes say the dog passed in October. Sequences and offer logic: [ai-rebooking-and-winback](../../ai-x-pet-marketing/ai-rebooking-and-winback/_overview.md) and [win-back-sequences](../../../01-marketing/lapsed-customer-reactivation/win-back-sequences.md).

## Recipe 3: Review reply drafter (level 2 only: you approve every reply)

**Schedule:** daily 7:00 am. **Tools:** new-review notification emails from Google in Gmail, or a review tool connector.

```
Find review notifications received since yesterday 7 am. For each review:
- Stars, reviewer name, full text, and whether the name matches a client in `clients`.
- 4-5 stars: draft a reply of 2-3 sentences. Mention the pet by name only if the
  reviewer did. Vary the wording; never reuse an opening from the last 10 replies
  (they are in the `review_log` tab). No keywords stuffed in, no offers.
- 1-3 stars, or any review at any rating that mentions an injury, a sick pet, a death or a
  complaint: do NOT draft a public reply. Summarize the complaint, pull the visit
  details from `clients`, and draft a private note for me with 2 options for how
  to respond. Mark it RED-OWNER. If a pet may be hurt or ill now, list it first and
  mark it PHONE NOW: SEND TO A VET.
Never offer compensation, never mention health details, never argue. Never confirm a
pet, visit, service or booking the reviewer did not mention.
Append every review to `review_log`.
```

Reply wording by scenario: [response-prompts-by-scenario](../ai-review-management/response-prompts-by-scenario.md). Disclosure and incentive rules: [ftc-safe-practices](../ai-review-management/ftc-safe-practices.md).

## Recipe 4: Cancellation gap-filler (level 2, then level 3 with caps)

**Trigger:** a cancellation email or calendar change for a slot within 72 hours. **Needs:** calendar access and a `waitlist` tab (client, pet, size, days they can do, how short notice they accept, agreed to texts yes/no).

```
When an appointment in the next 72 hours is cancelled:
1. Read the slot: date, start, length, groomer, and for mobile, the neighbourhood of
   the stops before and after.
2. From `waitlist`, then from overdue clients, pick up to 5 existing clients (or new ones
   whose answers on bites, health, age and vaccines I have already approved) with text consent = yes, no
   STOP in `sent_log` and none of the skip words in their notes, whose pet size fits the slot length and whose stated days match. For mobile, only clients
   within my route zone for that day.
3. Draft one text per client: "Hi [name], it's [me] at [business]. A [day] [time] spot
   just opened for [pet]. Want it? Reply with any change in health, or any bite, since last time. First reply that's clear to book gets it. If unwell, call your vet instead. Reply STOP to opt out."
4. Remind me: before I confirm a yes, ask "any change in health, or any bite, since last
   time?" A hurt or ill pet gets no slot; I phone and send them to a vet.
   Put the 5 drafts in the approval queue, ranked. Tell me the order to send them,
   to wait 20 minutes between sends, and to send only 10 am-7 pm Monday to Saturday
   (client's local time), never on a legal holiday.
Do not offer the slot to anyone yourself.
```

After 20 clean runs, this is the best candidate for level 3 (agent re-checks opt-outs before each send, sends to at most 5 people, stops when the first says yes and asks about any change in health or any bite before you confirm, answers a hurt or ill pet with "please call your vet now" and alerts you at once, passes any unclear or competing reply to you, tells the rest the spot is gone, and never sends outside 10 am-7 pm Monday to Saturday or on a legal holiday). It only works unattended if the agent can read and write your calendar. Waitlist practice: [waitlists-and-fill-the-gaps](../../../02-pet-grooming/capacity-scheduling/waitlists-and-fill-the-gaps.md). For predicting who will cancel, see [no-show-prediction-and-prevention](../../ai-x-pet-grooming/no-show-prediction-and-prevention/_overview.md).

## Recipe 5: Weekly content batch (level 2)

**Schedule:** Friday 4 pm. **Tools:** a Drive folder `this-week-photos`, where staff drop before/after shots with the filename `petname-breed-service-consent.jpg`. Add "consent" only after the owner's written yes; otherwise end the name with "ask".

```
Look at the photos added to `this-week-photos` this week whose filename ends in
"consent". Choose the best 4 pairs (clear face, visible transformation, clean background).
For each write: an Instagram caption (under 120 words, first line is the hook), a
Google Business Profile post (under 80 words with a booking call to action), and
3 hashtags including my city.
Then propose a posting schedule for next week and one short-video idea using the
strongest pair. Put everything in a doc called "Content - week of [date]".
Do not post anything. Ignore photos without "consent" in the filename and list them
so I can ask the owners.
```

Posting itself stays manual or goes through a scheduler; see [ai-social-media-management](../ai-social-media-management/_overview.md) and [ai-pet-photo-and-video-content](../../ai-x-pet-marketing/ai-pet-photo-and-video-content/_overview.md).

## Recipe 6: Monthly competitor and price watch (level 1)

**Schedule:** first Monday of the month. **Tools:** web search or browser agent.

```
For these 6 competitors [names + websites + Google profile names], report:
- any published prices for small / medium / large full grooms and for add-ons, with
  the URL where you found each. If a price is not published, write "not published";
  do not estimate.
- Google rating and review count, and change since last month (see `competitors` tab).
- anything new: services, memberships, mobile units, hiring posts, promotions.
Then compare with my price list in Business Facts and tell me where I am more than 15%
below the local median for a service. Update the `competitors` tab.
```

Open every URL behind any number you plan to act on; agents misread price tables. Method detail: [ai-market-research](../ai-market-research/_overview.md). What to do with the result: [pricing](../../../02-pet-grooming/pricing/).

## Recipe 7: Unanswered-lead sweep (level 2)

**Schedule:** weekdays 12:30 pm and 5:30 pm.

```
List every inquiry from the last 48 hours (website form emails, Facebook and Instagram
message notifications, voicemail transcripts in Gmail) that has no reply from me.
For each: name, channel, what they asked, pet details given, minutes since arrival.
Draft a reply that answers what Business Facts lets you answer, asks for breed, weight
and coat condition if a quote is needed. New client or new pet: ask about bites, health,
age and vaccines and offer no slot or link yet; I read the answers first. Existing
client: ask about any change in health, or any bite, since last time, and offer
two open slots, no booking link; I confirm only after they answer.
Mark anything mentioning aggression, matting, medical issues or a complaint as RED-OWNER
with no draft. If a pet may be hurt or ill now, or has a mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots,
list it first, marked CALL NOW: VET FIRST.
Sort the rest oldest first.
```

This is a safety net, not speed-to-lead, and it runs only twice a day. Your voicemail and auto-replies should tell anyone with a hurt or sick pet to call a vet at once. Instant first response is a job for a text-back automation or chat agent: [missed-call-text-back](../../no-code-workflows/missed-call-text-back.md) and [ai-lead-capture-chat-and-dm](../ai-lead-capture-chat-and-dm/_overview.md).

## Which recipe first

| Recipe | Setup time | Weekly approval time | Best for | Skip if |
|---|---|---|---|---|
| 1 Monday brief | 45 min | 5 min reading | Everyone | You already get this report from your software |
| 2 Rebooking drafter | 60 min | 10-15 min | Any shop under 90% booked | You have a waiting list months long; raise prices instead |
| 3 Review replies | 30 min | 5 min | 5+ reviews a month | Fewer than 5 a month; write them yourself |
| 4 Gap-filler | 90 min | Per event | Mobile and salons with 3+ cancellations a week | No calendar access for the agent |
| 5 Content batch | 45 min | 15 min | Shops that take photos but never post | You do not collect photo consent |
| 6 Competitor watch | 30 min | 10 min a month | Before any price change | Rural market with one competitor |
| 7 Lead sweep | 45 min | 5 min a day | Solo operators with hands busy | Front desk already answers within the hour |

Test every recipe on last week's real data in "dry run" (drafts only, nothing sent) before scheduling it. The rollout order is in [playbook.md](playbook.md).

## How a groomer makes money with this

1. Write the Business Facts page and set up the `clients` export this week; nothing else works without them.
2. Start with recipes 1 and 2. Send the approved rebooking texts to opted-in clients every Monday from 10 am (Tuesday after a holiday Monday).
3. Add recipe 4 if you lose three or more slots a week to cancellations; each filled slot brings back a full ticket, of which a commission salon keeps about $34 and a van about $109.
4. Add recipe 3 once you pass five reviews a month, and recipe 6 before your next price increase.
5. Log what each approved item led to (booked or not) so [metrics.md](metrics.md) can tell you which recipes to keep.
