---
title: 30-Day Playbook — From No Tracking to a Monthly Marketing Review
domain: marketing
type: marketing-analytics-attribution
angle: playbook
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [tracking-stack-setup.md, how-did-you-hear.md, utm-conventions.md, kpi-dashboard.md, call-and-booking-attribution.md, ga4-basics.md, scripts-and-templates.md, ../paid-search/conversion-tracking.md, ../booking-funnel/funnel-map-and-leak-audit.md, ../marketing-budgeting-planning/channel-allocation.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Playbook: 30 Days to Knowing What Works

Solo groomer with one hour? Use [one-page-tracking-setup.md](one-page-tracking-setup.md). Total owner time here: about 6 to 8 hours across the month, then 10 minutes a week and 30 minutes a month (unsourced estimate). Work in this order; each week is useful even if you stop there.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## Week 1: Capture the source of every new client (2 hours)

1. **Choose the source list.** Copy the 10-option list in [how-did-you-hear.md](how-did-you-hear.md) and remove channels you do not use.
2. **Put it where it cannot be skipped.**
   - Booking software: turn on or add a "referral source" or custom field and make it required on new client profiles and the online intake form.
   - Paper or phone-only shops: add the line to the new-client card and the phone script.
3. **Train the ask.** Everyone who answers the phone uses the same sentence (scripts in [scripts-and-templates.md](scripts-and-templates.md)). Role-play it twice.
4. **Start the spend log.** One sheet, three columns: month, channel, dollars. Enter last month from your card statement. Include software fees tied to one channel (for example a Yelp ad plan) and printing and postage.
5. **Backfill.** Go through the last 60 days of new clients and fill the source for any you remember or can ask at their next visit. Imperfect history beats none.

**Done when:** every new client created this week has a source, and the spend log holds last month.

## Week 2: Tag your links and claim the free tools (2 hours)

1. **Google Business Profile.** Replace the website and appointment links with tagged versions from the table in [utm-conventions.md](utm-conventions.md). Open the Performance tab and note last month's calls, website clicks and direction requests.
2. **Other links you control.** Instagram and Facebook bio and button, Nextdoor business page, Yelp page, email footer, text templates, QR codes on cards and the van. One tagged link each.
3. **GA4.** Create a property if you have none, install the tag through your site builder's Google integration, and apply the five settings in [ga4-basics.md](ga4-basics.md).
4. **Search Console.** Verify the site so you can see which searches bring clicks.
5. **Save the tagged links** in a "Links" tab of your spreadsheet so nobody improvises new names.

**Done when:** clicking your own GBP website link shows a visit in GA4 Realtime with source `google` and your campaign name.

## Week 3: Make bookings and calls countable (2 to 3 hours)

1. **Online bookings.** Find out whether your booking tool supports Google Analytics or a custom thank-you page (see [call-and-booking-attribution.md](call-and-booking-attribution.md)). If yes, connect it and mark the completion as a key event. If no, rely on the booking tool's own source field plus the asked question.
2. **Calls.** Pick one of three levels:
   - Free: a tally sheet or the lead log, filled in on every new-caller call.
   - Paid ads running: turn on the ad platform's own call reporting ([paid-search/conversion-tracking.md](../paid-search/conversion-tracking.md)).
   - $500+ a month in ads or a print campaign: one call-tracking number per paid channel.
3. **Missed calls.** Pull the phone system's missed-call count for last week; this is a tracking gap and a revenue leak. Fixes: [missed-calls-and-speed-to-lead.md](../booking-funnel/missed-calls-and-speed-to-lead.md).
4. **Test everything.** Make a test booking from a tagged link and a test call to each tracking number. Confirm each appears where expected. Cancel the test booking.

**Done when:** one test booking and one test call each show up with the right source.

## Week 4: Build the dashboard and hold the first review (1.5 hours)

1. Build the two tabs in [kpi-dashboard.md](kpi-dashboard.md): the weekly pulse and the monthly channel table.
2. Fill the monthly table with whatever you have, even two or three weeks.
3. Hold the first review with [monthly-marketing-review-template.md](monthly-marketing-review-template.md). Decide exactly one thing: one channel to cut, hold or grow.
4. Put two recurring calendar entries in place: **Monday, 10 minutes** (weekly pulse) and **first Monday of the month, 30 minutes** (channel review).

**Done when:** the review is on the calendar as a repeating event and one decision is written in the log.

## Ongoing rhythm

| When | Time | Task |
|---|---|---|
| Every new client | 20 seconds | Ask and record source |
| Monday | 10 min | Fill weekly pulse; chase blanks in source field |
| First Monday of month | 30 min | Enter spend, read channel table, one decision |
| Quarterly | 45 min | Rolling 3-month view, second-visit rate by source, test tracking numbers and links, prune the source list |
| Twice a year | 30 min | Check access: you (not an agency or ex-employee) own the GA4, GBP, ad and call-tracking accounts |

## Quality gates

Before trusting a monthly table, check three numbers (definitions in [metrics.md](metrics.md)):

- Source filled on at least 90% of new clients (unsourced target).
- "Unknown" plus "Other" under 10% to 15% of new clients (unsourced target).
- Dashboard new-client total equals the booking software's new-client count for the month.

If a gate fails, fix collection before changing budget.

## What not to do in the first 30 days

- Do not install Google Tag Manager, heatmaps or a paid dashboard tool. They add work, not answers, at this stage.
- Do not add tracking numbers to directory listings until you have read the NAP caution in [call-and-booking-attribution.md](call-and-booking-attribution.md).
- Do not change budgets on one month of data unless a channel shows zero new clients on meaningful spend.

## How a groomer makes money with this

- Week 1 alone, costing nothing, tells you within 60 days which channels bring new clients; most owners find at least one paid item producing almost none (unsourced observation).
- The Monday pulse catches expensive silent failures: an ad account that stopped spending, a booking link that broke after a website edit, a tracking number that lapsed.
- One documented budget decision a month compounds, even when the decision is to hold.
- Owning your own accounts and link list means you can change agencies or staff without losing history.
