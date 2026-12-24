---
title: Referral program automation with AI — triggers, attribution, rewards
domain: ai
type: ai-loyalty-referral-and-community
angle: referral-program-automation
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: referral
related: [_overview.md, prompts-and-templates.md, tools-and-vendors.md, metrics-and-revenue-impact.md, ../../../03-pet-marketing/referral-programs/offer-structures.md, ../../../03-pet-marketing/referral-programs/tracking-and-tools.md, ../../../03-pet-marketing/referral-programs/legal-and-compliance.md, ../../../01-marketing/referrals-word-of-mouth/asking-for-referrals.md, ../../no-code-workflows/review-request-and-reply.md, ../../risks-and-compliance/tcpa-and-ai-calls-texts.md, ../../risks-and-compliance/ftc-reviews-and-endorsements.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Referral program automation with AI

Offer design (what reward, one-sided or two-sided, card wording) is covered in [03-pet-marketing/referral-programs/offer-structures.md](../../../03-pet-marketing/referral-programs/offer-structures.md). This file assumes you have an offer, for example "$15 off for you, $15 off for your friend's first groom", and covers the four parts a machine can run: **who to ask, when to ask, knowing who referred whom, and paying the reward**.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## The four leaks an automation fixes

| Leak | What happens manually | What the automation does |
|---|---|---|
| The ask | Groomer forgets at checkout, or asks everyone including unhappy clients | A rule picks the clients and the moment; AI writes a message that names the pet |
| The share | Client means to tell a friend and does not | The message contains a ready-to-forward text, so sharing is one tap |
| Attribution | "Who sent you?" is not asked or not written down | Intake form field plus a weekly AI match of new clients against names given |
| The reward | Credit is forgotten; referrer feels cheated and stops | A task or automatic credit fires when the friend's first invoice is paid |

Aggregator benchmarks claim reminder prompts raise referral completion by 47% and that typical programs see 5-15% participation ([shno.co roundup](https://www.shno.co/marketing-statistics/incentivized-referral-statistics)). These are e-commerce-heavy figures with unclear primary sources, so do not plan on them.

## Trigger rules: who gets asked, and when

Ask at a moment of proven satisfaction. Use two or three of these triggers, never all.

| Trigger | Why it works | Data needed | Exclusions |
|---|---|---|---|
| Third completed visit | Client has decided you are "their groomer" | Visit count | Open complaint, unpaid balance |
| 5-star review left, or a "she looks amazing!" reply to the pickup photo | Stated delight | Review feed or text inbox | Open complaint, unpaid balance |
| Client rebooked before leaving for the second time | Commitment | Next-appointment field | Open complaint, unpaid balance |
| New puppy's first full groom completed | Puppy owners know other puppy owners (class, breeder litter group) | Pet age, service type | Difficult first visit |
| Client mentions a neighbour, coworker or a new dog in the family | Explicit lead | Groomer note | Open complaint, unpaid balance |

By text, ask only clients who agreed to marketing texts and have not opted out. Frequency cap: one ask per client per 6 months, and one reminder 10 days later if there was no reply. More than that turns a favour into nagging.

## The simplest working build (2-3 hours, about $20-$50 a month)

This is the version for a shop whose grooming software has no native referral module. If yours does (MoeGo advertises membership, package, loyalty and referral tools on its [product page](https://www.moego.pet/membership-loyalty), vendor claim; check the feature truth in [grooming-software-ai-features](../../ai-x-pet-grooming/grooming-software-ai-features/_overview.md)), use the native one for crediting and keep only steps 1 and 5 below.

1. **Add one intake question** to the new-client form: "Who can we thank for sending you? (name of client, vet, or other)". Free text is fine. This single field is the whole attribution system.
2. **Build the ask list weekly.** Export appointments for the past 7 days, without phones, emails or addresses. Paste into an assistant with this prompt:

```
Below is last week's completed appointments (client first name and ID, pet, visit number,
rebooked Y/N, marketing-text consent Y/N, unpaid balance Y/N, notes), my list of clients
asked in the last 6 months, and 3 real texts I have sent, as a sample of my voice.
Return a table of clients who meet ANY of: visit number = 3; notes mention a happy
reaction; rebooked Y on visit 2. Exclude anyone in the already-asked list, with consent N,
with an unpaid balance, or with a complaint or injury in notes. For each, write a 2-sentence text in my voice that (a) mentions the
pet by name and one specific detail from the notes, (b) says friends get $15 off their
first groom and the client gets $15 credit, (c) ends with "Want me to send you a text
you can forward? Reply STOP to opt out.", (d) names my business. At most one exclamation
mark. No emojis. Do not invent details.
```

3. **Send the asks by hand or schedule them** from your normal business texting tool. Just before they go, and again before the day-10 reminder, take out anyone who has opted out, complained or lost the pet since the list was made. Ten texts take five minutes. The two-step ("want a text you can forward?") matters legally and practically: see the compliance box below.
4. **When a client says yes, send the forwardable message:**

> "Hi! My groomer is [Salon] on [street] and [Pet] goes there. If you book, tell them I sent you: you get $15 off your first groom and I get a $15 credit. They'll ask about health, bites, age and vaccines before they confirm a time. Booking: [link]"

Tell the client to add their own words about the salon. Do not write praise for them: a recommendation has to be the client's real opinion.

5. **Match and pay weekly.** Every Friday, paste the week's "who can we thank" answers and your client list (names and pets only: no phones, emails, addresses or notes) into an assistant you have approved for client data:

```
Column A: new clients this week with their "who can we thank" answer and first invoice
status. Column B: my active client list. Match each answer to a client (allow nicknames
and misspellings; show your confidence as high/medium/low). For high-confidence matches
with a PAID first invoice, output: referrer name, reward ($15 credit), and a one-line
thank-you text naming the new pet. List low-confidence matches separately for me to check.
Give no reward if the referrer is a vet clinic or its staff, or looks like the same household
(same surname, or same pet name and breed); list those separately too.
```

6. **Apply the credit in your software and send the thank-you the same day.** A reward that arrives fast reminds the client that referring works; one that never arrives ends it (my judgment, not a study).

**Fully automated version.** If your software exposes new-client and invoice-paid events to Zapier or Make (many grooming platforms do not; check [no-code-workflows/grooming-software-integration-access.md](../../no-code-workflows/grooming-software-integration-access.md)), the same logic becomes: trigger on invoice paid → look up referrer field → AI step fuzzy-matches the name → create credit or a task → send thank-you. Until you have run the manual version for a month, do not automate it; you will not know what the edge cases are.

## Compliance in four lines

- **Do not text the friend yourself.** A message from your business to a person who never gave you their number is unsolicited marketing. Have the client forward it. Texting rules: [tcpa-and-ai-calls-texts.md](../../risks-and-compliance/tcpa-and-ai-calls-texts.md).
- **The ask is a marketing text** to your own client, so it needs marketing-level consent, not just appointment consent. Send it 10am-7pm, Monday to Saturday, not on legal holidays, with your business name and "Reply STOP to opt out".
- **A reward is a material connection.** FTC staff guidance says an incentive that could affect how people weigh a recommendation should be disclosed, even when small ([FTC Endorsement Guides FAQ](https://www.ftc.gov/business-guidance/resources/ftcs-endorsement-guides-what-people-are-asking)). That is why the forwardable text above says openly what both people get, and why a referral reward must never be tied to posting a review. See [ftc-reviews-and-endorsements.md](../../risks-and-compliance/ftc-reviews-and-endorsements.md).
- Pay no reward, credit or gift to a vet clinic or its staff. State rules on other referral fees vary; check [03-pet-marketing/referral-programs/legal-and-compliance.md](../../../03-pet-marketing/referral-programs/legal-and-compliance.md) and your state.

## Fraud and edge cases the AI should flag

| Case | Rule |
|---|---|
| Same household "refers" itself (spouse, second phone) | Same address or same pet name and breed = no reward. Add this check to the Friday prompt |
| Friend books, no-shows, never pays | Reward fires on paid invoice only |
| Two clients claim the same friend | First name written on the intake form wins; give the other a $5 goodwill credit |
| New client names a vet or a Facebook group | Log it as a partner or channel source; no reward to a vet clinic or its staff; feeds [partner-outreach-with-ai.md](partner-outreach-with-ai.md) |
| Staff member refers | Decide in advance; most shops pay staff a flat $10-$20 through payroll, not credit (unsourced estimate) |
| One client refers 6+ people a year | Stop paying $15 credits; treat as an ambassador: free groom per 3 referrals, handwritten note. Cash or credit above your state and IRS reporting thresholds needs a bookkeeper's eye |

## Worked example: 3-groomer salon

Assumptions (unsourced estimates): 600 active clients; 60 clients a month hit a trigger; 35% say yes to "want a text to forward?"; 30% of those forwards produce a booked friend within 60 days; 70% of booked friends become regulars; first-year value $525; reward $15 + $15.

| Step | Number |
|---|---|
| Asks sent per month | 60 |
| Clients who accept the forwardable text | 21 |
| Friends who book | 6.3 |
| Friends who become regulars | 4.4 |
| First-year sales from one month's cohort | 4.4 x $525 = $2,310 |
| Kept after groomer pay, supplies and card fees (43%) | about $990 |
| Reward cost for that cohort | 6.3 x $30 = $189, leaving about $800 |
| Owner time | 30 minutes a week |

Reward cost is about 8% of first-year referred revenue. Compare that with the cost of a new client from paid ads in [03-pet-marketing/paid-ads-for-groomers](../../../03-pet-marketing/paid-ads-for-groomers/). If your yes-rate is half of what I assumed, you still net about 2 new regulars a month for half an hour a week.

Where it does not pay: a solo groomer with a 6-week waitlist. New clients you cannot seat are a cost. Pause the ask and switch the same automation to waitlist and price-increase messaging.

## How a groomer makes money with this

- Tomorrow: add the "who can we thank?" field to your intake form and ask it on the phone. Cost: zero.
- This week: pull the last 30 days of third-visit clients, run the ask-list prompt, and text the opted-in ones yourself.
- Every Friday: run the match-and-pay prompt, apply credits, send thank-yous. Put it on the calendar next to payroll.
- After 60 days: count referred new clients and reward cost. If the yes-rate is under 20%, rewrite the ask (it is probably too long or too salesy) before touching the reward amount.
- Do not use these triggers for review requests: they pick happy clients, and Google bars asking only them. Ask every client for a review in the same words, a week apart from the referral ask, with no reward.
