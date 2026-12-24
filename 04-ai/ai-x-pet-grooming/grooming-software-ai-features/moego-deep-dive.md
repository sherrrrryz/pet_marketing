---
title: MoeGo deep dive — what is AI, what is rules, what is waitlist (Dec 2026)
domain: ai
type: grooming-software-ai-features
angle: moego-deep-dive
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: capacity
related: [_overview.md, vendor-by-vendor-feature-matrix.md, pricing-and-ai-add-on-costs.md, switching-and-data-export.md, revenue-impact.md, ../ai-receptionist-and-phone/, ../mobile-route-optimization/, ../ai-booking-and-scheduling/, ../no-show-prediction-and-prevention/_overview.md, ../../../01-marketing/booking-funnel/missed-calls-and-speed-to-lead.md, ../../../03-pet-marketing/rebooking-and-retention/fundamentals.md, ../../../06-skills/pet-specific/moego--open-api-and-ai.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# MoeGo deep dive

MoeGo is the pet-specific platform most groomers ask about when they say "AI". It describes itself as an AI-driven operating system ([moego.pet/llms.txt](https://moego.pet/llms.txt)). This file separates what you can use today from what is a beta or a waitlist, as read on MoeGo's own pages on 24 Dec 2026.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## Plans and prices (monthly, USD, as of 24 Dec 2026)

| Plan | Mobile grooming | Grooming salon | What the tier adds |
|---|---|---|---|
| Basic | $49 (1 team member) | $79 (up to 2 team members) | Smart Schedule, two-way messaging, online booking, payments, automated reminders, digital agreements, mass text, no-show protection |
| Growth | $99 per van | $149 per location | Shift management, commission and payroll, intelligent waitlist, advanced CRM, marketing and promotions, leads and abandoned-booking tracking, custom price model, Reserve with Google; mobile route optimization starts here |
| Ultimate | $159 per van | $239 per location | Unlimited auto messages (includes rebook reminder, pet birthday, review booster, auto reply), branded phone number, business insights, custom CSS/JS on booking |
| Enterprise | Custom | Custom | Franchise management, API platform, custom pet-parent portal, enterprise BI |

Sources: [mobile pricing](https://www.moego.pet/pricing), [salon pricing](https://www.moego.pet/pricing?companyType=1). Included texts: mobile 200 per van on Basic and 900 on Growth and Ultimate; salon 300 per location on Basic and 1,350 above (both pricing pages read 24 Dec 2026). The pages show monthly prices only; no annual discount is published. Boarding and daycare pricing is on a separate page and was not checked here.

## The honest AI inventory

| Feature | Status on 24 Dec 2026 | Is it AI? | Source |
|---|---|---|---|
| **AI Receptionist** (answers inbound calls 24/7, books, attaches add-ons, reports revenue) | **Waitlist.** The page's only action is "Join waitlist". No price, no plan, no launch date | Yes | [moego.pet/ai-landing](https://www.moego.pet/ai-landing) |
| **MoeGo Calling** (business line inside MoeGo, caller recognition, after-hours voicemail, recording) | **Closed beta** for select Ultimate-plan customers; ask your account manager | Phone system; AI parts below | [Calling overview](https://help.moego.pet/en/articles/11116721-moego-calling-overview-beta) |
| **AI call summaries and transcripts** inside MoeGo Calling | Same closed beta. Needs recording switched on; a 10-minute call takes about 1-2 minutes to summarize; you can save the summary to the client or lead note | Yes | [Review calling activity](https://help.moego.pet/en/articles/12959457-review-calling-activity-beta) |
| **Smart Schedule** (best-slot suggestions, minimizes driving between stops) | Shipped, all plans | Optimization rules, not generative AI | [Smart Schedule](https://www.moego.pet/smart-schedule) |
| **Route optimization / MoeGo Route** (zones by day, fastest order) | Shipped, Growth and up for mobile | Map optimization | same |
| **Intelligent waitlist** | Shipped, Growth and up | Rules | pricing page |
| **Abandoned booking recovery** | Shipped, Growth and up | Rules; MoeGo publishes a case study of a business recovering $22K (vendor claim) | pricing page |
| **Review booster, rebook reminders, auto reply** | Shipped; unlimited on Ultimate | Templates and triggers | pricing page |
| **AI-written messages or AI groom notes** | **Not found** in the help center or changelog. Messaging uses saved replies | — | [changelog](https://www.moego.pet/changelog) |

Three things to notice:

1. The AI Receptionist page claims 38% more bookings and a 17% higher booking value. MoeGo gives no baseline, sample or time period, so treat these as marketing until you see your own numbers.
2. MoeGo's help pages disagree on how long beta call recordings are kept: the [Calling overview](https://help.moego.pet/en/articles/11116721-moego-calling-overview-beta) says they are purged after 90 days, while [Review calling activity](https://help.moego.pet/en/articles/12959457-review-calling-activity-beta) says recordings and voicemails are kept only 30 (both read 24 Dec 2026). Plan on 30. If you want call evidence for disputes, save the AI summary to the client note.
3. The ten changelog entries from 3-15 Dec 2026 were mostly boarding, daycare, permissions and team-app items, three of them also tagged grooming; none mentioned AI. MoeGo is shipping fast, but the December work was not AI.

## What to switch on, plan by plan

**Basic ($49 mobile / $79 salon)**

1. Settings > Online booking: turn on 24/7 booking with card-on-file or prepayment (no-show protection). A person checks each case before any fee is charged; waive the first miss, then 50% at most.
2. Automated reminders by text.
3. Smart Schedule for every new booking: accept the suggested slot instead of the first open one, so appointments cluster.
4. A saved reply for missed calls and after-hours texts that says "If your pet is hurt or unwell, please call your vet now, don't wait for us", asks about bites, health, age and vaccines, and then gives your booking link. This is the free version of an AI receptionist.

**Growth ($99 / $149)**

5. Leads and abandoned-booking tracking: check the abandoned list daily and, within your texting hours, send each one a single personal message about the booking they started, with your business name and no offer; call instead if they never agreed to texts.
6. Intelligent waitlist: put every "anything sooner?" client on it so cancellations refill.
7. Route optimization and zone days for mobile.
8. Reserve with Google, so the Book button appears on your Google Business Profile, once your form asks about bites, health, age and vaccines.

**Ultimate ($159 / $239)**

9. Rebook reminder and pet-birthday messages on auto, only for clients who agreed to marketing texts and have not opted out, 10am-7pm Monday to Saturday, no legal holidays, with your business name and a STOP line. Take pets that have died off the list.
10. Leave Review booster off, and text your plain Google review link to every client instead. The booster sends your public review link only to ratings at or above a threshold you pick (5, 4+ or 3+), and MoeGo documents no "send to everyone" setting ([help article](https://help.moego.pet/en/articles/11369533-moego-marketing-review-booster), read Dec 2026). That is review gating, which Google prohibits; see the [audit and workarounds](../../ai-x-marketing/ai-review-management/review-gating-audit-of-grooming-software.md).
11. Ask your account manager for the MoeGo Calling beta and join the AI Receptionist waitlist. Both cost nothing to request.

## Is Ultimate worth the jump for the automation?

The Growth-to-Ultimate gap is $60/month per van or $90/month per salon location. The money features in that gap are unlimited automatic messages (mainly rebook reminders; leave the review booster off, see item 10) and eligibility for the Calling beta.

Worked example, one-location salon, average ticket $75 (my assumption):

- Extra cost: $90/month.
- Break-even: about 3 extra appointments a month in a commission salon (you keep about $32 of each $75), or 1.3 if you groom them yourself.
- If automatic rebook reminders bring back even 3 lapsed clients a month who would otherwise have drifted, that is $225/month of revenue but only about $97 kept on commission, so it barely covers the $90. The upgrade needs six or more returning clients a month to be clearly worth it. The 3-client figure is an (unsourced estimate); measure your own by tagging appointments booked from a reminder link.

If you already send rebook texts by hand every week without fail, the upgrade buys you time, not revenue.

## Adding AI phone answering to MoeGo today

Because MoeGo's own receptionist is waitlisted, groomers who want AI on the phone now use a third-party voice agent. Check two things before paying:

- **Does it write the appointment into MoeGo, or just text a booking link?** MoeGo lists its API platform under Enterprise. Third parties such as AgentZap say they book directly into the MoeGo calendar ([agentzap.ai](https://agentzap.ai/integrations/moego), from $109/month for 150 minutes plus $499 setup; vendor claim, not tested here). Ask for a live demo on your own account.
- **What happens to quotes?** Matting, size and coat-based pricing is where voice agents go wrong. Give the agent a price range script, not exact quotes. See [../ai-receptionist-and-phone/](../ai-receptionist-and-phone/).

## Data in and out

- **In:** data transfer is complimentary on all plans. MoeGo's help center lists clients, pets, services, add-ons, staff, memberships, tags and past and future appointments as importable, with packages and vaccination records limited. One help article says invoices and payments are *not* imported; another says the last three years can be. Ask your onboarding specialist which applies to you ([what can be imported](https://help.moego.pet/en/articles/13393793-what-data-can-be-imported-into-moego), [import guide](https://help.moego.pet/en/articles/12703366-importing-your-data-into-moego-what-you-need-to-know)). SMS history does not come across.
- **Out:** yes, self-serve. On desktop, Client & Pets > Options > Export Clients downloads your whole client database, "including detailed client and pet information", as a CSV; you can also export only selected clients ([client and pet list article](https://help.moego.pet/en/articles/13171141-client-pet-list-overview), read Dec 2026). Staff need the "Export clients" permission ([permission article](https://help.moego.pet/en/articles/13052706-clients-pets-permission)). Appointment history is separate: MoeGo's appointment list reports can be downloaded as CSV or Excel (search summary of MoeGo help). The articles do not list the exported fields, say whether notes and text consent are included, or say how long you can export after cancelling. Export once during the trial and check, and ask support about the last point in writing. See [switching-and-data-export.md](switching-and-data-export.md).

## Who MoeGo fits

- **Mobile groomers with 1-10 vans:** strongest fit; routing, zones and per-van pricing are built for this.
- **Salons with 3+ groomers:** good fit at Growth or Ultimate.
- **Solo home-based groomers:** Basic works, but $49-$79 is more than Groomsoft ($29.95-$39.90) or Paw Partner ($44.99) for a similar core; you are paying for the upgrade path.
- **Anyone buying it *for* the AI receptionist:** wait. Buy on what ships.

Developer access is covered in [MoeGo open API and AI](../../../06-skills/pet-specific/moego--open-api-and-ai.md).

## How a groomer makes money with this

1. **On any MoeGo plan today:** enable card-on-file, Smart Schedule suggestions and a missed-call saved reply with a "hurt or unwell, call your vet now" line, the safety questions and your booking link. Cost: $0 extra.
2. **On Growth:** work the abandoned-booking list daily. At a $75 ticket, recovering two abandoned bookings a week is about $650/month of revenue, about $280 kept in a commission salon.
3. **Upgrade to Ultimate only if** you will not reliably send rebook texts to opted-in clients yourself; break-even is about 3 extra appointments a month in a commission salon, or 1.3 if you groom them yourself.
4. **Join the AI Receptionist waitlist and request the Calling beta,** but budget for a third-party phone agent if missed calls are costing you now. At a $75 ticket, an agent at roughly $109/month covers its monthly fee with four recovered bookings a month in a commission salon, or two if you groom them yourself; a $499 setup fee needs about 16 or 8 more, once.
5. **Run the client export during the trial** and open the file, and get the after-cancellation answer in writing before you migrate years of client history in.
