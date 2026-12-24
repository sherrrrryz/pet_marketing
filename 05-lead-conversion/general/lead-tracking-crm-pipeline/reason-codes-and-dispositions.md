---
title: Reason codes and dispositions — the single list
domain: lead-conversion
layer: general
type: lead-tracking-crm-pipeline
angle: reason-codes-and-dispositions
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [pipeline-stages.md, minimum-viable-tracker.md, ../follow-up-cadences/stopping-rules.md, ../lead-nurture-and-reactivation/segmentation.md, ../lead-nurture-and-reactivation/nurture-sequences.md, ../funnel-leak-diagnosis/diagnostic-framework.md, ../lead-qualification-and-bad-fit/qualification-criteria.md, ../calling-texting-compliance/tcpa-and-consent.md]
builds_on: []
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Reason codes and dispositions

A disposition is the one label a lead carries when active follow-up ends. It answers two questions: why did this lead not become a kept appointment, and what happens to it next. This file owns the list. Two other files use shorter labels: [stopping-rules](../follow-up-cadences/stopping-rules.md) and [segmentation](../lead-nurture-and-reactivation/segmentation.md) use word tags such as `no-response` and `trust`. The "Older tags" column maps each one to a code. The design is model knowledge from common CRM practice; there is no published standard for appointment businesses.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [house rules](../../pet-industry-specifics/grooming-booking-policies-at-first-contact/house-rules-at-a-glance.md).

## Three separate fields, not one

Most of the confusion goes away once three things are stored separately.

| Field | Question it answers | Who fills it | When |
|---|---|---|---|
| **Disposition code** | What did the lead do or say? | Whoever closes the lead | When the lead leaves the active pipeline |
| **Contact permission** | May we contact this person again, and how? | Whoever receives the opt-out | The moment it happens, at any stage |
| **Cause code** | What did *we* do that contributed? | The owner, during an audit | Monthly, on a sample ([diagnostic-framework](../funnel-leak-diagnosis/diagnostic-framework.md)); cause codes C0–C9 and the method are in [recorded-call-and-thread-audit](../funnel-leak-diagnosis/recorded-call-and-thread-audit.md) |

`opted-out` is not a reason for losing a lead; a booked client can opt out of texts too. `slow-reply` and `no-offer` are not things a lead tells you; they are findings from listening to the call. Keeping them apart means front-desk staff choose from a short list of facts and are never asked to code their own mistakes.

## The disposition list

One code per closed lead.

### Lost (exit X1): a qualified lead that did not become a kept appointment

| Code | Name | Use when | Do not use when | Older tags |
|---|---|---|---|---|
| L1 | No response | We replied or called back and never got a two-way exchange | They answered once and then went quiet (L2) | `no-response`, `no-answer` |
| L2 | Quiet after quote | They heard a price and at least one time, then stopped replying | They stated a reason (use that reason) | `no-response`, `ghosted-after-quote` |
| L3 | Price | They said the price was too high, or named a cheaper option | You refused the job at their price (F4) | `price` |
| L4 | No suitable time | They wanted a day, hour or date you could not offer and did not join the waitlist | They joined the waitlist (N2) | `timing`, `timing/next-opening` |
| L5 | Booked elsewhere | They told you they chose another provider | You only suspect it (L2 or L9) | `elsewhere` |
| L6 | Cancelled before first visit | Booked, cancelled, did not rebook after one recovery attempt | They rescheduled (still Booked) | — |
| L7 | No-show | Booked, did not arrive, did not rebook after the recovery attempts | — | — |
| L8 | No longer needs it | Circumstances changed: moved, did it themselves, sold the thing | "Not right now" (N1) | — |
| L9 | Unknown | You have a real conversation on record and still cannot tell | Nobody asked. Ask first | `unknown` |
| L10 | Trust or risk concern | They voiced a worry you could not settle: safety, a bad past experience, wanting to see the place, wanting a named person | The worry was really price | `trust` |

### Nurture (exit X3): good fit, not booking now

| Code | Name | Use when | Required field |
|---|---|---|---|
| N1 | Not now, dated | They said when to check back ("after the holidays", "in spring") | Revisit date |
| N2 | Waitlist | They want a slot you do not have and agreed to be contacted when one opens | Days and times wanted |

### Not a fit (exit X2)

F1 service not offered, F2 outside service area, F3 safety, F4 economics, F5 policy refused. Definitions are unchanged from [pipeline-stages.md](pipeline-stages.md); the criteria behind them are in [qualification-criteria](../lead-qualification-and-bad-fit/qualification-criteria.md). Older tags: `not-a-fit`, `bad-fit`.

### Not a lead (exit X4), excluded from every rate

| Code | Name | Older tag |
|---|---|---|
| Z1 | Spam, vendor or sales call | — |
| Z2 | Wrong or dead number or address | `bad-number` |
| Z3 | Existing client logged by mistake | — |

## The contact-permission field

Ask in the first exchange ("Is it OK if I text you a few times about [pet]'s appointment?") and record the yes and its date. Pennsylvania requires it before you follow up beyond the first inquiry ([state laws](../calling-texting-compliance/state-laws.md)). That yes covers this request only. Nurture messages, offers and campaigns need written marketing consent ([wording](../calling-texting-compliance/consent-language-templates.md)).

Five values, kept on the person record and copied into one do-not-contact list that survives software changes:

| Value | Meaning |
|---|---|
| `OK` + date | Said yes to you checking back about this request. Not a yes to campaigns |
| `OK marketing` + date | Written marketing consent on file for the channel you use; see [tcpa-and-consent](../calling-texting-compliance/tcpa-and-consent.md) |
| `No marketing consent` | You may answer their inquiry; you may not add them to campaigns |
| `Opted out` (name the channel) | Asked to stop texts, calls or email. Older tag: `opted-out` |
| `Do not contact` | Hostile, abusive or asked for no contact at all. No channel, ever |

**A pet that is hurt, ill or has died overrides every route below:** pause or cancel all follow-up ([stopping rules](../follow-up-cadences/stopping-rules.md)). Permission overrides them too. An L3 lead with `Opted out (text)` gets no nurture texts whatever the routing table says. The nurture and reactivation columns below apply only to `OK marketing`; waitlist texts need a written yes to texts about openings. This is not legal advice; the rules are in [calling-texting-compliance](../calling-texting-compliance/_overview.md).

## Routing: what each code does next

| Code | Active follow-up | Nurture track | Reactivation campaign | First nurture contact |
|---|---|---|---|---|
| L1 No response | Finish the cadence, then stop | General | Yes | 3 weeks after the last touch |
| L2 Quiet after quote | Finish the cadence, then stop | General, with two openings in each message | Yes, high priority | 3 weeks |
| L3 Price | Stop | Value track: what is included, no discount first | Yes, low priority | 30 days |
| L4 No suitable time | Stop, offer the waitlist once | Availability track: "we now have Saturdays" | Yes, when hours or staff change | When capacity changes |
| L5 Booked elsewhere | Stop | Low frequency, two or three times a year | Yes, after 3–6 months | 90 days |
| L6 Cancelled | One recovery attempt | General | Yes | 2 weeks |
| L7 No-show | Same-day call and text, one more message | General; deposit required next time | Yes, with deposit | 2 weeks |
| L8 No longer needs it | Stop | None | No | — |
| L9 Unknown | Stop | General | Yes | 3 weeks |
| L10 Trust | Stop pushing; offer a visit or a call with the owner once | Proof track: reviews, photos, how you work | Yes | 30 days |
| N1 Not now | Stop | One dated check-in, then general | Yes | The date they gave |
| N2 Waitlist | Stop | Waitlist offers only | Not needed | When a matching slot opens |
| F1–F5 | Decline once, refer out | None (F1, F2: only if you add the service or area) | No | — |
| Z1–Z3 | None | None | No | — |

Message wording for each track is in [nurture-sequences](../lead-nurture-and-reactivation/nurture-sequences.md) and [templates](../lead-nurture-and-reactivation/templates.md); priority scoring is in [segmentation](../lead-nurture-and-reactivation/segmentation.md), where `timing` now reads L4 or N2, `not-now` reads N1, and `no-response` reads L1 or L2.

## Rules for choosing a code

1. **Stated reason beats inferred reason.** If they said "too expensive", it is L3 even if you think they were never serious.
2. **Last stated reason wins.** A lead who objected to price, accepted, then could not find a time is L4.
3. **One code only.** If two apply, take the one you could have done something about.
4. **Ask before coding L9.** The final cadence message can ask: "No problem at all. So I can close this out, was it timing, price or something else?" A one-word answer is enough.
5. **L1 and L2 are different leaks.** L1 means you never reached them (speed, missed calls). L2 means you reached them and did not close (quote delivery, follow-up). Merging them hides which one you have.
6. **Keep L9 under 15% of lost leads.** Above that, the monthly count cannot be trusted.

## Reading the monthly count

Worked example, a salon with 90 leads in a month and 41 lost (unsourced illustration):

| Code | Count | Share of lost |
|---|---|---|
| L1 No response | 14 | 34% |
| L2 Quiet after quote | 9 | 22% |
| L4 No suitable time | 6 | 15% |
| L3 Price | 4 | 10% |
| L7 No-show | 3 | 7% |
| L9 Unknown | 3 | 7% |
| L5, L10 | 1 each | 5% |

L1 plus L2 are 23 of 41. Those are reach and follow-up problems, not price problems, and the four price losses are too few to justify a discount. If better call-backs and a finished cadence convert 5 of the 23, at the canonical salon year-one value of about $322 per booked client ([standard-assumptions](../funnel-metrics-and-benchmarks/standard-assumptions.md)) that is roughly $1,610 of first-year revenue (about $675 in margin) for each month of leads.

With counts this small, only the top one or two codes mean anything; see [seasonality-and-baselines](../funnel-metrics-and-benchmarks/seasonality-and-baselines.md) before reacting to a code that moved from 2 to 5.

## How a groomer makes money with this

- Replace the closed-reason dropdown in your tracker with L1–L10, N1–N2, F1–F5 and Z1–Z3, and add a separate contact-permission column.
- Make the code required before a lead can be closed. It takes five seconds and it decides what that lead receives for the next year.
- Count codes monthly. Fix the largest one: L1 means answer and call back faster; L2 means finish the cadence; L4 means run a waitlist or change hours; L7 means reminders and deposits.
- Before any reactivation send, filter by code and permission: message only `OK marketing` + date, L2, N1 and L4 first; never F, Z, `No marketing consent`, `Opted out` or `Do not contact`.
- Once a quarter, audit 20 lost leads against the recordings, if callers were told they were recorded, or the text threads ([recorded-call-and-thread-audit](../funnel-leak-diagnosis/recorded-call-and-thread-audit.md)) to check that the codes staff choose match what actually happened.
