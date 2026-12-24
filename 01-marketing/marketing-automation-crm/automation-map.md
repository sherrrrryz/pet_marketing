---
title: Automation Map — Every Trigger and the Message It Sends
domain: marketing
type: marketing-automation-crm
angle: automation-map
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [./data-hygiene-and-fields.md, ./booking-software-as-crm.md, ./integrations-and-zapier.md, ./lead-pipeline.md, ./scripts-and-templates.md, ../email-sms-marketing/core-automated-flows.md, ../email-sms-marketing/scripts-and-templates.md, ../booking-funnel/reminders-and-confirmations.md, ../booking-funnel/missed-calls-and-speed-to-lead.md, ../booking-funnel/waitlist-and-gap-filling.md, ../booking-funnel/new-client-intake.md, ../booking-funnel/deposits-and-card-on-file.md, ../retention-loyalty-memberships/rebooking-systems.md, ../retention-loyalty-memberships/membership-design.md, ../retention-loyalty-memberships/no-show-and-cancellation-policy.md, ../lapsed-customer-reactivation/win-back-sequences.md, ../reviews-reputation/review-request-system.md, ../referrals-word-of-mouth/asking-for-referrals.md, ../legal-compliance/tcpa-sms-and-calls.md, ../../04-ai/no-code-workflows/]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Automation Map

One table of every automated (or should-be-automated) message across the client lifecycle. This file is an **index and a control sheet**: it says what fires, when, to whom, and what must stop it. The wording, timing evidence and sequence design for each row live in the linked owner file. Timings shown are the owner file's defaults or starting points (unsourced estimates unless the owner file sources them).

**How to use it:** print it, add a column "On / Off / Manual / Not possible in my software", and fill it in with the software open. Then build in the priority order at the bottom.

**Consent column:** T = transactional/informational (relates to an appointment or purchase the client made; the client gave you the number for this). M = marketing (texts need written marketing consent: a ticked box, initials or a keyword text, with the date). OK = a new inquirer who said yes to a follow-up. I = internal (goes to staff). **Every M and OK row goes out only 10am-7pm in the client's time zone, Monday to Saturday, never on a legal holiday.** Every row obeys the [global rules](#global-rules-apply-to-every-row) and the [hard stop for a pet that has died](#hard-stop-when-a-pet-has-died). The T/M split here is a practical working rule, not a legal ruling; rebook prompts are treated as M to be safe. See [../legal-compliance/tcpa-sms-and-calls.md](../legal-compliance/tcpa-sms-and-calls.md) and [../legal-compliance/can-spam.md](../legal-compliance/can-spam.md) (US; Canada: [../legal-compliance/canada-casl.md](../legal-compliance/canada-casl.md)). Not legal advice.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## Stage 1 — Lead (asked, not booked)

| ID | Trigger | Condition | Action / message | Channel | Consent | Stops when | Owner file |
|---|---|---|---|---|---|---|---|
| L1 | Inbound call missed | Business hours or after | Text-back within about a minute with a question, "If your pet is hurt or unwell, call a vet now", and a booking link only if it asks bites, health, age and vaccines before showing times | SMS | T (reply to their inquiry) | They reply or book | [missed-calls-and-speed-to-lead](../booking-funnel/missed-calls-and-speed-to-lead.md) |
| L2 | Web form, DM or GBP message received | — | Instant acknowledgment that says "If your pet is hurt or unwell, please call your vet now, don't wait for us" and asks bites, health, age, vaccines and mats before any time; create lead record | Same channel | T | — | [lead-pipeline](./lead-pipeline.md), [dm-to-booking](../organic-social-short-video/dm-to-booking.md) |
| L3 | New lead created | — | Alert owner / front desk with name, dog, phone | Push or SMS to staff | I | — | [lead-pipeline](./lead-pipeline.md) |
| L4 | Lead answered or quoted, not booked | They said OK to a follow-up; a person has cleared their answers on bites, health, age and vaccines; +4 hours same day, then day 2 | Follow-up 1 and 2, each with a specific opening. Answers missing: ask those questions, name no time. Pet hurt or unwell: no follow-up | SMS | OK. In Pennsylvania the yes is required for a new inquiry; ask everywhere. Keep it about their request | Booked, replied no, or STOP | [missed-calls-and-speed-to-lead](../booking-funnel/missed-calls-and-speed-to-lead.md) (follow-up cadence) |
| L4b | Lead still open after day 2 | Stage = nurture | One check-in at about 3 weeks, one at the next seasonal moment, then close | SMS | M | Booked, no, or STOP | [lead-pipeline](./lead-pipeline.md) |
| L5 | Online booking started, not finished | 1-2 hours | "Still want to book?" nudge, with "If your pet is hurt or unwell, please call your vet now, don't wait for us". The form asks the safety questions before it shows a time | SMS or email | OK, if the form said you would follow up by that channel; otherwise do not send | Booking completed | [core-automated-flows](../email-sms-marketing/core-automated-flows.md) flow 7, [online-booking-ux](../booking-funnel/online-booking-ux.md) |
| L6 | Joined waitlist | — | Confirmation of place, how offers work, and that each offer asks about health and bites first. Hurt or unwell pet: call a vet, do not wait for a spot | SMS | T | — | [waitlist-and-gap-filling](../booking-funnel/waitlist-and-gap-filling.md) |

## Stage 2 — Booked, before the visit

| ID | Trigger | Condition | Action / message | Channel | Consent | Stops when | Owner file |
|---|---|---|---|---|---|---|---|
| B1 | Appointment created | New pet: only after a person has cleared the answers on bites, health, age and vaccines. Until then, "request received" | Confirmation with date, time, address/arrival window, policy link | SMS + email | T | — | [reminders-and-confirmations](../booking-funnel/reminders-and-confirmations.md) |
| B2 | Appointment created | New client | Intake form + vaccination upload request. The visit stays a request until a person has read both | SMS + email | T | Form complete | [new-client-intake](../booking-funnel/new-client-intake.md) |
| B3 | 72 hours before | Intake or vaccine proof missing | Reminder to complete, saying the visit is not confirmed until you have both; staff task at 48 hours | SMS | T | Form complete | [new-client-intake](../booking-funnel/new-client-intake.md) |
| B4 | Appointment created | New client, or `no_show_count` ≥ your threshold | Deposit / card-on-file request | SMS link | T | Paid or card saved | [deposits-and-card-on-file](../booking-funnel/deposits-and-card-on-file.md) |
| B5 | 48 h and 24 h before | — | Reminder asking for a C / R reply and "any change in health, or any bite, since last time?", with "If your pet is hurt or unwell, call your vet; no charge". A person reads each answer | SMS (email backup) | T | Confirmed or cancelled | [reminders-and-confirmations](../booking-funnel/reminders-and-confirmations.md) |
| B6 | 24 h before | Not confirmed | Task: call the client; release rule per policy | Task | I | Confirmed | [reminders-and-confirmations](../booking-funnel/reminders-and-confirmations.md) (unconfirmed-appointment rule) |
| B7 | Appointment cancelled | Slot within your fill window | Offer the slot to waitlist / flexible list, only pets already cleared on bites, health, age and vaccines; first reply that says "no change in health, no bite" wins | SMS | M unless they joined a waitlist for exactly this | Slot filled | [waitlist-and-gap-filling](../booking-funnel/waitlist-and-gap-filling.md) |
| B8 | Marked no-show | A person has checked that the pet is not ill, hurt or dead | Same day: "Is everything all right? If {pet} is unwell, please call your vet." No fee and no rebook link. Any fee comes later, from a person, with the date the client agreed and a reply-by date | SMS | T | — | [no-show-and-cancellation-policy](../retention-loyalty-memberships/no-show-and-cancellation-policy.md) |
| B9 | Vaccine expiry within 30 days | Vaccine required by you or your state/locality | "Rabies proof expires on {date}" | Email or SMS | T | Updated | [new-client-intake](../booking-funnel/new-client-intake.md) |

## Stage 3 — Day of visit

| ID | Trigger | Condition | Action / message | Channel | Consent | Stops when | Owner file |
|---|---|---|---|---|---|---|---|
| V1 | Groomer en route | Mobile only | ETA / on-my-way | SMS | T | — | [by-business-type](./by-business-type.md), [booking-funnel by-business-type](../booking-funnel/by-business-type.md) |
| V2 | Groom marked complete | Salon / home | Ready for pickup, optional photo | SMS | T | — | [reminders-and-confirmations](../booking-funnel/reminders-and-confirmations.md), [moments-of-delight](../customer-experience-service-recovery/moments-of-delight.md) |
| V3 | Checkout | Add-on recommended, not bought | Tag for next-visit suggestion (no message today) | Field update | I | — | [add-on-menu-design](../upsell-cross-sell-average-ticket/add-on-menu-design.md) |
| V4 | Payment taken | — | Receipt with next appointment date, or, if none, a rebook link that asks about health and bites first | Email / SMS | T | — | [rebooking-systems](../retention-loyalty-memberships/rebooking-systems.md) (Net 1 and 2) |

## Stage 4 — After the visit

| ID | Trigger | Condition | Action / message | Channel | Consent | Stops when | Owner file |
|---|---|---|---|---|---|---|---|
| P1 | Visit completed and paid | Has not reviewed you; not asked in the last 6 months; no open complaint, and no pet hurt or unwell | Review request, about two hours after pickup, or the next allowed morning if that falls after 7pm | SMS or email | M for texts. Ask everyone, no rating gate, and do not suggest what to write | Review left | [review-request-system](../reviews-reputation/review-request-system.md) |
| P2 | First visit completed | — | Welcome / second-visit flow | Email + SMS | M | Second visit booked | [core-automated-flows](../email-sms-marketing/core-automated-flows.md) flow 3 |
| P3 | Reply contains a complaint, or low internal rating | — | Alert owner within minutes; pause P1 and P4 for this client. Pet hurt or unwell: a person tells them to go to a vet now, then the owner phones and calls the insurer | Task | I | Resolved | [service-recovery](../customer-experience-service-recovery/service-recovery.md) |
| P4 | Third completed visit, or positive review left | Not asked in 6 months | Referral ask with the client's code or link | SMS / email | M | — | [asking-for-referrals](../referrals-word-of-mouth/asking-for-referrals.md) |
| P5 | Referred friend completes first visit | `referred_by_client_id` set | Thank-you + reward notice to referrer | SMS | T (their reward) | — | [tracking-referrals](../referrals-word-of-mouth/tracking-referrals.md) |

## Stage 5 — Keeping the cycle

| ID | Trigger | Condition | Action / message | Channel | Consent | Stops when | Owner file |
|---|---|---|---|---|---|---|---|
| R1 | `last_visit_date` + `target_interval_weeks` (minus lead time) | No future appointment | Rebook prompt with two specific openings and "any change in health, or any bite, since last time?" | SMS, email backup | M | Booked | [rebooking-systems](../retention-loyalty-memberships/rebooking-systems.md) (Net 3), [core flows](../email-sms-marketing/core-automated-flows.md) flow 2 |
| R2 | Cycle ratio 1.25-2.0 | No future appointment | Overdue sequence A, no offer | SMS + email | M | Booked / STOP | [win-back-sequences](../lapsed-customer-reactivation/win-back-sequences.md) A |
| R3 | Cycle ratio 1.25+ after a single visit | One completed visit only | One-and-done sequence D | SMS + email | M | Booked | [win-back-sequences](../lapsed-customer-reactivation/win-back-sequences.md) D |
| R4 | Cycle ratio 2.0-4.0 | `value_tier` A → call task instead, unless they opted out | At-risk sequence B | SMS / email / call | M | Booked / reason logged | [win-back-sequences](../lapsed-customer-reactivation/win-back-sequences.md) B |
| R5 | Cycle ratio > 4.0 or 12+ months | — | Lost sequence C, then set `status = lapsed` and stop | Email / mail | M | One attempt done | [win-back-sequences](../lapsed-customer-reactivation/win-back-sequences.md) C, [win-back-offers](../lapsed-customer-reactivation/win-back-offers.md) |
| R6 | Pet birth month; first-visit anniversary; Nth visit | Pet active | Milestone message | Email (SMS optional) | M | — | [core flows](../email-sms-marketing/core-automated-flows.md) flow 8 |
| R7 | Loyalty threshold reached | — | "You've earned {reward}" | SMS / email | T for the balance; M if it pushes a booking | Redeemed | [loyalty-programs](../retention-loyalty-memberships/loyalty-programs.md) |
| R8 | Package balance = 1, or bonus ends within 30 days (paid visits do not expire) | — | Balance / bonus notice | Email / SMS | T for the balance; M if it sells the next package | Renewed | [prepaid-packages-and-gift-cards](../retention-loyalty-memberships/prepaid-packages-and-gift-cards.md) |
| R9 | Membership renewal upcoming | Where your state requires notice | Renewal notice with cancel instructions | Email | T (often legally required) | — | [membership-design](../retention-loyalty-memberships/membership-design.md), [auto-renewal law](../legal-compliance/gift-card-and-membership-auto-renewal-law.md) |
| R10 | Membership payment failed | — | Dunning: day 0, 3, 7; then pause and task | Email + SMS | T | Paid | [membership-design](../retention-loyalty-memberships/membership-design.md) |
| R11 | Member has unused monthly benefit by day 20 | — | "Your bath is waiting", plus "any change in health, or any bite, since last time?", your shop name and STOP line | SMS | M, to be safe | Booked | [membership-design](../retention-loyalty-memberships/membership-design.md) |
| R12 | Client's cycle lengthens two visits running | — | Tag for a frequency conversation at next checkout | Field / task | I | — | [frequency-upsell](../upsell-cross-sell-average-ticket/frequency-upsell.md), [churn-diagnosis](../retention-loyalty-memberships/churn-diagnosis.md) |

## Broadcasts (started by a person, not a trigger)

| ID | Occasion | Segment | Owner file |
|---|---|---|---|
| C1 | Last-minute opening, asking "any change in health, or any bite, since last time?" | `flexible_short_notice` = yes **and** written marketing consent, matching size/zone | [waitlist-and-gap-filling](../booking-funnel/waitlist-and-gap-filling.md) |
| C2 | Monthly newsletter | Email consent | [email-newsletter](../email-sms-marketing/email-newsletter.md) |
| C3 | Holiday booking window opens | Active clients, members first | [seasonal-promotional-calendar](../seasonal-promotional-calendar/holiday-and-event-calendar.md) |
| C4 | Price increase notice | All active, 30+ days ahead | [price-increase-playbook](../offers-pricing-psychology/price-increase-playbook.md) |
| C5 | One-time database reactivation | Lapsed backlog, minus opt-outs and pets that have died. Texts only with written marketing consent | [database-reactivation-campaign](../lapsed-customer-reactivation/database-reactivation-campaign.md) |

## Housekeeping automations (no client message)

| ID | Trigger | Action |
|---|---|---|
| H1 | STOP or any other request to stop, by any route | Set the opt-out date the same day; end all marketing texts **and calls** in every tool that sends ([integrations-and-zapier](./integrations-and-zapier.md) recipe 5) |
| H2 | Text failed or email hard-bounced | Flag record; task to correct at next contact |
| H3 | Pet marked deceased | Run the [hard stop](#hard-stop-when-a-pet-has-died) the same hour |
| H3b | Client moved away | Remove from all marketing flows; set `status = moved` |
| H4 | New client created | Copy to email tool / accounting if those are separate |
| H5 | Weekly, fixed day | Digest to owner: new leads, unbooked leads, due-not-booked count, failed messages ([../../04-ai/no-code-workflows/weekly-report.md](../../04-ai/no-code-workflows/weekly-report.md)) |

## Global rules (apply to every row)

1. **Suppress first.** Before any M or OK message: no consent on file? opted out? pet deceased, ill or hurt? `do_not_contact`? open complaint? For rebook and win-back rows: already has a future appointment? If any is true, do not send.
2. **One marketing message per household per day,** and a weekly cap; frequency budget in [../email-sms-marketing/frameworks.md](../email-sms-marketing/frameworks.md).
3. **Hours.** Marketing texts and follow-ups go out 10am-7pm in the recipient's time zone, Monday to Saturday, never on a legal holiday. That fits every federal and state window checked in the [texting-law file](../legal-compliance/tcpa-sms-and-calls.md). A message that comes due outside those hours waits. A direct reply to someone who just contacted you, such as the missed-call text-back, may go out at once.
4. **Every flow has an exit.** Booking, a "no" and any stop request all end it. Marketing texts carry your business name and "Reply STOP to opt out". Seven words must work: stop, quit, end, revoke, opt out, cancel, unsubscribe. So must a plain "please stop texting me", written or spoken.
5. **Replies reach a human.** An automation that sends from a number nobody reads is a complaint generator.
6. **A-tier clients get a task, not a robot,** once they are overdue. Check the opt-out first: STOP to a marketing text ends marketing calls too.
7. **No promotion inside a T message.** "Reminder: Tuesday 10am. PS 20% off nails" is marketing.

## Hard stop when a pet has died

Anyone who hears the news does this before the next client. Do not leave it for the end of the day: a birthday or "due" text may already be queued.

1. Mark the **pet** deceased, not only the client. Menus differ; see [what each platform documents](./booking-software-as-crm.md#stop-rules-what-the-help-pages-say).
2. Cancel the pet's future appointments **without** sending the automatic cancellation text. Remove it from standing appointments and the waitlist.
3. Open the queue of scheduled messages and delete anything naming the pet: reminders, rebook prompts, vaccine notices, birthday, review request, win-back.
4. Do the same in every other tool that sends: email platform, review tool, spreadsheet, postcard list.
5. Stop membership or package billing for that pet. The owner decides on refunds of unused visits, and offers rather than waits to be asked.
6. **Another pet at home?** Keep its appointment reminders, and check that they still send. Pause marketing to the household for 30 days (our judgment, not a legal rule).
7. **No other pet?** Stop all marketing for good.
8. A person calls or writes a card. Never automate condolences. Words: [scripts-and-templates.md](./scripts-and-templates.md).

If your software cannot stop messages by pet, do not run birthday or "due" messages in it. Test the stop with a fake pet every month ([test 1](./first-five-automations.md)).

## Build order

| Priority | Rows | Why |
|---|---|---|
| 1 | H1, H2, H3 | The stops. Nothing else is safe without them |
| 2 | B1, B5, B6 | Protects appointments already sold |
| 3 | L1, L3, L4 | Stops paying for leads that leak |
| 4 | R1, V4 | The rebook prompt |
| 5 | P1, P3 | Reviews with a complaint circuit-breaker |
| 6 | P2, R2, R3 | Second visit and overdue recovery |
| 7 | Everything else | As plan tier and time allow |

## How a groomer makes money with this

- Audit in one sitting, then build the first five with the [setup checklist and tests](./first-five-automations.md). Which file counts the money from each row: [revenue-impact.md](./revenue-impact.md).
- Use the "Not possible in my software" column as a shopping list when comparing platforms in [booking-software-as-crm.md](./booking-software-as-crm.md).
- Run impossible rows manually on a fixed day (a Monday due-list text takes ten minutes) rather than skipping them. Hand-sent texts follow the same rules: written marketing consent, a STOP line, 10am to 7pm.
- Add the suppression checks before adding more messages; one "we miss you" to a client booked for Friday, or one birthday text for a dog that died, can cost you the household.
