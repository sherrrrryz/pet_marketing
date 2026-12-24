---
title: "What Each Vendor Calls the Key Automations"
domain: pet-marketing
type: grooming-marketing-software-stack
angle: automation-names-by-vendor
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [_overview.md, automation-setup-checklist.md, grooming-software-compared.md, ../../04-ai/ai-x-marketing/ai-review-management/review-gating-audit-of-grooming-software.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# What each vendor calls the key automations

Use this beside the [setup checklist](automation-setup-checklist.md). Unless a cell says otherwise, the vendor's own help or feature page was opened on **2026-12-24**. "Not confirmed, ask the vendor" means the pages opened did not say. Menus change, so search the help site for the feature name if a path has moved.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## Quick map

| Job | MoeGo | DaySmart Pet (cloud) | Groomer.io | Square Appointments | Pawfinity |
|---|---|---|---|---|---|
| Confirmation | Appointment Booked | Appointment Scheduled | Schedule Confirmations | Confirmations and Reminders | Automated confirmations |
| Reminder | 1st, 2nd and General Reminder | Days in Advance | Appointment Reminders | Confirmations and Reminders | Automated reminders |
| Review request | Review Booster (filters by rating) | Reputation (filters by rating) | Request Reviews (filters by rating) | Not confirmed, ask the vendor | Review Booster (no filter mentioned) |
| Rebook nudge | Rebook Reminder | Remind Clients to Book Again (email) | Come-Back message | Not confirmed for a per-dog interval | Not confirmed, ask the vendor |
| Lapsed win-back | Lapsed Clients list plus Workflow | Non-Returning Clients report plus a campaign | SMS campaign: "Hasn't been groomed since" | Win Back Lapsed Customers; Lapsed Booker | Not confirmed, ask the vendor |

## MoeGo

- **Confirmation.** Settings > Auto Message (Communication). For a booking you make yourself, a window asks whether to send. Train staff to say yes each time. Accepted grooming requests from online booking send without a prompt ([MoeGo](https://help.moego.pet/en/articles/11394911-communication-set-up-auto-messages-reminders-and-replies)).
- **Reminder.** Same screen, Appointment Reminder. The 1st goes only to unconfirmed bookings, the 2nd to those still unconfirmed, and the General Reminder to everyone. Clients confirm with y, yes or confirm, and the reply must contain nothing else. Keep the {ReplyYConfirm} tag unedited ([MoeGo](https://help.moego.pet/en/articles/11403244-communication-3-types-of-appointment-reminders)).
- **Rebook nudge.** Additional Reminder > Rebook Reminder: on the expected date, 1 to 7 days before, or 2 to 4 weeks before. Frequency is set **per client, not per pet**, and starts at four weeks. "Apply to all" cannot be undone ([MoeGo](https://help.moego.pet/en/articles/11403266-communication-rebook-reminders)).
- **Win-back.** Rebook reminders stop when the date passes. The workflow guide has a recipe: message, wait, check for a booking, message again, tag. It warns against a "check every day" setting because the same people can be messaged repeatedly. Workflow texts are billed like mass texts ([MoeGo](https://help.moego.pet/en/articles/11116759-workflow-best-practices-templates-faq)). Which plans include Workflow: not confirmed, ask the vendor.
- **Opt-outs need care.** STOP removes a client from service texts, reminders included; STOPM removes marketing only. Opt-out replies do not appear in the message thread, so check the profile ([MoeGo](https://help.moego.pet/en/articles/12913745-sms-opt-out-keywords-stop-and-stopm)). Pages opened imply, but do not state, that STOP ends marketing too. Send yourself a campaign after STOP and see. If it arrives, pause campaigns.

## DaySmart Pet (cloud)

- **Confirmation and reminder.** More > Settings > E-mail & Texting > Reminders & Notifications. Text needs Twilio verification first. Reminders are set in whole days, up to seven, and go out in roughly hourly batches inside a delivery window, not at an exact time. Clients reply C to confirm or X to cancel. "Appointment Changed" sends on every ticket edit, so a staff change can text the client ([DaySmart](https://help.daysmartpet.com/en/articles/12451730-reminders-notifications)).
- **One reminder or several?** The same page says both. Not confirmed, ask the vendor. If you get one, set three days.
- **Rebook nudge.** Marketing > + > **Remind Clients to Book Again**, a recurring email campaign for clients likely due with nothing booked ([DaySmart](https://help.daysmartpet.com/en/articles/9301535-sending-an-e-mail-marketing-campaign)). How it works out "due" is not confirmed.
- **Win-back.** More > Reports > Clients > **Non-Returning Clients** lists people not seen for 90 days, with contact details ([DaySmart](https://help.daysmartpet.com/en/articles/10706735-reports-management)). Ninety days is late for a doodle and early for a short coat, so sort by breed.
- **Text campaigns.** Marketing > Text Marketing, included from Deluxe Growth. Clients must opt in themselves, and the start guide points to an opt-in email you can send ([DaySmart](https://help.daysmartpet.com/en/articles/10950426-text-marketing-start-guide-cloud)). DaySmart ended mass opt-in on February 21, 2024 ([DaySmart](https://help.daysmartpet.com/en/articles/12886734-messaging-best-practices)).

## Groomer.io

- **Messages.** Confirmations go at booking; reminders at 72, 48 or 24 hours, with confirm or cancel; pickup texts; and Come-Back messages a set number of weeks after a visit. More > Customer Engagements > **Future Messages** shows what is queued, which is the quickest audit on this page ([Groomer.io](https://help.groomer.io/unlimited-text-messages)).
- **Come-Back timing.** An FAQ describes six weeks ([Groomer.io](https://get.groomer.io/faq)). Whether it can differ by dog, and whether it skips clients already booked: not confirmed, ask the vendor.
- **Win-back.** Campaigns run on the website, not the app. Filters include "Hasn't been groomed since" a date, and zip code, which suits vans. The price shows before you approve ([Groomer.io](https://help.groomer.io/campaigns)). The page does not mention consent, so filter for it yourself.
- **Opt-out.** STOP, END, QUIT, CANCEL, UNSUBSCRIBE, UNSUB or STOP ALL, or set "Wants Automated Messages" to No in the profile ([Groomer.io](https://help.groomer.io/remove-automated-messages)). "Revoke" and "opt out", two words the [current federal rule](../marketing-compliance-and-legal/sms-tcpa.md) expects to work, are not on that list. Watch for them in the inbox.

## Square Appointments

- **Confirmation and reminder.** Appointments > Settings > Communications. If the client has not confirmed when a reminder is due, the request goes again with it ([Square](https://squareup.com/help/us/en/article/6729-customer-confirmations-with-square-appointments)).
- **Win-back.** Community answers, not official help pages, describe Marketing > Automations > Win Back Lapsed Customers with a window you choose ([Square community](https://community.squareup.com/t5/Customer-Engagement/Winback-lapsed-customers/m-p/807680)), and a Lapsed Booker email three months after the last attended visit ([Square community, March 2025](https://community.squareup.com/t5/Customer-Engagement/Lapsed-booker-automation-timing/m-p/780880/highlight/true)). Three months is far too late for a six-week dog. Set 50 days if your screen allows it.

## Pawfinity, PetLinx and Gingr

- **Pawfinity** describes automatic confirmations and reminders by text and email, and two-way texting with free inbound messages ([Pawfinity](https://www.pawfinity.com/features/automated-2-way-dynamic-sms-notifications-email-notifications/)). Review Booster sends requests automatically or by hand, links to any site you choose, and lets you flag clients to skip ([Pawfinity](https://www.pawfinity.com/features/review-booster/)). No star filter is mentioned. Do not use the skip flag on people you expect to be unhappy: that is filtering by hand.
- **PetLinx** describes automated appointment reminders and scheduled text and email campaigns ([PetLinx](https://petlinx.com/marketing-solutions/)). Overdue nudges and review requests: not confirmed, ask the vendor.
- **Gingr** sets reminders per reservation type, in minutes before the start, and the number must be more than 120 ([Gingr support](https://support.gingrapp.com/hc/en-us/articles/27841774951181-Set-Up-Reminder-SMS-How-To), search summary, page not opened). Seventy-two hours is 4,320 minutes. A grooming rebook trigger: not confirmed, ask the vendor.

## Where every system leaves a gap

| Gap | Seen in | Cover it with |
|---|---|---|
| Nudges stop once overdue | MoeGo | Monday lapsed list or a workflow |
| Interval is per client | MoeGo | The shorter dog's interval, plus a note |
| Fixed lapsed window | DaySmart (90 days), Square Lapsed Booker (3 months) | Weekly manual filter for short-interval coats |
| Public link held back from low raters | MoeGo, DaySmart, Groomer.io | Plain message with the link to everyone |
| Opt-out hidden from the thread | MoeGo | Check profiles before a campaign |

## How a groomer makes money with this

1. Open your vendor's row and switch on every job that is available and off, with two exceptions: leave off a review request that hides the public link from low raters, and send nudges and win-backs only to clients with marketing consent.
2. Send the "not confirmed" items to support as one email and keep the answer.
3. Cover the gap table by hand each Monday. Five extra visits a month, from dogs that would not have come back unprompted, is 60 a year. After groomer pay that is $2,295 in a commissioned salon, $6,375 in a van ([inputs](../marketing-metrics-and-benchmarks/ltv-and-cac-worked-examples.md); count assumed).
