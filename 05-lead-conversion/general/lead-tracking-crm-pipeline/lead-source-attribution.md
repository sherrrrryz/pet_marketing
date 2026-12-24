---
title: Lead source attribution — tracking numbers, tagged links and "how did you hear about us?"
domain: lead-conversion
layer: general
type: lead-tracking-crm-pipeline
angle: lead-source-attribution
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: cost
related: [minimum-viable-tracker.md, crm-tools-and-vendors.md, ../lead-sources-and-intent/source-by-source-conversion.md, ../funnel-metrics-and-benchmarks/cost-per-booked-appointment.md, ../calling-texting-compliance/call-recording-laws.md, ../../../01-marketing/local-seo-google-business-profile/_overview.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Lead source attribution

Attribution answers one question: **which marketing produced this lead?** With the answer on every lead, you can calculate cost per kept appointment by source and move money from the worst source to the best. Without it, every marketing decision is a guess.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [house rules](../../pet-industry-specifics/grooming-booking-policies-at-first-contact/house-rules-at-a-glance.md).

## Two fields, not one

- **Channel** = how they contacted you (call, text, form, DM, online booking).
- **Source** = what made them contact you (Google Maps listing, Google ad, a client's recommendation, a sign).

Record both. "Phone" is not a source.

## The three methods

| Method | What it captures well | What it misses | Cost |
|---|---|---|---|
| **1. Tracking phone numbers** | Which listing, ad or printed piece produced a call | Why they searched in the first place; word of mouth behind a Google search | $40–$50/month ([CallRail](https://www.callrail.com/pricing), [WhatConverts](https://www.whatconverts.com/pricing/)); free inside Google Ads |
| **2. Tagged links (UTMs)** | Which link produced a website visit, form or online booking | Calls; people who type your name into Google later | Free |
| **3. Asking "how did you hear about us?"** | Word of mouth, referrals, signs, vehicles, community groups: things software cannot see | The final click; people forget or say "Google" | Free |

No single method is right. Software sees the last click; people report what they remember. A study by HockeyStack of 8,528 self-reported answers from B2B demo requests found that the self-reported source matched the software's last-touch channel only 53% of the time for search and 60% for social ([HockeyStack, 2024](https://www.hockeystack.com/lab-blog-posts/hockeystacks-sra-report-2024)). That is a business-software sample, not local services, but the lesson carries: the two methods answer different questions, so use both.

## Method 1: tracking numbers

A tracking number is an extra phone number that forwards to your main line. Each number is used in only one place, so a call to it identifies the source.

### Where to put them (a five-number setup)

CallRail's entry plan includes five local numbers for $50 a month, with extra numbers at $3 each ([CallRail](https://www.callrail.com/pricing)).

| Number | Placement | Source it proves |
|---|---|---|
| 1 | Google Business Profile, as the primary number (keep your real number as an additional number on the profile) | Google Maps / local listing |
| 2 | Website header, shown to all visitors | Website (any origin) |
| 3 | Google Ads call asset and ad landing page (or use Google's own forwarding numbers) | Google Ads |
| 4 | Facebook and Instagram profile and ads | Meta |
| 5 | Print: flyers, vehicle, door hangers, postcards | Offline |

Notes:

- **Consistency of name, address and phone across listings matters for local search.** The common practice is to set the tracking number as the primary number on the Google profile and list the real number as an additional number, so that the real number stays associated with the business (practitioner convention, unsourced; check current guidance in [../../../01-marketing/local-seo-google-business-profile/_overview.md](../../../01-marketing/local-seo-google-business-profile/_overview.md)). Do not scatter tracking numbers across directory listings.
- **Google no longer gives you call history in the Business Profile.** That feature ended on July 31, 2024 ([Google](https://support.google.com/business/answer/14919056?hl=en)), so a tracking number is now the only way to count calls from the listing.
- **Google Ads call reporting is free.** When turned on, Google assigns a forwarding number to your ads and records call duration, start time and whether the call connected; you pay only the normal click price when someone taps to call ([Google Ads Help](https://support.google.com/google-ads/answer/2454052?hl=en)).
- **Website "dynamic number insertion"**, where the site swaps the number per visitor to tie calls to keywords, is worth it only at higher ad spend. Small businesses do fine with one static number per source.
- **Call recording** is offered by most tracking tools. Recording laws differ by state, and some states require every party's consent; see [../calling-texting-compliance/call-recording-laws.md](../calling-texting-compliance/call-recording-laws.md) before switching it on.
- **Keep the numbers.** If you cancel the service, anyone who saved a tracking number can no longer reach you. Ask the vendor about porting numbers out.

## Method 2: tagged links

A UTM tag is text added to the end of a link that tells your analytics or booking tool where the click came from.

```
https://yoursalon.com/book?utm_source=google&utm_medium=organic&utm_campaign=gbp_listing
https://yoursalon.com/book?utm_source=instagram&utm_medium=social&utm_campaign=bio_link
https://yoursalon.com/book?utm_source=facebook&utm_medium=paid&utm_campaign=new_client_offer
https://yoursalon.com/book?utm_source=postcard&utm_medium=print&utm_campaign=spring_mailer
```

Put a tagged link on: the Google Business Profile website and booking buttons, the Instagram bio, Facebook page button, each ad, each email, and QR codes on print. Use lowercase and the same spelling every time. Never put a customer's personal details in a link.

If your website form or booking tool can store the tag in a hidden field, the source arrives with the lead. If it cannot, read the totals in your analytics tool monthly and use them to sanity-check the tracker.

## Method 3: ask every lead

### The script

On the phone, after the booking is made, not before:

> "Last thing: how did you hear about us?"

If they say "Google" or "online":

> "Great. Do you remember what you searched for, or did someone mention us first?"

If they say "a friend":

> "Lovely, who was it? I'd like to thank them."

That follow-up is what turns "Google" into "my neighbour told me, then I looked you up", and it gives you a name for a referral thank-you.

### On forms and online booking

Use a required dropdown with fixed options plus one optional text box. Keep the options to about eight and put the ones software cannot see first.

```
How did you hear about us?  (required)
  ( ) A friend, neighbour or family member   -> "Who? (optional)"
  ( ) Another business recommended you       -> "Which? (optional)"
  ( ) Saw your shop, sign or vehicle
  ( ) Google search or Google Maps
  ( ) Facebook or Instagram
  ( ) Nextdoor or a community group
  ( ) Yelp or another review site
  ( ) Other: ________
```

Randomising or rotating the order is unnecessary at small volume; just do not put "Google" first, because the first option attracts lazy clicks (unsourced estimate).

## Reconciling the methods: a simple rule

Record the software source in `Source` and the person's own answer in `Source detail`. When they disagree:

| Software says | Person says | Record as source | Why |
|---|---|---|---|
| Google Maps number | "My friend Sara told me" | Referral - client (detail: Sara; found via GBP) | Referral created the demand; Google completed it |
| Google Ads | "I saw your van" | Google Ads (detail: also saw van) | The ad was paid for and clicked; keep the cost matched to the lead |
| Website number | "Google" | Google organic | Consistent |
| Nothing (main line) | "Instagram" | Instagram organic | Only evidence available |
| Nothing | "Don't remember" | Unknown | Do not guess |

The rule: **a named human referral outranks a click; a paid click outranks a vague memory.** Whatever rule you choose, write it down and apply it the same way every time.

## Worked dollar math: what attribution changes

A salon spends $900 a month: $500 on Google Ads and $400 on Facebook ads (illustrative figures). Before tracking, the owner knows only that 40 new leads arrived.

After one month with two tracking numbers and the "how did you hear" question:

| Source | Spend | Leads | Booked | Kept | Cost per lead | Cost per kept appointment |
|---|---|---|---|---|---|---|
| Google Ads | $500 | 16 | 9 | 8 | $31.25 | $62.50 |
| Facebook ads | $400 | 14 | 4 | 3 | $28.57 | $133.33 |
| Google Maps listing | $0 | 6 | 4 | 4 | $0 | $0 |
| Client referral | $0 | 4 | 4 | 4 | $0 | $0 |

Facebook looks cheaper per lead and costs more than twice as much per kept appointment. That pattern is consistent with large-sample data: in Liine's 2025 data, Google Ads leads booked at 54% and Meta leads at 26% ([Liine](https://liine.com/healthcare-marketing-benchmark-report)).

Moving $200 from Facebook to Google Ads, if results scale in proportion: Google $700 → about 11.2 kept; Facebook $200 → about 1.5 kept. Total 12.7 kept from paid, up from 11, for the same $900. At $365.50 of first-year revenue per kept client ([standard assumptions](../funnel-metrics-and-benchmarks/standard-assumptions.md), unsourced), 1.7 extra kept visits a month is about $620, or roughly **$7,500 of revenue a year** (about $3,100 after groomer pay and supplies, at 42%). One month of data on this few leads is not proof; treat it as a reason to shift a little and watch another month.

## Mistakes

- Using one tracking number everywhere. It then proves nothing.
- Recording "phone" or "website" as the source.
- Asking "how did you hear?" before the booking, where it interrupts the sale.
- Letting staff pick the source for the customer.
- Crediting all results to the last click and cutting the sign, the vehicle wrap or the referral programme that created the search.
- Judging a source on fewer than about 20 leads.

## How a groomer makes money with this

- Add the `Source` and `Source detail` columns and make source required on every lead.
- Ask every new client "how did you hear about us?" after booking, and ask the follow-up when the answer is "Google".
- Put tagged links on your Google profile buttons and Instagram bio today; it is free.
- If you buy ads, turn on Google Ads call reporting (free) and consider a five-number tracking plan at about $50 a month.
- Each month, fill in the by-source table in [minimum-viable-tracker.md](minimum-viable-tracker.md) and compare cost per kept appointment, not cost per lead ([../funnel-metrics-and-benchmarks/cost-per-booked-appointment.md](../funnel-metrics-and-benchmarks/cost-per-booked-appointment.md)).
- Thank every named referrer the same week, without naming the new client unless they agreed. For a vet or clinic staff, words only: no gift, discount or fee.
