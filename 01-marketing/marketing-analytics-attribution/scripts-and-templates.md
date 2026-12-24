---
title: Scripts and Templates for Source Tracking and Monthly Reviews
domain: marketing
type: marketing-analytics-attribution
angle: scripts-and-templates
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [how-did-you-hear.md, kpi-dashboard.md, playbook.md, call-and-booking-attribution.md, utm-conventions.md, ../sales-phone-scripts/inbound-call-framework.md, ../booking-funnel/new-client-intake.md, ../booking-funnel/scripts-and-templates.md, ../referrals-word-of-mouth/scripts-and-templates.md, ../marketing-team-outsourcing-agencies/vendor-scorecard.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Scripts and Templates

Copy, adjust names, use. Bracketed text is yours to fill in.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## 1. Phone script: new caller

Ask after the safety questions (bites, health, age, vaccines) and after the appointment is agreed, before reading back the details.

> "Great, I have [Bella] down for [Thursday at 10]. One quick question so we know who to thank: how did you first hear about us?"

Follow-ups by answer:

| They say | You say |
|---|---|
| "Google" / "online" | "Were you searching for a groomer in the area, or looking us up by name?" → if by name: "What made you look us up?" |
| "A friend" | "That's lovely. Who can we thank?" |
| "My vet" | "Which clinic is that?" |
| "Facebook" / "Instagram" | "Was that one of our posts, an ad, or someone recommending us in a group?" |
| "I saw your van" / "drove by" | "Whereabouts did you see us?" |
| "I don't remember" | "No problem at all." (record Unknown; do not guess) |

If the caller does not book:

> "No problem. Before you go, may I ask how you heard about us?"

Log the lead anyway.

## 2. Check-in fallback (source blank on the record)

> "Welcome in! I see this is [Milo]'s first visit and I don't have down how you first heard about us. Do you remember?"

## 3. Text and DM reply

After answering their first question:

> "Happy to help! If your pet is hurt or unwell, please call your vet now, don't wait for us. Before we give a time: any bites or snapping, health problems, how old, vaccines up to date, any mats? And how did you first hear about [Salon Name]?"

## 4. Online intake form wording

- Field label: **How did you first hear about us?** (required, dropdown)
- Options: Friend, family or neighbor · Vet, trainer, daycare, pet store or shelter · Google search or Google Maps · Drove or walked by · Saw our van · Facebook or Instagram · Nextdoor or neighborhood group · Yelp · Postcard, flyer or door hanger · Event or sponsorship · Other
- Second field: **Who or what should we thank? (name of person, clinic, group)** (optional, short text)
- Optional third: **What made you choose us?** (optional, short text)

## 5. Front-desk one-page standard

```
NEW CLIENT SOURCE — HOUSE RULES
0. Pet hurt or unwell? Send them to a vet now. Skip this question.
1. Every other new client gets asked. No guessing.
2. Ask: "How did you first hear about us?"
3. "Google" → ask: "Searching for a groomer, or for us by name?"
4. Pick ONE source from the list. Put names and details in Detail.
5. Referral named → flag for a thank-you this week.
6. Don't know → record "Unknown". Blank is not allowed.
7. Didn't book? Log the lead anyway.
8. Existing clients are never logged as leads.
```

## 6. Lead log header row (paste into row 1)

```
Date,Client,Contact,Source,Detail,Tracked,Booked,Showed,First ticket,Rebooked,Location,Taken by,ZIP,Notes
```

Dropdown values:

```
Contact: call, text, online, dm, walk-in
Source: Referral, Partner, Google (search/maps), Google (brand), Google Ads, Local Services Ads, Drove by, Van, Facebook/Instagram, Nextdoor, Yelp, Print, Event, Other, Unknown
Booked / Showed / Rebooked: Y, N
```

Formulas for the dashboard built on this layout: [kpi-dashboard.md](kpi-dashboard.md).

## 7. Spend log header row

```
Month,Channel,Dollars,What it was,Paid to
```

## 8. Links tab header row

```
Placement,Base URL,utm_source,utm_medium,utm_campaign,utm_content,Full link,Date created,Last tested
```

Full link formula (row 2):

```
=B2&"?utm_source="&C2&"&utm_medium="&D2&"&utm_campaign="&E2&IF(F2<>"","&utm_content="&F2,"")
```

## 9. Monday pulse checklist (10 minutes)

```
[ ] Last week's new-client leads entered: ____
[ ] Any blank sources? Fix now: ____
[ ] Missed calls last week: ____
[ ] GBP calls + website clicks: ____
[ ] Each ad account spent roughly what was planned? Y / N
[ ] Next open slot is ____ days out
[ ] Anything look broken? (link, number, booking page)
```

## 10. Monthly review agenda (30 minutes)

Short version. The fill-in page with decision rules is [monthly-marketing-review-template.md](monthly-marketing-review-template.md).

```
1. Data check (5 min)
   - Capture rate ____%   Unknown+Other ____%
   - Lead log total = booking software new clients? Y / N
2. Read the channel table (10 min)
   - New clients ____  vs last month ____  vs same month last year ____
   - Blended cost per new client $____
   - Best channel on cost AND rebook: ________
   - Worst channel with enough data: ________
3. Reconcile one platform (5 min)
   - [Platform] claims ____; tracked ____; asked ____
4. Capacity (2 min)
   - Next open slot ____ days. Still buying leads? Y / N
5. Decide ONE thing (5 min)
   - Decision: ______________________________
   - Number that triggered it: ______________
   - Owner / by when: _______________________
6. Thank-yous (3 min)
   - Referrers and partners to thank this week: ________
```

## 11. Decision log columns

```
Date,Decision,Channel,Trigger number,Expected effect,Review date,What happened
```

Example row (hypothetical): `2027-03-01, Cancel Yelp ads, Yelp, $190 per new client over 90 days against $90 allowable, Lose about 2 clients a month, 2027-06-01, Total steady over 3 months → stays cancelled`

## 12. Questions for an agency or ad rep

Send before any review call:

> 1. How many **new clients** (not clicks, calls or "leads") did we get from your work last month, and how do you know?
> 2. Which of those conversions were searches for our business name?
> 3. Who owns the ad account, the GA4 property and any tracking phone numbers? Please confirm we have admin access.
> 4. What counts as a "conversion" in your report, and is a completed booking one of them?
> 5. What would you cut first if the budget dropped 30%?

More on vetting: [vendor-scorecard.md](../marketing-team-outsourcing-agencies/vendor-scorecard.md).

## 13. Email to a booking-software vendor

> Subject: Analytics and referral-source questions
>
> Hi, we use [product] for [Salon Name]. Three questions:
> 1. Can we add our Google Analytics 4 Measurement ID to the online booking pages, and does a completed booking send an event?
> 2. Can we set a custom confirmation or thank-you URL on our own website after a booking?
> 3. Can "How did you hear about us?" be a required field for new clients, and can we report new clients by that field?
> Thanks, [Name]

## 14. Call-recording disclosure (if you record)

Played before the call connects:

> "Thanks for calling [Salon Name]. This call is recorded for training and quality. If your pet is hurt or unwell, please hang up and call your vet, or [emergency vet] at [number], now."

Recording rules differ by state and some require all parties' consent; check yours or leave recording off. Not legal advice. See [call-and-booking-attribution.md](call-and-booking-attribution.md).

## 15. Staff huddle note introducing the system

> "Starting Monday we ask every new client how they first heard about us and write it down. If the pet is hurt or unwell, skip it and send them to a vet. It takes fifteen seconds. We use it to thank the people who send us clients and to stop paying for ads that don't work. If they don't know, write Unknown. Never guess."

## How a groomer makes money with this

- Print template 5 and tape it by the phone today; a consistent ask is what makes every other number usable.
- Paste the three header rows into a new spreadsheet and you have the full tracking system in under an hour.
- Run the monthly agenda with a timer and always fill in item 5; one decision a month is where the return comes from.
- Send the five agency questions before your next renewal; the answers either justify the fee or give you grounds to cut it.
