---
title: One-Page Tracking Setup for a Solo Groomer (One Hour)
domain: marketing
type: marketing-analytics-attribution
angle: one-page-tracking-setup
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [monthly-marketing-review-template.md, how-did-you-hear.md, playbook.md, tracking-stack-setup.md, utm-conventions.md, by-business-type.md, ../customer-lifetime-value-unit-economics/worked-models.md, ../legal-compliance/website-privacy-cookies-and-session-replay.md]
sourcing: mixed
last_updated: 2026-12-24
---

# One-Page Tracking Setup

For a groomer who works alone and has one hour. It costs nothing and answers one question: **which of the things I pay for or spend time on bring new clients?**

You need two lists and one question. You do not need Google Analytics, call tracking or a dashboard. The larger build is the [30-day playbook](playbook.md).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## The hour

### Minutes 0 to 15: make the sheet

Create a Google Sheet called `New clients` with two tabs.

**Tab `Clients`**, one row per new client. Paste into row 1, then use Data → Split text to columns:

```
First visit,Client,Source,Who sent them,First ticket,Came back?
```

**Tab `Spend`**, one row per payment:

```
Month,Source,Dollars
```

Select the Source column in both tabs. Choose Insert → Dropdown and enter this list:

```
Friend or neighbor
Vet or pet business
Google
Drove by or saw van
Facebook or Instagram
Nextdoor
Paid listing
Print
Other
Unknown
```

Same spelling in both tabs, or the counts will not match.

### Minutes 15 to 25: put the question where you cannot miss it

Ask: **"How did you first hear about us?"** If they say Google, ask: "Were you looking for a groomer, or for me by name?" If by name, ask who mentioned you.

| You book with | Do this |
|---|---|
| **MoeGo** | Settings > Customers & Pets > Referral Sources: enter the list. Then add "Referral Source" as a question on the intake form or online booking ([MoeGo](https://help.moego.pet/en/articles/12641809-client-referral-source)) |
| **Square Appointments** | Create a custom field in the Customer Directory. Then Appointments > Online booking > Settings > Customer profile fields > Add custom field. Paid or advanced-bookings accounts only, and clients can skip it ([Square](https://squareup.com/help/us/en/article/8271-collect-customer-profile-fields-in-online-booking)) |
| **DaySmart Pet** | Fill in the Marketing Referral dropdown when you add a client ([DaySmart](https://help.daysmartpet.com/en/articles/9312213-quick-start-guide-for-daysmart-pet)) |
| **Phone, text or paper** | Write the question on the new-client card and on a note by the phone |

Whatever the software does, ask again at drop-off if the answer is blank. Write "Unknown" if they do not remember. Never guess.

### Minutes 25 to 40: fill in the past

1. List every new client from the last 90 days. Add the source for those you remember. Mark the rest Unknown and ask at the next visit.
2. Open your card statement. Enter three months of anything meant to bring clients: listings, ads, cards, printing.

### Minutes 40 to 50: write down your Google numbers

Search for your business on Google while signed in, open **Performance**, choose last month and note calls, website clicks and direction requests. "Calls" counts taps on the button, not conversations ([Google](https://support.google.com/business/answer/9918094?hl=en)). Google no longer keeps a list of those calls ([Google](https://support.google.com/business/answer/14919056)), so your phone's own log is the only record of missed ones.

### Minutes 50 to 60: add the count and the reminder

On a third tab, put the first day of the quarter in `B1`, the source names from `A3` down, then:

| Column | Formula in row 3 |
|---|---|
| B: New clients, 3 months | `=COUNTIFS(Clients!C:C,A3,Clients!A:A,">="&$B$1,Clients!A:A,"<"&EDATE($B$1,3))` |
| C: Spend, 3 months | `=SUMIFS(Spend!C:C,Spend!B:B,A3,Spend!A:A,">="&$B$1,Spend!A:A,"<"&EDATE($B$1,3))` |
| D: Cost per new client | `=IFERROR(C3/B3,"none yet")` |

Enter real dates, not "March". Then set two calendar reminders: the first Monday of each month for 15 minutes, and a quarterly one to decide.

**You are done when** a made-up client typed into `Clients` changes the count. Delete the row.

## Each month: 15 minutes

- Fill blanks in Source. Enter last month's spend.
- Thank everyone named under "Who sent them".
- Copy the three Google numbers.
- Decide only if something is broken. At 3 to 10 new clients a month, wait for the quarter ([review template](monthly-marketing-review-template.md)).

## Add these only when you need them

| Add | When |
|---|---|
| Google Analytics and tagged links | You have your own website and pay to send people to it ([ga4-basics.md](ga4-basics.md), [utm-conventions.md](utm-conventions.md)) |
| One tracking phone number | You are about to pay for a van wrap, a mailing or a paid listing ([call-and-booking-attribution.md](call-and-booking-attribution.md)) |
| Shop column (add it last, so the formulas still work) | You have two or more locations |
| ZIP code column | You are mobile and want new clients near existing stops |

If you add website tracking, read [website privacy, cookies and session replay](../legal-compliance/website-privacy-cookies-and-session-replay.md) first. Keep the sheet private: it holds client names.

## Worked example (hypothetical)

A home-based groomer charges $70. Her first quarter shows 14 new clients: 8 from friends, 4 from Google, 1 from a vet, 1 unknown. A $29-a-month directory brought none.

Is $87 with no clients enough to cancel? Not as proof. In the [home-based model](../customer-lifetime-value-unit-economics/worked-models.md) a new client brings about $319 of contribution in the first 12 months ($65.03 × (1 + 0.65 × 6)). The directory costs $348 a year, so it needs about one client a year to break even. She is full, so another client is worth little to her. She cancels at renewal and saves $348.

The more useful finding: three households sent six of the eight friends. She thanks them that day.

## How a groomer makes money with this

- Do the hour this week. In 90 days you can name your best source without guessing.
- Before any renewal, compare the yearly price with what one new client is worth to you.
- Thank named referrers the same week. For most solo groomers they are the cheapest source (unsourced expectation).
- If you are full, use the list to choose which kind of client to take next, and raise prices rather than buying leads.
