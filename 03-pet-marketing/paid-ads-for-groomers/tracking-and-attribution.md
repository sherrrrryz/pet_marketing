---
title: Tracking and Attribution for Grooming Ads
domain: pet-marketing
type: paid-ads-for-groomers
angle: tracking-and-attribution
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [_overview.md, cost-benchmarks.md, revenue-impact.md, google-search-ads.md, google-local-services-ads.md, meta-ads.md, ../marketing-metrics-and-benchmarks/_overview.md, ../grooming-marketing-software-stack/_overview.md, ../inquiry-and-phone-conversion/_overview.md, ../rebooking-and-retention/_overview.md, ../../01-marketing/_taxonomy.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Tracking and Attribution for Grooming Ads

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## The question tracking must answer

"For each channel, what did I pay per new client, and did those clients come back?" Clicks, impressions and platform-reported "conversions" are steps toward that answer, not the answer. A grooming business takes most bookings by phone, text and booking software, which ad platforms cannot fully see. So tracking for a groomer has two layers: what the platform can count, and what your own client records say.

## Layer 1: the source field (do this before anything else)

Add a required "How did you hear about us?" question to the new-client intake form in your grooming software, with fixed choices:

- Google search or ad
- Google Maps
- Yelp
- Nextdoor
- Facebook or Instagram
- Friend or family (who?)
- Vet, trainer or other business (who?)
- Saw the salon or van
- Other

Ask it aloud on phone bookings: "And how did you find us?" Enter the answer on the client record. Most grooming platforms have a referral-source or custom field ([software stack](../grooming-marketing-software-stack/_overview.md)).

Limits to accept: clients cannot tell a Google ad from a free Google listing, and many say "Google" for everything. Layer 2 separates those.

## Layer 2: platform tracking

### Google Local Services Ads

Every charged lead is listed in the Leads view, with call recordings where available ([Google](https://blog.google/outreach-initiatives/small-business/local-services-ads-expands/)). Each Friday, mark each lead booked or not booked and rate it with "Rate this lead" ([Google](https://support.google.com/localservices/answer/15100654?hl=en)). After migration to Google Ads, leads appear under Goals > Conversions > Leads and lead history carries over, but old performance reports do not, so download them first ([Google](https://support.google.com/google-ads/answer/17213585)).

### Google Search ads

Set up three conversion actions:

| Conversion | How | Notes |
|---|---|---|
| Calls from ads | Call asset with call reporting on | Google assigns a forwarding number to the ad and records duration and start time ([Google](https://support.google.com/google-ads/answer/2454052)) |
| Calls from the website | Google's website call tracking tag swaps the number shown to ad visitors | Set up under conversions; needs the Google tag on the site |
| Booking requests | Conversion fires on the booking confirmation step or thank-you page | If your booking tool lives on another domain, use its Google tag or Analytics integration; if it has none, count clicks on the "Book" button as a secondary conversion |

Set the minimum call length that counts as a conversion. The field is yours to set ([Google](https://support.google.com/google-ads/answer/6100664)); 60 seconds was Google's stated default when the feature was announced and may differ in your account. For grooming, 45 to 60 seconds separates real inquiries from wrong numbers (unsourced estimate).

Link the Google Ads account to Google Analytics 4 and to your Google Business Profile so location-asset actions are visible.

### Meta

Install the Meta pixel on the website and booking pages, add the Conversions API if your site or booking platform supports it, and define "Lead" (form submitted or booking requested) as the optimization event. For instant-form and message campaigns, the lead is counted inside Meta; export or sync those leads to your CRM so you can mark who booked.

### Nextdoor and Yelp

Platform reporting here is thinner. Use a unique tracking link per platform, built with UTM tags, for example:

`https://[yoursite].com/book?utm_source=nextdoor&utm_medium=paid&utm_campaign=wed-route`

Do not put personal data in URLs. If you use an offer, give each platform its own code ("NEIGHBOR" for Nextdoor, "YELP" for Yelp). Yelp counts quote and appointment requests as billable clicks under its terms ([CO Consulting, 2026](https://christopholivierconsulting.com/yelp-ads-cost/)), so its "leads" figure is not comparable to Google's.

### Optional: call tracking numbers

A call-tracking service gives each channel its own phone number that forwards to your line and records calls. Typical cost is $30 to $60 a month for a few numbers (unsourced estimate). Worth it above about $1,000 a month in ad spend. Keep your real number on your Google Business Profile as the primary number to protect listing consistency ([GBP and local SEO](../google-business-profile-local-seo/_overview.md)). Call recording laws differ by state (several US states, including California and Florida, require all parties' consent; check locally) and Canada requires notice; use a "this call may be recorded" announcement.

Logging and routing the leads themselves is covered in the [minimum viable tracker](../../05-lead-conversion/general/lead-tracking-crm-pipeline/minimum-viable-tracker.md).

## The monthly scorecard

One row per channel, filled in on the first Monday of each month. Fifteen minutes.

| Column | Where it comes from | Example: Search |
|---|---|---|
| A. Spend | Platform billing | $456 |
| B. Leads | Platform (calls 45+ seconds, forms, messages) | 16 |
| C. Cost per lead (A ÷ B) | Calculated | $28.50 |
| D. New clients who showed | Grooming software, source field | 9 |
| E. Booking rate (D ÷ B) | Calculated | 56% |
| F. Cost per new client (A ÷ D) | Calculated | $50.67 |
| G. First-visit revenue | Grooming software | $702 |
| H. Rebooked within 60 days | Grooming software, same cohort two months later | 5 of 9 (56%) |
| I. Revenue to date from cohort | Grooming software | Update monthly |

Decision rules:

- F above your maximum affordable CAC for two months running: cut or fix.
- E under 40%: fix phone and follow-up before touching ads ([inquiry conversion](../inquiry-and-phone-conversion/_overview.md)).
- H under 35% (an early warning at 60 days, before slower regulars are due; the stop line for all second visits is 45%): the channel brings one-time bargain clients, or checkout rebooking is not happening ([rebooking and retention](../rebooking-and-retention/_overview.md)).
- D is larger than B: the source field is catching people the platform missed (they saw the ad, then called from Maps). Trust D.

## Attribution traps

| Trap | What happens | What to do |
|---|---|---|
| Brand searches counted as ad wins | Existing clients search your name, click the ad to find the phone number, and the platform reports a conversion | Keep brand terms in a separate campaign; judge prospecting on new clients only |
| Double counting | One client is claimed by Google (clicked an ad) and Meta (saw an ad that week) | The source field and first-touch UTM decide; platform totals will always exceed real bookings |
| View-through credit | Meta credits a booking to an ad the person scrolled past | Compare 7-day-click-only results in Meta's attribution settings |
| Existing clients booking through ads | You pay $4 a click or a lead fee for a regular rebooking | Give regulars a direct booking link and standing appointments; exclude your client list on Meta |
| Small numbers | 3 leads one week, 9 the next | Decide on 30 to 60 days and $300+ of spend, not on a week |
| Judging on first-visit ROAS | First visits roughly equal ad cost, so the channel "loses" | Use the 12-month cohort view in [revenue-impact.md](revenue-impact.md) |
| Ignoring calls | Most grooming leads are calls; a setup that only counts form fills under-reports by half or more (unsourced estimate) | Call conversions on from day one |

## Cohort check: do ad clients stick?

Twice a year, pull every client with a first visit 6 to 12 months ago and group by source. For each group compute: number of clients, percent with 3+ visits, average visits, average ticket, total revenue. A typical finding (unsourced; verify in your data) is that referral clients retain best, search clients next, and deep-discount or deal-site clients worst. If ad-sourced clients retain at more than two-thirds the rate of referral clients, the ads are doing their job.

## Minimum viable setup, by budget

| Monthly ad spend | Do this |
|---|---|
| Under $300 | Source field, asked aloud. Platform default reports. Monthly scorecard |
| $300 to $1,000 | Add Google call and booking conversions, UTM links, Meta pixel |
| Over $1,000 or multi-location | Add call tracking numbers, CRM lead sync, cohort report by source and location |

## Privacy and consent

Pixels and tags set cookies. Some US states (California and others) and Canada (PIPEDA; Quebec's Law 25) have notice and consent expectations; add a privacy notice and cookie banner appropriate to where you operate and check locally. Upload client lists to ad platforms only if your privacy notice covers it. See [marketing compliance and legal](../marketing-compliance-and-legal/_overview.md).

## How a groomer makes money with this

- Add the source field today. It costs nothing and is the only way to know cost per new client.
- Turn on call conversions in Google Ads before spending; most of your leads are calls.
- Fill in the nine-column scorecard monthly and act on the four decision rules.
- Move budget every month toward the channel with the lowest cost per new client and an acceptable 60-day rebook rate.
- Run the cohort check twice a year and cut any channel whose clients do not come back; a cheap lead that never rebooks is the most expensive one you buy.
