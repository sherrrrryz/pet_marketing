---
title: Segmenting un-booked leads for nurture and reactivation
domain: lead-conversion
layer: general
type: lead-nurture-and-reactivation
angle: segmentation
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [nurture-sequences.md, old-lead-reactivation-campaign.md, templates.md, ../follow-up-cadences/stopping-rules.md, ../lead-sources-and-intent/_overview.md, ../lead-tracking-crm-pipeline/_overview.md, ../lead-qualification-and-bad-fit/_overview.md, ../../../01-marketing/lapsed-customer-reactivation/lapsed-segmentation.md]
builds_on: []
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Segmenting un-booked leads

Segmentation means sorting leads into groups that get different messages, a different order, or no message at all. For a small business the point is not sophistication; it is to avoid three specific wastes: sending openings to someone who left over price, spending limited slots on the least likely leads, and contacting people you should not contact.

There is no published data on which segments of never-booked leads convert best in local services. The priorities below are reasoned from how these leads behave in practice and are unsourced estimates; your own results by segment, after one campaign, should replace them. Segmenting former clients is a separate topic: [lapsed segmentation](../../../01-marketing/lapsed-customer-reactivation/lapsed-segmentation.md).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [house rules](../../pet-industry-specifics/grooming-booking-policies-at-first-contact/house-rules-at-a-glance.md).

## Five dimensions, in order of usefulness

### 1. Reason code (why they did not book)

The most useful field, because it tells you what to say. It is set when the follow-up cadence ends (see [stopping-rules](../follow-up-cadences/stopping-rules.md)).

| Code | Meaning | What to send | Likelihood to book later |
|---|---|---|---|
| `timing` | Wanted a day, hour or lead time you could not offer | Openings, new hours, cancellation alerts (T1, T2) | High |
| `not-now` | Interested, named a later time | Dated check-in (T4), then standard nurture | High |
| `no-response` | Never replied to the cadence | Short questions (N5, R1) | Medium; a mix of lost messages and lost interest |
| `trust` | Hesitated about quality or safety | Reviews, photos, process, guarantee (N3, N7) | Medium |
| `price` | Thought it cost too much | Smaller service (T3), what is included | Low to medium |
| `elsewhere` | Booked with a competitor | Twice a year, friendly | Low, but real: some of those arrangements fail |
| `not-a-fit` | You declined them | Nothing | Excluded |
| `opted-out` | Asked for no contact | Nothing, permanently | Excluded |

### 2. Recency (how long ago they inquired)

| Age | Treatment |
|---|---|
| 15–90 days | Warmest. First in any reactivation send; eligible for T1 slot alerts |
| 3–6 months | Standard nurture; second in reactivation |
| 6–12 months | Standard nurture; third in reactivation. Open with a reminder of who you are and when they asked |
| 12–18 months | Reactivation by email only, once; then sunset |
| Over 18 months | Do not contact unless they have engaged since. Details are likely stale and consent is weakest |

Response falls with age in every reactivation data set I have seen described, though none is published for un-booked local-service leads (unsourced).

### 3. Consent and channel

| Status | Allowed |
|---|---|
| Marketing-text consent recorded with date | Text and email |
| Number given during inquiry, no marketing consent recorded | Email; individually written replies about their original request; a phone call. No bulk or automated marketing texts. Pennsylvania and Washington: only with a logged OK |
| Canadian lead | Texts and emails only while consent is current ([rules](../calling-texting-compliance/canada-casl.md)) |
| Email only | Email |
| Opted out, on any channel | Nothing, on every channel |

This dimension overrides the others. Rules and wording: [calling-texting-compliance](../calling-texting-compliance/_overview.md). Not legal advice.

### 4. Potential value

Not all leads are worth the same slot.

| Signal recorded at inquiry | Why it matters |
|---|---|
| More than one pet | Each visit is two or three tickets |
| Asked about a recurring schedule or standing appointment | Likely regular |
| Service with a short rebook cycle | More visits per year |
| Lives or works close by | Distance is the commonest reason regulars drift (unsourced estimate) |
| Referred by an existing client | Arrives with trust |
| Asked only "what's your cheapest?" | More likely one-time |

Use value to break ties in the order of sending, and to decide who gets a personal phone call instead of a templated message. Pet-specific value signals (coat type, size, breed) are in Layer 2: [breed-and-species-specific-leads](../../pet-industry-specifics/breed-and-species-specific-leads/_overview.md).

### 5. Source

Leads from referrals, Google search and your own website tend to respond better later than leads from giveaways, broad social ads or lead-selling marketplaces, because the original intent was stronger (unsourced estimate; see [lead-sources-and-intent](../lead-sources-and-intent/_overview.md)). Use source to set expectations and to judge which marketing produces leads worth nurturing, not to exclude anyone.

## A simple priority score

For ordering a reactivation send or deciding who gets a scarce slot. Add the points; send highest first.

| Factor | Points |
|---|---|
| Reason `timing` or `not-now` | 3 |
| Reason `no-response` or `trust` | 2 |
| Reason `price` | 1 |
| Reason `elsewhere` | 0 |
| Inquired within 90 days | 3 |
| 3–6 months | 2 |
| 6–12 months | 1 |
| Over 12 months | 0 |
| Multi-pet or asked about recurring visits | +2 |
| Referred by a client | +1 |
| Within your core service area | +1 |

Scores run from 0 to 10. Groups: **7–10** send first and consider a personal call; **4–6** standard; **0–3** email only, last. The weights are a starting guess. After one campaign, compare booking rate by score band and adjust.

## Worked example

A salon's cleaned list of 300 un-booked leads, with 12 open new-client slots:

| Band | Leads | Expected booking rate (unsourced estimate) | Expected bookings |
|---|---|---|---|
| 7–10 | 60 | 9% | 5.4 |
| 4–6 | 150 | 4% | 6.0 |
| 0–3 | 90 | 1% | 0.9 |
| Total | 300 | 4.1% | 12.3 |

Sending to the top two bands first (210 leads) is expected to fill about 11 of the 12 slots. The bottom band can wait for an email a week later, or for the next campaign. Without segmentation, the same 12 slots might be filled by whoever replied first, including one-time bargain seekers, while the multi-pet lead who wanted Saturdays hears nothing until the slots are gone.

If the order of sending turns three one-time visitors into regulars, that is worth 3 × ($595 − $85) = $1,530 of first-year revenue ([standard assumptions](../funnel-metrics-and-benchmarks/standard-assumptions.md), unsourced estimates).

## Minimum viable version

If you have recorded nothing but names, numbers and dates, you can still segment on two things:

1. **Recency**: sort by inquiry date, newest first.
2. **Conversation history**: skim the thread. Did they reply at all? Did they mention price or a day of the week?

Tag each lead with one word while you skim. An hour of skimming for 150 leads is enough to run a far better campaign than a blind blast.

From today, capture the reason code and consent at the end of every cadence so the next campaign needs no skimming; the tracker layout is in [minimum-viable-tracker](../lead-tracking-crm-pipeline/minimum-viable-tracker.md).

## Who to exclude every time

- Opted out, wrong numbers, hostile replies.
- Declined as not a fit (see [lead-qualification-and-bad-fit](../lead-qualification-and-bad-fit/_overview.md)).
- Current clients and anyone with a future appointment.
- Anyone in an active follow-up cadence.
- Anyone who told you their pet died or that they moved away.
- Anyone messaged in the last 14 days (triggered messages), 30 days (scheduled nurture) or 90 days (reactivation).

## How a groomer makes money with this

- Add one column, "reason", to wherever you keep leads, and fill it at the end of every cadence.
- Before any reactivation send, sort by the priority score and send to the top bands first.
- Match one sentence of every nurture message to the reason code using the segment swaps in [templates](templates.md).
- Give leads scoring 8 or more a personal call instead of a template; a multi-pet, recurring household is worth about $1,190 of revenue in its first year (two pets at $595 each, unsourced estimate).
- After each campaign, write down booking rate by reason code and by age band. After two campaigns you will have a fair idea of which un-booked leads are worth your time.
