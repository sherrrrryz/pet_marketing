---
title: Rebooking and win-back tools — what grooming software actually offers (Dec 2026)
domain: ai
type: ai-rebooking-and-winback
angle: tools-and-vendors
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [ai-timed-triggers.md, playbook.md, by-business-type.md, ../../ai-x-pet-grooming/grooming-software-ai-features/vendor-by-vendor-feature-matrix.md, ../../ai-x-pet-grooming/grooming-software-ai-features/moego-deep-dive.md, ../../tools-landscape/grooming-software.md, ../../ai-x-marketing/ai-crm-and-marketing-automation/sms-ai-features.md, ../../build-vs-buy/decision-framework.md, ../../risks-and-compliance/tcpa-and-ai-calls-texts.md, ../../../06-skills/crm-and-automation/anthropic-small-business--reactivate.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Tools and vendors for rebooking and win-back

Checked in December 2026 against vendor help centers and pricing pages where they could be reached. Prices and features change often; confirm on the vendor's page before buying. "Not verified" means I found no public documentation, not that the feature does not exist. Ask the vendor's sales or support team the five questions at the end of this file.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## Summary

| Tool | Interval-based rebook reminder | Lapsed-client automation | Marketing texts / emails | Entry price (Dec 2026) |
|---|---|---|---|---|
| MoeGo | Yes, documented | Lapsed list, manual resend | Mass text, campaigns | $49/mo mobile Basic; rebook reminder listed under Ultimate, $159/mo per van |
| Gingr | Not verified | Not verified | Email and SMS marketing | From $100/mo on annual billing |
| DaySmart Pet | Not verified | Not verified | Email from Deluxe; text marketing from Deluxe Growth | $29/mo Basic with payments |
| Pawfinity | Not verified | Not verified | "Marketing", auto notifications, 2-way SMS | $60/mo annual (Groom & Train) |
| Square Appointments + Marketing | Fixed 3 months | Yes, fixed timing | Email and text campaigns | Marketing email from about $15/mo |
| Vagaro, GlossGenius | Vendor-described, mechanics not verified | Vendor-described | Yes | Not checked |
| Spreadsheet + LLM | Yes, you build it | Yes, you build it | Sends through another tool | $0-$20/mo |

**Before you switch any of these on:** rebook and lapsed-client messages are marketing. Send them only to clients who agreed to marketing on that channel and have not opted out; texts 10am-7pm Monday to Saturday, no legal holidays, with your business name and a STOP line.

## MoeGo

The best-documented rebook system among grooming platforms.

- **How it works.** A Rebook Reminder is sent automatically when a client is due and has no upcoming appointment. The expected date is the last completed appointment plus the client's grooming frequency. Send time can be on the expected date, 1-7 days before, or 2-4 weeks before ([MoeGo help: rebook reminders](https://help.moego.pet/en/articles/11403266-communication-rebook-reminders)).
- **Setup path (desktop).** Settings > Auto Message > Additional Reminders > Rebook Reminder. Per-client frequency: Client Profile > Settings > Service Preference. Default frequency: Settings > Client & Pet > Grooming Frequency ([MoeGo help: grooming frequency](https://help.moego.pet/en/articles/12833982-client-grooming-frequency)).
- **Limits to know.** Frequency is per client, not per pet, with a 4-week default. Clients who pass their expected date are moved to a Lapsed Clients list and are **not** messaged automatically after that; staff resend by hand, mark inactive, or dismiss. Dismissing a reminder stops it until the client completes a new appointment. (Same rebook-reminders article.)
- **What that means.** MoeGo covers layer 2 (the due reminder) once. Everything after the due date, which is the whole win-back sequence, is manual. Use the Lapsed Clients list as your weekly work queue and the sequences in [winback-sequences.md](winback-sequences.md).
- **Price.** MoeGo's pricing page showed mobile plans at Basic $49/mo, Growth $99/mo per van, Ultimate $159/mo per van, Enterprise custom, with rebook reminders and unlimited auto messages listed under Ultimate and marketing campaigns under Growth ([MoeGo pricing](https://www.moego.pet/pricing), fetched Dec 2026). The help article itself does not state a plan requirement. Salon Ultimate is $239/mo per location ([MoeGo salon pricing](https://www.moego.pet/pricing?companyType=1)). Verify your plan includes the reminder.
- **Vendor claims.** MoeGo's marketing says its CRM boosts rebookings by 30% and that 30-50% of new clients do not return after a first visit; the page gives no data or method for either ([MoeGo](https://www.moego.pet/crm-roi)). Treat as marketing.
- **AI.** The same page describes an AI scheduling engine. MoeGo's AI Receptionist is a waitlist with no price ([MoeGo](https://www.moego.pet/ai-landing), read Dec 2026).

## Gingr

- **Verified from Gingr's grooming page:** recurring reservations (a regular keeps a set slot and groomer at a set interval), automatic reservation reminders, and email and SMS marketing ([Gingr](https://www.gingrapp.com/groom)).
- **Not verified:** an automated reminder triggered by time since last groom, or a lapsed-client list. Gingr's support article on reminder emails covers upcoming bookings only ([Gingr support](https://support.gingrapp.com/hc/en-us/articles/27200238127757)).
- **Price:** plans start at $100/mo on annual billing per Gingr's pricing page; listings elsewhere show $95-$150 ([Gingr pricing](https://www.gingrapp.com/pricing), [Software Advice](https://www.softwareadvice.com/pet-grooming/gingr-profile/)).
- **AI:** Gingr's update FAQ listed natural-language AI analytics for Q2 2026 ([Gingr](https://www.gingrapp.com/gingr-software-updates-faq)). Whether it shipped and whether it can answer "who is overdue" is not verified.
- **Practical route:** put regulars on recurring reservations, and run overdue detection from an export ([ai-timed-triggers.md](ai-timed-triggers.md)), sending through Gingr's marketing tool.

## DaySmart Pet (formerly 123Pet)

- **Pricing page, Dec 2026** ([DaySmart Pet prices](https://www.daysmart.com/pet/prices/)): Basic $29/mo with DaySmart payments ($39 without), 1 user, 500 texts; Deluxe $69/$89, email marketing included, text marketing as an add-on; Deluxe Growth $149/$169 with text marketing and two-way texting; Premium $199/$219 with 2,500 texts; Premium Growth on request.
- **Verified:** automated appointment reminders on all plans; a "Client Loyalty System" from Deluxe up.
- **Not verified:** automated rebook reminders or lapsed-client campaigns. The pricing page does not mention them and no AI features are listed.
- **Practical route:** on Deluxe Growth or above, send due and win-back lists as text-marketing campaigns to opted-in clients; build the lists from an export.

## Pawfinity

- **Pricing page, Dec 2026** ([Pawfinity pricing](https://www.pawfinity.com/pricing/)): Groom & Train $60/mo billed annually or $65 monthly; Royal Package $105/$115 with up to 250 complimentary SMS credits a month. Outbound SMS is pay-per-use: $0.05 each under 500 a month, falling to $0.035 above 1,500, plus a carrier surcharge for US numbers. Inbound replies are free.
- **Verified:** Auto Notifications, 2-Way SMS Messaging, Marketing, Review Booster and "Booking Genius" are listed; recurring appointments appear in third-party listings ([Capterra](https://capterra.com/p/142461/Pawfinity/), site refused our check).
- **Not verified:** a rebook reminder tied to grooming interval, or an overdue-clients report. No AI is mentioned on the pricing page.

## Square Appointments with Square Marketing

Used by many solo and home-based groomers.

- **Lapsed-booker automation.** Square has an automated campaign for customers who have attended at least one appointment and not booked in 3 months; the 3 months counts from the last attended appointment and the email includes a booking link ([Square Community moderator reply, Mar 2025](https://community.squareup.com/t5/Square-Marketing/Lapsed-booker-automation-timing/m-p/780880)). It requires both Square Appointments and Square Marketing. Whether the 3-month period can be changed is not verified; users in the community forum have asked for more control.
- **The fit problem.** Three months is too late for a 5-week coat and about right for a short coat. Use it as a safety net, not the main reminder.
- **Rule to know.** Square's appointment confirmations and reminders are for transactional messages only; promotional wording belongs in Marketing campaigns ([Square help](https://squareup.com/help/us/en/article/6729)).
- **Price:** Square's help page lists email marketing by number of subscribed contacts, from $15/mo for up to 500; text marketing is billed separately and Square's pages disagree on the tiers ([Square help](https://squareup.com/help/article/6150)). Verify on Square's site.

## General salon platforms (Vagaro, GlossGenius, Fresha)

Vagaro's notifications page lists rebooking prompts alongside reminders ([Vagaro](https://www.vagaro.com/en-ca/pro/notifications)), and GlossGenius describes automated rebooking prompts and lapsed-client re-engagement. I found no help-center documentation of how the lapse threshold is set for either, and nothing Fresha-specific. Not verified. These are built for hair and beauty; they have no coat or breed fields, so interval logic is yours to add.

## Where grooming software is likely heading

Human-salon software already has per-client prediction. Zenoti's AI Retention Manager claims to score each guest against their own booking rhythm and give a reason for each flag ([Zenoti](https://www.zenoti.com/ai-workforce/ai-retention-manager)); Phorest's Client Reconnect sends automatic follow-ups to clients overdue for a service category ([Phorest](https://support.phorest.com/hc/en-us/articles/360017457179)). Neither publishes independent outcome data. Neither is built for groomers. They show what to ask your grooming vendor for.

## The do-it-yourself stack

| Piece | Option | Cost (Dec 2026) |
|---|---|---|
| Overdue detection | Google Sheets or Excel, formulas in [ai-timed-triggers.md](ai-timed-triggers.md) | Free |
| Detection and drafting | ChatGPT Plus, Claude Pro or Google AI Pro | About $20/mo each ([Yahoo Tech roundup, Nov 2026](https://tech.yahoo.com/ai/articles/upgrading-ai-chatbot-heres-much-090003350.html)) |
| Sending texts | Your grooming software's mass text, or a standalone SMS tool such as SimpleTexting | SimpleTexting about $39/mo for 500 credits per [Capterra](https://www.capterra.com/p/145859/SimpleTexting/pricing/) (site refused our check); verify |
| Sending email | Your grooming software or any email tool | Often included |

A standalone SMS tool means a second contact list. Opt-outs must be honored in both places, and US business texting requires carrier registration of your number and message type. See [../../risks-and-compliance/tcpa-and-ai-calls-texts.md](../../risks-and-compliance/tcpa-and-ai-calls-texts.md). Sending from your grooming software is simpler and safer when it can do the job.

## Five questions to ask any vendor

1. Can a reminder fire a set number of weeks after the last completed visit, with a different number per client or per pet?
2. Is the reminder suppressed when a future appointment exists?
3. What happens after the first reminder is ignored: is there a second step, or a list I work by hand?
4. Can I filter clients by "last visit before [date] and no future appointment" and send that group a text?
5. Do rebook messages draw on my SMS allowance, and what does each extra text cost?

A packaged way to run this from an assistant is the [reactivate skill](../../../06-skills/crm-and-automation/anthropic-small-business--reactivate.md).

## How a groomer makes money with this

1. If you are on MoeGo: set each client's grooming frequency, turn on Rebook Reminder at 7 days before expected date for clients who agreed to marketing texts and have not opted out, and work the Lapsed Clients list every Monday, texting only opted-in clients.
2. If you are on Gingr, DaySmart Pet or Pawfinity: ask support the five questions. If the answer to question 1 is no, run the weekly export and spreadsheet instead.
3. If you are on Square: turn on the lapsed-bookers email automation for subscribed clients as a 3-month safety net and handle 4-8 week dogs with your own due list.
4. Do not switch software for this feature alone. A $0 spreadsheet closes most of the gap; switching costs weeks of disruption.
5. Before paying for any add-on, compare its monthly cost with one recovered groom. A commission salon keeps about $34 of an $80 groom, so a $40-a-month tool needs a little over one extra booking a month to pay for itself.
