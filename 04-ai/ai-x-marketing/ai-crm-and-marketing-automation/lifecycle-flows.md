---
title: Lifecycle flows for a grooming business — the eight automations and how AI builds them
domain: ai
type: ai-crm-and-marketing-automation
angle: lifecycle-flows
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [_overview.md, playbook.md, prompts-and-templates.md, metrics-and-revenue-impact.md, ../../ai-x-pet-marketing/ai-rebooking-and-winback/_overview.md, ../../ai-x-pet-marketing/ai-pet-lifecycle-marketing/_overview.md, ../../no-code-workflows/rebooking-reminder.md, ../../../01-marketing/email-sms-marketing/core-automated-flows.md, ../../../03-pet-marketing/reminders-email-sms-winback/reminder-sequences.md, ../../../02-pet-grooming/no-shows-deposits/reminder-cadence.md, ../../../05-lead-conversion/general/follow-up-cadences/fundamentals.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Lifecycle flows: the eight automations and how AI builds them

A flow is a trigger plus waits plus messages plus exit rules. This file maps the eight flows across a grooming client's life, says which system should run each, and shows how to get AI to draft them without producing junk. Message wording for rebooking and win-back is in [ai-rebooking-and-winback](../../ai-x-pet-marketing/ai-rebooking-and-winback/_overview.md); reminder timing is in [reminder-cadence](../../../02-pet-grooming/no-shows-deposits/reminder-cadence.md). This file is the wiring diagram.

Why flows first: in vendor benchmark data automated messages earn far more per send than broadcasts. Omnisend's dataset shows automated emails converting at 1.49% against 0.08% for campaigns ([Omnisend benchmarks](https://www.omnisend.com/blog/email-marketing-benchmarks/?bbpage=1), ecommerce data, vendor source). The direction holds for services: a message tied to the dog's due date is more relevant than a monthly blast.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## The map

| # | Flow | Trigger | Messages | Runs in | Priority |
|---|---|---|---|---|---|
| 1 | New-lead nurture | Form, DM, missed call or quote with no booking | 4 over 7 days | Marketing layer or lead inbox | High if 20+ leads a month |
| 2 | Pre-first-visit onboarding | First appointment booked | 2-3 before the visit | Grooming software | High |
| 3 | First-visit follow-up | First groom completed | 3 over 10 days | Grooming software | Highest |
| 4 | Rebook nudge | Days since last groom reaches the dog's interval, no future appointment | 2-3 over 14 days | Grooming software | Highest |
| 5 | Lapsed win-back | 1.5x to 2x the interval passed, no future appointment | 3 over 21 days | Grooming software or export + email tool | High |
| 6 | Review and referral ask | Every completed groom, happy or not | 1-2 | Grooming software or review tool | Medium |
| 7 | Seasonal and add-on | Calendar date or coat type | 1-2 per season | Email tool | Medium |
| 8 | Pet milestones | Birthday, gotcha day, puppy turning 6 months, senior at 8 years | 1 each | Either | Low |

Appointment reminders and deposit requests are transactional, not marketing, and belong in the grooming software with their own opt-out status (see [tcpa-and-ai-calls-texts](../../risks-and-compliance/tcpa-and-ai-calls-texts.md)).

## Flow specifications

Each spec lists trigger, exits, steps and the one number to watch. "T" is the trigger time. Two rules apply to every flow and are checked again before each message, not only at the trigger. Stop on an opt-out, a pet's death, or an open injury or complaint. Send texts that invite a booking (flow 3 from the second message, and 4, 5, 7 and 8) only to clients who agreed to marketing texts, 10am-7pm Monday to Saturday, no legal holidays; everyone else gets the email.

### 1. New-lead nurture

- **Trigger:** inquiry recorded with no appointment. **Exit:** books, says no, replies STOP, or reports a hurt or ill pet (a person phones them; no openings or sales messages).
- **Steps:** T+1 min text ("Suds & Tails here, thanks for reaching out about [pet]. What breed and age, when was the last groom, are vaccines current, and any bites or health problems? If [pet] is hurt or ill, please call your vet now. OK to text you openings? Reply STOP to opt out."). T+4 h, only after a yes and once a person has read those answers, text with two specific openings. T+2 days email with photos, price range, what the first visit includes. T+7 days, only after a yes, last text ("Should I keep a spot open or close this out?").
- **Watch:** lead-to-book rate. Speed matters most; detail in [speed-to-lead](../../../05-lead-conversion/general/speed-to-lead/).
- **Consent note:** one reply to an inquiry is fine. A yes to "OK to text you openings?" covers this inquiry, not future promotions; those need the full written opt-in. No answer: use email or a personal call.

### 2. Pre-first-visit onboarding

- **Trigger:** first appointment created. **Exit:** cancellation.
- **Steps:** immediately, confirmation with address, parking, vaccine requirement and deposit policy. T-3 days, intake form link and "what to expect" (matting policy, time needed). T-1 day, normal reminder with "If [pet] is ill or hurt, call your vet and tell us; no fee."
- **Watch:** first-visit no-show rate. This flow replaces a 5-minute phone call per new client.

### 3. First-visit follow-up

- **Trigger:** first groom marked complete. **Exit:** second appointment booked.
- **Steps:** T+3 h text with thanks and a photo if you take one. T+2 days text asking how the dog is doing and offering the recommended next date ("[Pet]'s coat does best every 6 weeks, which lands on Thu Feb 11. Want 10am? Any change in health, or any bite, since the groom? We'll confirm once you reply. If [Pet] is unwell, please call your vet. Suds & Tails. Reply STOP to opt out"). T+10 days email explaining the maintenance schedule and any new-client rebook incentive.
- **Watch:** first-to-second visit rate. The first groom is usually where most clients are lost (unsourced estimate; no measured rate exists). This is likely the highest-value flow for a business with open capacity.

### 4. Rebook nudge

- **Trigger:** last groom date + interval - 10 days, and no future appointment. **Exit:** books.
- **Steps:** text with one specific slot. +4 days text with two other slots. +10 days email with a link to self-book. Before confirming a reply, ask "any change in health, or any bite, since last time?"
- **Watch:** percent of nudged clients who book within 14 days. Checkout rebooking is still better than any nudge; a groomer newsletter puts a healthy at-checkout rebook rate above 70% and under 50% as a warning sign ([The Daily Groomer](https://thedailygroomer.beehiiv.com/p/stop-asking-clients-to-rebook-do-this-instead)). The nudge catches the rest.

### 5. Lapsed win-back

- **Trigger:** 1.5x interval passed with no future appointment (about 9 weeks for a 6-week dog). **Exit:** books or opts out. After the flow, tag as dormant and stop.
- **Steps:** text with a simple check-in, a slot and "Any change in health, or any bite, since last time?" Confirm only after the answer. +7 days email with a reason to return (new groomer, new hours, a coat-condition note). +21 days final text, with an offer only if you have slots to fill. Offer design is in [offer-strategy](../../ai-x-pet-marketing/ai-rebooking-and-winback/offer-strategy.md).
- **Watch:** reactivation rate and whether reactivated clients come back a second time.

### 6. Review and referral ask

- **Trigger:** every completed groom. **Exit:** review left, or asked in the last 6 months.
- **Steps:** T+2 h text to clients who opted in to texts, email to the rest, with the same direct review link for all. One reminder at T+3 days. A referral mention goes in a separate message.
- **Rules:** never screen by mood, rating or complaint, and never pay for a review. If someone leaves upset, call them yourself first; fixing the problem is the only legitimate filter. A short pause while a dispute is open is fine, but they still get the ask afterwards; see [ftc-reviews-and-endorsements](../../risks-and-compliance/ftc-reviews-and-endorsements.md).

### 7. Seasonal and add-on

- **Trigger:** date and segment. Examples: de-shed for double-coated breeds in March and September; holiday booking opens on Oct 15; paw balm in January in cold states.
- **Steps:** one email, one text to SMS opt-ins who did not open (if your tool supports it).
- **Watch:** bookings and add-on revenue against the same weeks last year. Send only when you have capacity.

### 8. Pet milestones

- **Trigger:** birthday or age. One friendly message; a free add-on works better than a discount (unsourced estimate). Low revenue, high goodwill. Skip until flows 2-5 run cleanly.

## Which system should run which flow

| Condition | Run it in |
|---|---|
| Trigger depends on appointment status or last-groom date | Grooming software. A sync delay in an outside tool causes nudges to people who just booked |
| Trigger is a lead event before any booking | Lead inbox or CRM ([all-in-one-smb-crms.md](all-in-one-smb-crms.md)) |
| Message is long, designed, or needs images | Email tool |
| You need per-flow revenue reporting your grooming software lacks | Outside tool fed by a nightly sync or [Zapier / Make recipe](../../no-code-workflows/rebooking-reminder.md) |

## Suppression and frequency rules (set these before launch)

- [ ] Texts in flows 3 (from the second message), 4, 5, 7 and 8 invite a booking, so they are marketing: opted-in clients only, with your business name and "Reply STOP to opt out". Everyone else gets the email version unless they unsubscribed; in Canada, email needs consent too.
- [ ] Nobody with a future appointment receives flows 4 or 5.
- [ ] Nobody receives two marketing texts in one day or more than four in a month (house rule; some states cap texts by law, see [deliverability-and-consent.md](deliverability-and-consent.md)).
- [ ] Do-not-rebook, open-injury and open-complaint flags stop everything except direct replies. A deceased-pet flag stops every message about that pet; reminders for other pets in the home continue.
- [ ] A household with two dogs gets one combined message, not two.
- [ ] Marketing texts send 10am-7pm local time, Monday to Saturday, never on legal holidays.
- [ ] If the tool supports a holdout, leave some eligible clients out so you can measure lift ([how many](metrics-and-revenue-impact.md)).

The deceased-pet flag deserves a process. A birthday text for a dog that died is the most damaging automated message a groomer can send. Give staff a one-tap way to set it.

## How AI builds a flow, properly

Built-in flow generators (available in various forms in GoHighLevel, HubSpot, Klaviyo and Mailchimp; exact capability varies by plan — unverified, check vendor site) produce a working skeleton with generic copy. The reliable method is a general chat assistant plus your facts:

1. Paste your facts: services, prices, intervals by coat type, hours, policies, voice sample.
2. Paste the flow spec from this file.
3. Ask for the messages with character counts, merge fields in your tool's syntax, and exit rules restated.
4. Ask the model to critique its own draft against a checklist: one ask per message, under 155 characters per text, business name and STOP line present, no invented prices, no medical claims.
5. Paste into the tool, send to yourself and one staff member, click every link.

The full prompt is in [prompts-and-templates.md](prompts-and-templates.md). Budget 30-45 minutes per flow (unsourced estimate).

## Build order

| Week | Flow | Why first |
|---|---|---|
| 1 | 3 first-visit follow-up | Stops the biggest leak |
| 1 | 4 rebook nudge | Largest volume |
| 2 | 5 lapsed win-back | One-time cash from the back list, then steady |
| 3 | 2 onboarding, 6 review ask | Fewer no-shows, more new clients |
| 4 | 1 lead nurture | Only if lead volume justifies it |
| Later | 7, 8 | Polish |

## How a groomer makes money with this

- **Flow 3:** a 3-groomer salon with 40 new clients a month that lifts first-to-second visit from 50% to 60% keeps 4 more clients a month. At $78 a groom and 7 visits a year, each is worth about $546 a year, so each month's cohort adds roughly $2,180 of annual revenue, about $940 of contribution at 43% (unsourced estimate, assumptions stated).
- **Flow 4:** if 120 clients a month reach their due date unbooked and the nudge books 20% of them 2 weeks sooner than they would have come on their own, that compresses intervals and adds about 24 grooms' worth of earlier revenue a month; count only a third as truly incremental, about 8 grooms: $624 of revenue, about $270 kept (unsourced estimate).
- **Flow 5:** a first pass over 400 lapsed contacts at a 6% reactivation rate returns 24 clients, about $1,870 in first visits before repeat business. Count two-thirds as clients who would not have come back alone: 16 clients, $1,250 of revenue, about $540 kept (unsourced estimate; compare with benchmarks in [metrics-and-benchmarks](../../ai-x-pet-marketing/ai-rebooking-and-winback/metrics-and-benchmarks.md)).
- **Mobile groomer at $110 a groom:** the same flows matter mainly for route density. One recovered client in an existing zone adds about $94 a visit after fuel and supplies, with almost no added drive time.
