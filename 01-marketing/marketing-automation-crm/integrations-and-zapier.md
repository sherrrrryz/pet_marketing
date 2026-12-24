---
title: Integrations, Zapier and Make
domain: marketing
type: marketing-automation-crm
angle: integrations-and-zapier
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [./automation-map.md, ./booking-software-as-crm.md, ./tools-and-vendors.md, ./lead-pipeline.md, ./data-hygiene-and-fields.md, ../marketing-analytics-attribution/tracking-stack-setup.md, ../marketing-analytics-attribution/call-and-booking-attribution.md, ../paid-social/lead-forms-vs-booking.md, ../email-sms-marketing/tools-and-vendors.md, ../legal-compliance/tcpa-sms-and-calls.md, ../../04-ai/no-code-workflows/setup-and-tools.md, ../../04-ai/no-code-workflows/lead-form-to-booking.md, ../../04-ai/data-and-integrations/]
sourcing: mixed
last_updated: 2026-12-24
---

# Integrations, Zapier and Make

An integration moves a fact from the tool where it is created to the tool that needs it, without a person retyping it. For a groomer there are only about seven data movements worth automating. This file lists them, shows how to build each, and says when a weekly CSV export is the better answer. AI steps inside these workflows (drafting replies, summarizing) belong to [../../04-ai/no-code-workflows/](../../04-ai/no-code-workflows/setup-and-tools.md).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## The integration ladder (use the lowest rung that works)

| Rung | What it is | Cost | Use when |
|---|---|---|---|
| 0. Built in | The booking software does it itself | Plan tier | Always first; see [booking-software-as-crm.md](./booking-software-as-crm.md) |
| 1. Native integration | Vendor-built connector (e.g. to QuickBooks Online) | Often included or tier-gated | Accounting, payments, Google booking buttons |
| 2. Email notification parsing | Booking tool emails you "new booking"; a rule or automation reads the email | Free to low | The tool has no API or Zapier app |
| 3. Zapier / Make | No-code middleman | $0-$30/mo at groomer volumes | Lead capture, alerts, list sync |
| 4. Scheduled CSV export / import | You export weekly and upload | 15 min/week | Reporting; one-way list sync to an email tool |
| 5. API / custom code | Developer work | High | Multi-location only |

**Reality check on grooming platforms.** Public evidence of open connectors is thin: MoeGo lists its API on the Enterprise plan ([MoeGo pricing](https://www.moego.pet/pricing)); no Zapier listing was found for MoeGo, Gingr, Vagaro, DaySmart Pet or Pawfinity (December 24, 2026; the Gingr and Vagaro pages return "not found"). Gingr can still reach Zapier by [webhook](https://support.gingrapp.com/hc/en-us/articles/25660732990477) (search excerpt). Square, by contrast, has a public Zapier app with New Appointment, New Customer, New Payment, New Order and New Invoice triggers ([Zapier: Square](https://zapier.com/apps/square/integrations)). So for most grooming-specific platforms, rungs 0, 1, 2 and 4 are the practical toolkit, and Zapier is mainly for what happens **before** a client is in the booking system (leads) and **around** it (alerts, sheets, ads).

## What Zapier and Make cost

| Tool | Free tier | First paid tier | Source |
|---|---|---|---|
| Zapier | 100 tasks/mo, two-step Zaps only, 15-minute polling | Professional: 750 tasks/mo at $29.99 billed monthly or $19.99/mo billed annually; multi-step, webhooks, premium apps | [zapier.com/pricing](https://zapier.com/pricing) |
| Make | 1,000 credits/mo, 2 active scenarios, 15-minute minimum interval | Core: $11/mo at the 10,000-credit setting (monthly or yearly billing not stated), unlimited scenarios, 1-minute interval | [make.com/en/pricing](https://www.make.com/en/pricing) |

A "task" (Zapier) or "credit" (Make) is roughly one action step that runs. **Volume math for a typical shop (hypothetical):** 60 inquiries a month through a 3-action lead recipe = 180 tasks; 30 new clients copied to an email list = 30 tasks; a weekly digest = about 5. That is roughly 215 tasks: over Zapier's free tier, well inside Professional, and inside Make's free credits if you can live with two scenarios. Do **not** push every appointment reminder through these tools; 400 appointments x several steps burns the allowance on something the booking software already does.

## The seven recipes

Each recipe: trigger → actions. Row IDs refer to the [automation map](./automation-map.md).

**1. Web form lead → tracker + alert + instant reply (L2, L3)**
Trigger: website form or Google Form submitted. Actions: add a row to the lead sheet (columns in [lead-pipeline.md](./lead-pipeline.md)); text or push-notify the owner; send the lead an acknowledgment by the channel they used. The form must say you will reply by text, and must ask separately whether you may follow up. Write that answer to a `followup_ok` column; without a yes, stop after the first reply. Three actions per lead.

**2. Meta lead-ad form → tracker + alert (L2, L3)**
Trigger: new lead in a Facebook/Instagram lead form. Same actions as recipe 1. Without this, leads sit in Meta's Leads Center until someone remembers to download them; whether to use lead forms at all is covered in [../paid-social/lead-forms-vs-booking.md](../paid-social/lead-forms-vs-booking.md).

**3. Missed call → text-back + lead row (L1)**
Usually a built-in feature of the phone system or booking platform rather than a Zap; build it there first ([../booking-funnel/missed-calls-and-speed-to-lead.md](../booking-funnel/missed-calls-and-speed-to-lead.md)). Use Zapier only to copy the missed-call event into the lead sheet so it gets followed up.

**4. New client → email tool (H4)**
Trigger: new customer in the booking tool (Zapier trigger where one exists, otherwise a weekly CSV). Action: add or update the subscriber in the email platform **with the consent field mapped**, not assumed. One-way only. If consent is blank, do not subscribe.

**5. Unsubscribe / STOP → back to the client record (H1)**
Trigger: unsubscribe in the email or SMS tool, or a reply that asks to stop in other words. Clear it the same day; the federal outer limit is 10 business days. A STOP to a marketing text ends marketing texts and calls from every tool. Action: update the opt-out field on the client record, or add a row to an "opt-outs to apply" sheet that a named person clears every day, before any marketing goes out. This is the integration owners forget, and it is the one that prevents texting someone who said stop. Opt-out handling duties: [../legal-compliance/tcpa-sms-and-calls.md](../legal-compliance/tcpa-sms-and-calls.md) (US; not legal advice).

**6. Booking → source capture for ad platforms**
Trigger: booking completed online. Action: send a conversion to Google Ads / GA4 with the source. This is measurement, owned by [../marketing-analytics-attribution/tracking-stack-setup.md](../marketing-analytics-attribution/tracking-stack-setup.md) and [../paid-search/conversion-tracking.md](../paid-search/conversion-tracking.md); listed here so it is on the map.

**7. Weekly digest (H5)**
Trigger: schedule, Monday 7 am. Actions: count open leads, leads older than 2 days, and (from the weekly export) due-not-booked clients; send one message to the owner. Build: [../../04-ai/no-code-workflows/weekly-report.md](../../04-ai/no-code-workflows/weekly-report.md).

Payments and accounting (booking tool → QuickBooks) should use the vendor's native connector where it exists (DaySmart lists QuickBooks Online on Premium, Pawfinity lists QuickBooks Connect; see the vendor file) and are outside marketing.

## Design rules

1. **One direction per fact.** The booking system pushes client data out; nothing pushes client data back in except opt-outs.
2. **Match on mobile number or email, never on name.** Otherwise "Dana Ruiz" becomes three people.
3. **Map consent explicitly** in every recipe that creates a subscriber.
4. **Send yourself the failures.** Turn on error emails; a Zap that broke three weeks ago is three weeks of lost leads.
5. **Name every automation with its map ID** ("L2 web form → sheet + alert") and keep a one-page list of what exists, which account owns it, and which card pays for it.
6. **Do not put card numbers, health notes or full client exports through middleman tools** unless you need to; pass the minimum fields. State breach rules apply to whatever you copy around ([../legal-compliance/privacy-laws-by-state.md](../legal-compliance/privacy-laws-by-state.md)).
7. **Test with your own phone monthly.** Submit the form, miss a call to yourself, unsubscribe a test address. Steps and pass marks: [first-five-automations.md](./first-five-automations.md).
8. **Hold marketing steps to the texting hours.** Add a filter so nothing promotional goes out except 10am-7pm in the client's time zone, Monday to Saturday, and pause it on legal holidays.
9. **Copy the pet-has-died flag to every tool that sends**, and check it in a filter just before each send, not only when the flow starts.

## When a spreadsheet beats an integration

If an event happens fewer than about 20 times a month, or the two tools change often, a 15-minute weekly routine is cheaper and more reliable than an automation you must maintain (unsourced rule of thumb). The weekly export also gives you the offsite backup recommended in [crm-fundamentals.md](./crm-fundamentals.md).

## How a groomer makes money with this

- Build recipe 1 (and 2 if you run lead ads) this week: every inquiry lands in one list with an instant reply that says "If your pet is hurt or unwell, call a vet now" and an alert. The form must say you will reply by text, and you follow up only if the person ticked yes to that. Speed and follow-up are where unbooked leads are won; evidence in [../booking-funnel/missed-calls-and-speed-to-lead.md](../booking-funnel/missed-calls-and-speed-to-lead.md).
- Build recipe 5 before sending any marketing text from a second tool.
- Keep spend proportionate: at about 215 tasks a month, the whole integration layer costs $0-$30. If a consultant quotes hundreds a month for "automation", ask which of the seven recipes it covers.
- Use the hour saved each week on the Monday due-list and lead follow-up; that is where integration time turns into grooms.
