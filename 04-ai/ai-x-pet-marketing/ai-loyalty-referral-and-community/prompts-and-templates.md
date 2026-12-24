---
title: Prompts and templates for referrals, loyalty, partners and community
domain: ai
type: ai-loyalty-referral-and-community
angle: prompts-and-templates
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: referral
related: [_overview.md, referral-program-automation.md, loyalty-and-membership-analytics.md, partner-outreach-with-ai.md, community-and-event-content.md, ../../prompt-library/_overview.md, ../../prompt-library/marketing-prompts.md, ../../ai-x-marketing/generative-copywriting/_overview.md, ../../../03-pet-marketing/referral-programs/scripts-and-cards.md, ../../../03-pet-marketing/memberships-and-subscriptions/sales-scripts.md, ../../../03-pet-marketing/local-partnerships/outreach-scripts.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Prompts and templates

The master collection is [prompt-library](../../prompt-library/_overview.md). Human scripts for these programmes are in [scripts-and-cards.md](../../../03-pet-marketing/referral-programs/scripts-and-cards.md), [sales-scripts.md](../../../03-pet-marketing/memberships-and-subscriptions/sales-scripts.md) and [outreach-scripts.md](../../../03-pet-marketing/local-partnerships/outreach-scripts.md). The core working prompts sit in the four angle files of this folder:

| Prompt | Where |
|---|---|
| Weekly referral ask list; Friday match-and-pay | [referral-program-automation.md](referral-program-automation.md) |
| Tiering, membership-ready list, churn watchlist, per-member margin | [loyalty-and-membership-analytics.md](loyalty-and-membership-analytics.md) |
| Partner list, scoring, hook research, first-touch email, monthly tracker | [partner-outreach-with-ai.md](partner-outreach-with-ai.md) |
| Event kit, community calendar | [community-and-event-content.md](community-and-event-content.md) |
| Month-end review | [playbook.md](playbook.md) |

This file holds the setup prompt everything else depends on, plus the supporting prompts and ready-to-send messages that are not elsewhere.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## 1. The context block (set up once)

Save this as the instructions of a project in your assistant. Every other prompt then needs no repetition.

```
You help me run referral, loyalty, partner and community programmes for my dog grooming
business. Facts:
- Business: [name], [salon / mobile / home-based], [city, state]. [N] groomers.
- Services and prices: [paste menu]
- Referral offer: [e.g. $15 credit to referrer, $15 off friend's first groom; paid when
  friend's first invoice is paid; no reward for same household]
- Membership/packages: [plans and prices, or "none"]
- Loyalty perks by tier: [e.g. Champions get early holiday booking + birthday add-on]
- Partners and codes: [list]
- Voice: [paste 5 real texts, client names and numbers removed, and 3 real posts]. Warm, plain, short. One exclamation
  mark at most. No emojis unless I ask. Never "fur baby", "pawsome" or "pamper".
Rules you must follow:
1. Use only facts I give you or that are in the attached files. Never invent prices,
   dates, pet details, statistics, donation totals or partner names. Ask if missing.
2. When analysing a file, run code, print row counts, and flag odd data.
3. Never write a message that offers a reward for a review.
4. Marketing texts (any offer or invitation to book) go only to clients marked
   marketing-consent = yes, name my business and end "Reply STOP to opt out".
5. Give me drafts to approve; never assume a message has been sent.
6. Texts under 300 characters, emails under 120 words unless I say otherwise.
7. Never offer a vet clinic or its staff a reward, credit, gift or anything else of value.
   An offer to the clinic's clients is fine.
8. All discounts a regular client gets, added together, stay at or under [5]% (5 if groomers
   earn commission; up to 10 only if I groom alone and have empty slots). Flag any plan above it.
9. Prepaid visits and credit never expire. Never say or hint that they do.
10. Any message that gives a time or booking link asks "Any change in health, or any bite,
   since last time?" and says we confirm once they reply. New pets: ask about bites, health,
   age, vaccines and mats before any time or link. Hurt or ill pet: tell them to call their
   vet now, no slot. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell
   or maggots: vet first, no time, tell me. If a pet has died: no offer, tell me.
```

## 2. Referral prompts

**Thank-you to the referrer**

```
[Referrer] referred the owner of [Pet], who had a first groom on [date]. Write a
2-sentence thank-you text to the referrer that mentions [Pet] by name and says the $15
credit is on their account. Say nothing else about the new client or how the visit went.
```

**Ambassador invitation** (for a client with 3+ referrals in a year)

```
[Client] has referred [N] new clients in 12 months. Write a short note I will hand-write
on a card, thanking her and telling her that from now on every third referral earns a
free full groom for [Pet] instead of the usual credit. Three sentences. No sales tone.
```

**Diagnose a weak programme**

```
Here are my referral numbers for 90 days: asks sent [x], accepted forwardable text [y],
friends booked [z], rewards paid [w], and the exact ask I send: "[text]". Compare each
conversion step with what you would expect, tell me which step is the weakest, and give
3 rewritten asks under 240 characters, each using a different angle (favour, benefit to
friend, scarcity of slots only if true). Say which you would test first and why.
```

**Ready-to-send texts.** The ask and the reminder are marketing: send them only to clients who agreed to marketing texts, 10am-7pm Monday to Saturday, not on legal holidays. Just before sending, take out anyone who has opted out, complained, or whose pet was hurt or has died. Rules: [tcpa-and-ai-calls-texts.md](../../risks-and-compliance/tcpa-and-ai-calls-texts.md).

| Moment | Text |
|---|---|
| Ask, third visit | "Hi Maria, it's Sam at Tidy Paws. Biscuit was a star today and that teddy-bear face came out great. If you know anyone looking for a groomer, they get $15 off their first visit and you get $15 credit. Want me to send a text you can forward? Reply STOP to opt out." |
| Reminder, day 10 | "Sam at Tidy Paws here. No pressure at all, Maria. The $15-each offer stands whenever a friend asks who does Biscuit's hair. Reply STOP to opt out." |
| Reward paid | "Thank you for sending Mochi our way, Maria. $15 is on your account for Biscuit's next visit. Sam, Tidy Paws" |
| Friend's welcome | "Welcome to Tidy Paws, Jen, and thanks for telling us Maria sent you. Your $15 first-groom discount is on your account. Before we confirm a time: how old is Mochi, any health problems, any nips or bites, any mats, and are vaccines up to date? If Mochi is hurt or unwell, please call your vet now, don't wait for us." |

Names and details are placeholders; never send a detail that is not true.

## 3. Loyalty and membership prompts

**Personalised membership pitch from the candidate list**

```
From the attached membership-ready list, write one pitch per client for the groomer to
say at pickup (under 45 words) and a text version (under 280 characters). Use the
client's real numbers: visits in the last 12 months, what they spent, what the plan
would cost. Rule A clients: lead with the added mid-cycle visit, not the saving.
Rule B clients: lead with coat comfort and less dematting, then the price. If the
plan would cost the client MORE than they spend now, say so plainly and explain what
they get for it. No pressure language. Text versions are only for clients who agreed to
marketing texts; name my business and end "Reply STOP to opt out".
```

**Pause-instead-of-cancel reply**

```
A member wrote: "[message]". Draft a reply that (1) confirms we will cancel if that is
what they want and states the effective date, (2) offers one alternative that fits what
they said (pause up to 2 months / switch to bath-only plan / different day), and
(3) does not ask them to call or justify the decision. Under 90 words. If the pet has died,
offer nothing: say sorry, confirm the cancellation and flag it to me. If the pet is ill or
hurt, skip (2) and say to call their vet now if they haven't already.
```

**Champion perk announcement**

```
Write a text to my Champion-tier clients telling them holiday booking opens to them on
[date], one week before everyone else, with the link [link]. Mention their dog by name
via the [Pet] merge field, name my business and end "Reply STOP to opt out". Sound like a
thank-you. 2 sentences, then "Any change in health, or any bite, since last time? Tell us and
we'll confirm once you reply.", then the STOP line.
```

**Ready-to-send texts.** Before a birthday or unused-visit text, check the record: no complaint open, and the pet is still living ([suppression list](../../risks-and-compliance/deceased-pet-and-suppression-list.md)). Treat both as marketing texts: same consent and hours as above.

| Moment | Text |
|---|---|
| Unused membership | "Hi Dev, Sam at Tidy Paws. Luna has two visits waiting on her plan and they don't expire. I have Tue 10am, Thu 2pm or Sat 8am next week. Any of those work? Any change in her health, or any bite, since last time? We'll confirm once you reply. If she's unwell, please call your vet instead. Reply STOP to opt out." |
| Failed payment | "Hi Dev, it's Tidy Paws. Luna's plan payment didn't go through today, probably an expired card. Here's the link to update it: [link]. Her Thursday appointment is still held." |
| Birthday perk | "Luna turns 4 next week. Her birthday blueberry facial is on us at her visit on the 12th. Sam, Tidy Paws. Reply STOP to opt out." |

## 4. Partner prompts

**Reply handler**

```
A partner replied to my outreach: "[paste]". Classify it (yes / maybe / question / no)
and draft my response. If yes: propose two specific visit times and list what I will
bring. If a question about money: explain my offer exactly as in my context, and do not
invent terms. If no: one gracious line.
```

**One-page partner summary** (send after the in-person visit)

```
Write a plain one-page summary of what [Partner] and I agreed: what their clients get,
what they get (a vet clinic or its staff: nothing of value), the code [CODE], how I will report referrals (monthly email), how either
of us can end it (any time, by email), and that neither of us shares client contact
details with the other without the client's consent. No legal jargon. Not a contract;
title it "What we agreed".
```

**Partner-facing monthly update**

```
From the tracker, write a 4-sentence update to [Partner]: how many of their clients
came in this month and in total, one happy detail (no client names), how many people I
sent their way, and one question about how the cards are working at their front desk.
```

**Staff briefing for a partner's front desk** (a 60-word card they can read in 15 seconds)

```
Write a 60-word card for a vet front desk explaining my new-puppy nail-trim offer:
who it is for, what the client gets, how they claim it (code [CODE]), and my phone
number. Say puppies need the vaccines their vet advises and the vet's go-ahead first.
Large-print friendly. No claims about health benefits.
```

## 5. Community prompts

**Adoptable dog caption from the rescue's notes only**

```
Rescue's notes: "[paste]". Write a 70-word caption for our "adoptable dog of the week"
post. Use only what is in the notes. Do not add claims about temperament, health or
suitability with children or other pets. End with the rescue's adoption link [link].
```

**Sponsor or donor ask** (for raffle prizes run by the rescue, or event supplies)

```
Write a 90-word email to [local business] asking for [specific item] for our [event] on
[date] benefiting [rescue]. Say what they get: named on the flyer, tagged in 3 posts,
a sign at the event. Give a reply-by date. Include my address and an easy way to decline.
```

**Post-event numbers**

```
Sign-in sheet and new-client list attached (first name and pet name only; phones and
emails removed). Match attendees to bookings on those two fields; list unsure matches. Report: dogs served, donations (from my note: $[x]), opted-in contacts,
bookings so far, revenue, and cost per new client including [n] staff hours at $[rate]
and $[supplies]. Then draft the recap post using the real numbers only.
```

**Nextdoor or local-group answer**

```
Someone asked: "[question]". Write a helpful 60-word answer as a local groomer. No
offer, no link, no business name in the body. One practical tip they can use today. If the
question mentions a health sign (skin, ears, eyes, pain, limping, breathing), give no tip:
say only that a vet should see the pet.
```

## Checking AI output: a 60-second list

- Is every name, date, price and number one I supplied?
- Would I say this sentence out loud to this client?
- Does it promise anything (a slot, a discount, a result) I have not agreed to?
- Is it going only to people who consented to this kind of message?
- For analysis: do five rows match what the software shows?

## How a groomer makes money with this

- Build the context block today. It takes about 20 minutes and makes every later draft sound more like you.
- Save the seven ready-to-send texts as templates in your texting tool, edited into your own words.
- Use the "diagnose a weak programme" prompt at day 60 instead of guessing whether the reward is too small.
- Keep a file of outputs you rejected and why; paste the reasons into the context block. The drafts improve each month.
