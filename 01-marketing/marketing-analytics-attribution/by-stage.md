---
title: Tracking and Attribution by Business Stage
domain: marketing
type: marketing-analytics-attribution
angle: by-stage
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [playbook.md, kpi-dashboard.md, frameworks.md, tracking-stack-setup.md, ../launch-grand-opening-marketing/pre-launch-checklist.md, ../growth-strategy-frameworks/capacity-vs-demand-diagnosis.md, ../offers-pricing-psychology/price-increase-playbook.md, ../customer-lifetime-value-unit-economics/by-stage.md, ../retention-loyalty-memberships/churn-diagnosis.md, ../franchise-multi-location-marketing/new-location-playbook.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# By Stage

What you need to know changes as the book fills. Measure for the decision in front of you. Thresholds here are unsourced working estimates.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## Summary

| Stage | The question | Primary numbers | Stack | Common trap |
|---|---|---|---|---|
| **Launch** (pre-open to about month 3) | Is anything working at all? | Leads per week by source; lead-to-booking rate | Starter, installed before opening day | Launching ads with no tracking and no baseline |
| **Fill the book** (to roughly 80% utilization) | Which channels fill slots cheapest? | Cost per new client by channel; rebook rate by source | Standard | Judging on clicks; changing budgets weekly |
| **Raise prices** (book full, waitlist forming) | Which clients and sources are worth keeping and attracting? | Revenue and visit frequency by source; days to next open slot; churn after price change | Standard plus cohort view | Still buying leads you cannot serve |
| **Scale** (new groomer, van or location) | Can the acquisition system be repeated? | Per-location cost per new client; ramp curve of a new unit | Multi-location | Each unit inventing its own tracking |

## Launch

Install before spending:

- Source field on the new-client record, required from client number one.
- Tagged links on the Google Business Profile, social profiles and any pre-opening signage QR.
- A tracking number or code on grand-opening mailers and flyers.
- GA4 on the site, with the booking domain connected.

What to watch weekly: leads by source, lead-to-booking rate, and where pre-opening interest came from (waitlist sign-ups by source). Expect lumpy data; the aim is to spot zeros. A channel with meaningful spend and no leads after three to four weeks gets fixed or stopped.

Launch offers distort early numbers. Tag founding-offer clients in the lead log so their rebook rate can be read separately ([founding-member-offers](../launch-grand-opening-marketing/founding-member-offers.md)).

Record a baseline even when there is little to record. In six months you will want to know what month one looked like.

## Fill the book

This is where attribution earns the most. Capacity is open, so every additional new client is revenue.

- Run the full monthly channel table ([kpi-dashboard.md](kpi-dashboard.md)) and make one decision a month: cut, hold or add.
- Add call tracking on paid channels once spend passes roughly $500 a month.
- Start the quality view at month four to six: second-visit rate by source. Discount-led channels often look cheap on cost per new client and weak on rebooking.
- Compare cost per new client with what you can afford to pay, from [allowable-acquisition-cost.md](../customer-lifetime-value-unit-economics/allowable-acquisition-cost.md).
- Track fill, too: "days until next open slot" on the weekly pulse tells you when this stage is ending.

## Raise prices

When the next open slot is about three weeks out or more, more leads create waitlists, not revenue. Measurement turns inward.

- **Cut paid acquisition to maintenance** and record what happens to total new-client leads. If they barely move, the paid channels were not the driver.
- **Rank sources by client value**, not count: average ticket, visit interval, add-on rate, no-show rate by source. Export from booking software and join to the lead log by client ID.
- **Measure the price increase itself**: clients lost within 90 days of the change, by tenure and source; revenue per groom before and after. Method: [price-increase-playbook.md](../offers-pricing-psychology/price-increase-playbook.md) and [churn-diagnosis.md](../retention-loyalty-memberships/churn-diagnosis.md).
- **Track turned-away demand.** Log every new inquiry you could not book within their window. That count is the evidence for a price rise or a hire.
- **Keep the source question running.** You will need the history the day you add capacity.

## Scale

Adding a groomer, a van or a location reopens capacity and restarts "fill the book" for the new unit, with the advantage of history.

- **Standardize before cloning.** Freeze the source list, UTM sheet, lead-log layout and dashboard as a template. The new unit copies it on day one.
- **Predict the ramp.** Use your own data: new clients per month by source in the original unit's first six months, adjusted for the new area. Compare actual to plan weekly.
- **Unit-level reporting.** Store or van code in every record and link; a league table of units on lead-to-client rate, cost per new client and new-client rebook rate ([by-business-type.md](by-business-type.md)).
- **Watch cannibalization.** When a second location opens nearby, check how many of its "new" clients were existing clients of the first. Flag transfers in the lead log; they are not acquisitions.
- **Consider heavier tools** only now: shared live dashboard, offline conversion import, a part-time analyst or agency. Keep ownership of accounts ([tools-and-vendors.md](tools-and-vendors.md)).

## Signals that you have changed stage

| Signal | Means |
|---|---|
| Three straight weeks with next open slot beyond 3 weeks | Fill → raise prices |
| Turned-away inquiries exceed about 5 a week | Time to add capacity or price |
| Cost per new client rising while total leads are flat | Channel saturation; shift from more spend to better conversion or retention |
| New unit's lead-to-client rate far below the original's | Process problem at the new unit, not a marketing problem |

## How a groomer makes money with this

- At launch, install the free stack before the first ad or mailer so opening spend teaches you something.
- While filling, make one written budget decision a month, even if it is Hold, and favor the lowest cost per new client that also rebooks; this shortens the time to a full book.
- When full, stop buying leads, log turned-away demand, and use that count to raise prices with confidence.
- When scaling, copy the tracking template to the new unit on day one and compare its ramp to your own history, catching a weak start in weeks instead of quarters.
