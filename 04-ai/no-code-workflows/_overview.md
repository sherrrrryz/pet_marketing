---
title: No-code workflows - overview and map
domain: ai
type: no-code-workflows
angle: overview
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [setup-and-tools.md, sms-consent-capture.md, missed-call-text-back.md, review-request-and-reply.md, rebooking-reminder.md, lead-form-to-booking.md, social-content-pipeline.md, weekly-report.md, new-client-welcome-sequence.md, winback-lapsed-clients.md, no-show-backfill-waitlist.md, vaccine-expiry-reminder.md, birthday-and-gotcha-day.md, groom-notes-by-voice.md, inbox-triage-assistant.md, make-and-n8n-builds.md, assistant-only-versions.md, grooming-software-integration-access.md, troubleshooting-and-maintenance.md, ../risks-and-compliance/, ../tools-landscape/, ../prompt-library/, ../cost-and-roi/, ../adoption-roadmap/, ../build-vs-buy/, ../data-and-integrations/]
sourcing: mixed
last_updated: 2026-12-24
---

# No-code workflows - overview and map

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## What this type is

Thirteen automations a grooming business owner can build (seven core ones, then six to add later) without writing code, using tools that cost about $50 a month in total: a business phone line (Quo, formerly OpenPhone), an automation platform (Zapier, with notes for Make and n8n), a Google Sheet, Gmail, and an AI step that writes or sorts text. Each workflow has its own file with the same sections: what it does, what you need and what it costs (prices dated Dec 2026), numbered build steps using the real menu and action names, the prompts, a test plan, monthly cost, failure points, worked dollar math, and a manual version that needs no automation at all.

Supporting files cover setup, text consent, which grooming software can feed these automations, how to keep them running, Make and n8n builds, and a version that needs only a chat assistant.

## Why it matters for grooming revenue

A groomer's hands are busy for most of the working day. The money lost in a grooming business is mostly lost in the gaps: the call that rang out, the new client who was never told when to come back, the regular who drifted from six weeks to ten, the web inquiry answered the next morning. None of these needs judgment; each needs a short message sent at the right moment, every time. That is the kind of work automations do well.

Rough monthly value of the seven core workflows for an owner who grooms alone at a $75 average ticket and keeps about $70 of it after supplies and card fee, using the assumptions stated in each file (unsourced estimates; replace them with your own counts). A salon paying commission keeps about $32 a groom, so halve these. All of them need open slots.

| Workflow | What it recovers | Kept per month | Monthly running cost |
|---|---|---|---|
| Missed-call text-back | About 8-9 bookings from unanswered calls | about $610 | $20-$51 |
| Rebooking reminder | About 12 more bookings from due clients, perhaps 6 of them visits that would have been lost | about $420 | under $2 on top of Zapier |
| Lead form instant reply | About 5 extra new clients | about $350 | under $1 |
| New-client welcome | About 2 extra retained regulars | about $1,260 a year per monthly cohort | under $1 |
| Review request and reply | More and fresher reviews; about 3 extra new clients | about $210 | under $1 |
| Weekly report | Earlier detection of drifting numbers | avoids about $500 per incident in the 2-groomer example | $0 |
| Social content pipeline | Consistency; about 2 new clients | about $140 | $0 |

These do not simply add up: the same client can be touched by several workflows, and the estimates are deliberately independent. The useful reading is the order: missed calls and rebooking first.

## The rules every workflow follows

1. **Check your grooming software first.** If it already sends rebook reminders or review requests, use that before building anything. Rebook reminders go only to clients who agreed to marketing texts and have not opted out, 10am-7pm Monday to Saturday, not on legal holidays, with your business name and a STOP line. Turn on review requests only if every client gets the same public link whatever they rate; test it by rating yourself low.
2. **AI drafts and sorts; a person approves anything public or sensitive.** Review replies, social posts and price quotes are approved by you. Fixed templates are used wherever a fixed template is good enough.
3. **Consent columns gate every message.** `OK to text` (offers and rebooking), `OK appt texts` (booked visits) and `OK to email` are checked before a workflow writes to anyone, and a later STOP overrides any `YES`. The missed-call reply is the exception: it answers someone who just called. Wording: [sms-consent-capture.md](sms-consent-capture.md). Legal detail lives in [../risks-and-compliance/](../risks-and-compliance/): [TCPA and AI calls and texts](../risks-and-compliance/tcpa-and-ai-calls-texts.md), [FTC reviews and endorsements](../risks-and-compliance/ftc-reviews-and-endorsements.md), [AI disclosure laws by state](../risks-and-compliance/ai-disclosure-laws-by-state.md). Nothing in this folder is legal advice, and state rules differ.
4. **The math stays in the spreadsheet.** AI steps describe numbers; they do not calculate them.
5. **Every workflow has a manual version.** Run it by hand for two weeks. If it does not produce results by hand, automating it will not help.

## Map of the files

| File | What it gives you |
|---|---|
| [setup-and-tools.md](setup-and-tools.md) | Trigger/action/filter basics, Zapier vs Make vs n8n, dated prices for every tool, the shared `Salon Automation` Google Sheet, consent columns, week-one build order, total monthly cost |
| [sms-consent-capture.md](sms-consent-capture.md) | Exact opt-in wording for web form, paper form and in person; the proof log; keeping reminders and marketing separate |
| [missed-call-text-back.md](missed-call-text-back.md) | Workflow 1. Quo auto-reply in 20 minutes with no Zapier; a Zapier version that greets known clients by name and logs calls; an AI suggested-reply helper |
| [review-request-and-reply.md](review-request-and-reply.md) | Workflow 2. One review ask per client two hours after checkout; AI-drafted Google review replies that post only after you approve |
| [rebooking-reminder.md](rebooking-reminder.md) | Workflow 3. Sheet formulas that find pets coming due with nothing booked, from a weekly appointment export; a send queue you release; a fully scheduled version |
| [lead-form-to-booking.md](lead-form-to-booking.md) | Workflow 4. Google Form or Facebook lead ad to an instant email and text with price range and booking link; AI sorts out the leads you should handle personally; one follow-up |
| [social-content-pipeline.md](social-content-pipeline.md) | Workflow 5. Before/after photo form to AI caption to Facebook draft, then a 20-minute weekly scheduling session in Meta Business Suite |
| [weekly-report.md](weekly-report.md) | Workflow 6. Saturday close-out form, formulas for the ratios, and a Monday 7 a.m. email with comparisons and one action |
| [new-client-welcome-sequence.md](new-client-welcome-sequence.md) | Workflow 7. Four messages around the first visit: expectations, day-before prep, same-day thank-you, coat-care schedule with rebooking link |
| [winback-lapsed-clients.md](winback-lapsed-clients.md) | Workflow 8. Three messages for pets 3 to 26 weeks overdue, with stop rules built into the sheet |
| [no-show-backfill-waitlist.md](no-show-backfill-waitlist.md) | Workflow 9. A cancelled slot ranked against your short-notice list, then texted in waves |
| [vaccine-expiry-reminder.md](vaccine-expiry-reminder.md) | Workflow 10. Asks for an updated vaccine record before a booked visit |
| [birthday-and-gotcha-day.md](birthday-and-gotcha-day.md) | Workflow 11. An email with a small treat two weeks before, a plain greeting text on the day |
| [groom-notes-by-voice.md](groom-notes-by-voice.md) | Workflow 12. A 30-second spoken note becomes a record and a report card you approve |
| [inbox-triage-assistant.md](inbox-triage-assistant.md) | Workflow 13. AI-drafted replies to email and DM inquiries that you check and send |
| [make-and-n8n-builds.md](make-and-n8n-builds.md) | Workflows 1 and 2B rebuilt in Make and n8n, with a cost comparison |
| [grooming-software-integration-access.md](grooming-software-integration-access.md) | Per-vendor table of Zapier, API and webhook access (MoeGo, Gingr, DaySmart Pet, Pawfinity, Groomer.io, Time To Pet, Square, Acuity, Vagaro and others) with evidence; how to use webhooks, notification emails and exports as triggers; an email to send your vendor |
| [troubleshooting-and-maintenance.md](troubleshooting-and-maintenance.md) | Reading Zap history, a symptom-cause-fix table, the opt-out safety net, the kill switch, and weekly, monthly and quarterly maintenance lists |
| [assistant-only-versions.md](assistant-only-versions.md) | Every workflow run with only a chat assistant: one saved project, what to paste, a weekly timetable |

## By business type

| Type | Build first | Notes |
|---|---|---|
| Home-based solo | 1 (Level 1), 3 manual, 7 | You may not need Zapier at all for the first month: Quo auto-replies plus the manual versions cover most of the value for about $20 |
| Mobile / house-call | 1, 4, 3 | Put service-area ZIPs in the missed-call text and the lead form; add miles and stops to the weekly report |
| Independent salon | 1, 2, 3, 4, 7 in the week-one order | The front desk can own the weekly export and the review-ask form |
| Multi-location | 6, 2B, then 1 and 4 per location | Needs a location column in every tab and usually API or webhook access from the booking software; see the integration file. Past a few locations, compare with packaged tools in [../build-vs-buy/](../build-vs-buy/) |

## What these workflows are not

- Not an AI receptionist. Nothing here answers the phone or books by voice. See [../ai-x-pet-grooming/ai-receptionist-and-phone/](../ai-x-pet-grooming/ai-receptionist-and-phone/).
- Not a chatbot. The AI never holds an unsupervised conversation with a client. See [../ai-x-marketing/ai-lead-capture-chat-and-dm/](../ai-x-marketing/ai-lead-capture-chat-and-dm/).
- Not a CRM. A Google Sheet is enough for a few hundred clients; beyond that, or for campaigns and segmentation, see [../ai-x-marketing/ai-crm-and-marketing-automation/](../ai-x-marketing/ai-crm-and-marketing-automation/).

## Closest related types

- Strategy and wording behind each workflow: [../ai-x-marketing/ai-review-management/](../ai-x-marketing/ai-review-management/), [../ai-x-pet-marketing/ai-rebooking-and-winback/](../ai-x-pet-marketing/ai-rebooking-and-winback/), [../ai-x-pet-grooming/no-show-prediction-and-prevention/](../ai-x-pet-grooming/no-show-prediction-and-prevention/), [../ai-x-pet-marketing/ai-pet-photo-and-video-content/](../ai-x-pet-marketing/ai-pet-photo-and-video-content/).
- Tools and money: [../tools-landscape/](../tools-landscape/), [../cost-and-roi/](../cost-and-roi/), [../build-vs-buy/](../build-vs-buy/), [../data-and-integrations/](../data-and-integrations/).
- More prompts: [../prompt-library/](../prompt-library/).
- Non-AI background: [../../01-marketing/booking-funnel/missed-calls-and-speed-to-lead.md](../../01-marketing/booking-funnel/missed-calls-and-speed-to-lead.md), [../../01-marketing/reviews-reputation/fundamentals.md](../../01-marketing/reviews-reputation/fundamentals.md), [../../01-marketing/email-sms-marketing/fundamentals.md](../../01-marketing/email-sms-marketing/fundamentals.md), [../../03-pet-marketing/reminders-email-sms-winback/reminder-sequences.md](../../03-pet-marketing/reminders-email-sms-winback/reminder-sequences.md), [../../03-pet-marketing/rebooking-and-retention/fundamentals.md](../../03-pet-marketing/rebooking-and-retention/fundamentals.md), [../../02-pet-grooming/recurring-revenue-programs/prebooking-system.md](../../02-pet-grooming/recurring-revenue-programs/prebooking-system.md), [../../02-pet-grooming/no-shows-deposits/reminder-cadence.md](../../02-pet-grooming/no-shows-deposits/reminder-cadence.md).

## How a groomer makes money with this

- This week: start Quo carrier registration, build the shared sheet, and turn on the missed-call auto-reply. Cost about $20; it needs one recovered booking a month to pay for itself.
- Next: run the rebooking reminder by hand on Monday with ten overdue regulars who agreed to marketing texts and have not opted out. Automate it once you have seen it fill slots.
- Then add one workflow a week in the order in [setup-and-tools.md](setup-and-tools.md), testing each with your own phone before any client sees it.
- Keep a person in the loop for anything public (review replies, social posts) and anything involving price or a dog's condition.
- Review results quarterly and switch off whatever is not producing bookings, reviews or retained clients.
