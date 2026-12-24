---
title: Measuring Copy — What to Track, How to Test With Small Numbers
domain: marketing
type: copywriting-persuasion
angle: metrics
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [benchmarks.md, revenue-impact.md, playbook.md, calls-to-action.md, ../experimentation-testing/small-sample-testing.md, ../experimentation-testing/test-log-template.md, ../marketing-analytics-attribution/kpi-dashboard.md, ../marketing-analytics-attribution/utm-conventions.md, ../marketing-analytics-attribution/call-and-booking-attribution.md, ../email-sms-marketing/metrics.md, ../paid-search/metrics.md, ../booking-funnel/funnel-map-and-leak-audit.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Measuring Copy

Copy is measured by the action it was written to produce. Each surface has one number that matters, a place to read it, and a simple way to compare versions. A groomer does not need statistics software; a spreadsheet and patience are enough.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## One metric per surface

| Surface | The metric | Formula | Where to read it |
|---|---|---|---|
| Google Business Profile | Actions per view | (calls + booking clicks + website clicks + direction requests) / profile views | GBP performance report |
| Website hero / booking page | Booking start rate; booking completion rate | booking starts / visitors; completed bookings / starts | Analytics plus booking software |
| Google search ad | Click-through rate; cost per booked appointment | clicks / impressions; spend / booked appointments | Google Ads; asset report for headline-level data |
| Meta / Nextdoor ad | Cost per booking or per message started | spend / bookings | Ads manager plus "how did you hear" |
| Reminder text | Confirm rate; no-show rate | confirms / reminders sent; no-shows / appointments | Booking software |
| Rebook nudge | Rebooked within 7 days | bookings within 7 days / nudges sent | Booking software or manual tally |
| Gap-fill text | Fill rate | slots filled / slots offered | Manual tally |
| Win-back message | Reactivation rate | lapsed clients who booked within 30 days / messages sent | Booking software |
| Add-on menu or pre-visit text | Attach rate | visits with at least one add-on / visits | POS report |
| Review request | Review rate | new reviews / requests sent | Count reviews by week |
| Email | Click rate and bookings (not opens) | clicks / delivered; bookings / delivered | Email platform |
| Postcard / door hanger | Redemption rate; cost per new client | codes redeemed / pieces delivered; total cost / new clients | Code tally |
| Price increase notice | Retention through the change | clients active 90 days after / clients active before | Booking software |
| Any SMS | Opt-out rate | STOP replies / messages delivered | SMS platform |

Open rate is left out on purpose: Apple's Mail Privacy Protection pre-loads messages and inflates it (model knowledge; see [`../email-sms-marketing/metrics.md`](../email-sms-marketing/metrics.md)).

Platform averages to compare against are in [benchmarks.md](benchmarks.md). For Google search ads in the Animals & Pets category, LocaliQ's 2026 page lists a 7.49% average click-through rate ([LocaliQ](https://localiq.com/blog/search-advertising-benchmarks/)).

## The health checks

Good copy can raise response while damaging the relationship. Watch three counter-metrics:

- **Opt-outs and unsubscribes** after each send. A spike means the message was unwelcome or too frequent.
- **Complaints and awkward conversations** at the counter. Staff should log them.
- **Quality of new clients**: second-visit rate of clients acquired by a given ad or offer. A headline that brings one-time bargain hunters is a bad headline however high its click rate.

## Setting a baseline

Before changing any copy, record four weeks (or one full grooming cycle, about six to eight weeks, for rebooking measures) of the relevant metric. Write down the exact current wording next to it. Without both you cannot attribute a change.

## Testing with small numbers

A single-location groomer has small samples: perhaps 150-400 texts a month, 300-1,500 site visitors (unsourced estimates). That rules out detecting small differences. Work with the following rules; fuller treatment in [`../experimentation-testing/small-sample-testing.md`](../experimentation-testing/small-sample-testing.md).

1. **Test big differences.** A new promise, a default slot versus an open question (both ask about health and bites before any time is given), an offer versus none. Not a comma.
2. **One change at a time** per surface.
3. **Split fairly.** Alternate versions by client (odd/even client ID, or A to K versus L to Z by surname) or by week (A in weeks 1 and 3, B in weeks 2 and 4). Do not hand-pick who gets which.
4. **Set the stopping point in advance**: for example, 100 sends per version or 8 weeks, whichever comes first.
5. **Look for a large gap.** With 100 sends per version, results of 18 versus 22 bookings are noise; 15 versus 30 is probably real. As a rule of thumb (unsourced estimate), act only when the better version leads by half again or more on at least 15-20 conversions, and re-check the following month.
6. **When in doubt, keep the simpler, more honest version.**

### Worked example (hypothetical)

A salon sends rebook nudges to 240 clients over eight weeks, alternating by client ID.

| Version | Wording | Sent | Booked in 7 days | Rate |
|---|---|---|---|---|
| A | "Time to book Bella's next groom! Call us or book online." | 120 | 17 | 14.2% |
| B | "[Salon]: Bella is due the week of Jan 12. Any change in her health, or any bite, since last time? Reply NO CHANGE and we will send you her usual day and time. If she is hurt or unwell, please call a vet first. Reply STOP to opt out." | 120 | 34 | 28.3% |

B doubles A on a meaningful count. Adopt B, log it, and test the next idea against B. At an $85 average groom, the 17 extra bookings in the period are worth about $1,445 before considering that many of A's non-responders would have booked later anyway. The honest measure of gain is visits per client per year, which takes a few months to show ([revenue-impact.md](revenue-impact.md)).

### Before/after when you cannot split

For a homepage, a profile description or a window sign, compare four weeks before with four weeks after. Guard against seasonality by also comparing with the same weeks last year, and note anything else that changed (an ad campaign, a holiday, a competitor closing).

### Google Ads does the split for you

Responsive search ads rotate up to 15 headlines and 4 descriptions and report on each asset ([Google Ads Help](https://support.google.com/google-ads/answer/7684791)). Monthly: replace the two weakest headlines with new angles. See [`../paid-search/ad-copy-and-assets.md`](../paid-search/ad-copy-and-assets.md).

## Tracking mechanics

- **Links:** UTM parameters on every link in ads, emails, posts and the profile ([`../marketing-analytics-attribution/utm-conventions.md`](../marketing-analytics-attribution/utm-conventions.md)). Never put personal data in a URL.
- **Print:** a unique offer code or QR code per piece and per version.
- **Phone:** ask "how did you hear about us?" and record it; call tracking numbers if volume justifies ([`../marketing-analytics-attribution/call-and-booking-attribution.md`](../marketing-analytics-attribution/call-and-booking-attribution.md)).
- **SMS:** distinct reply keywords per campaign (FRI, TEETH, YES).

## The copy log

One row per piece of copy changed.

| Date | Surface | Old wording | New wording | Metric | Before | After | Sample | Decision |
|---|---|---|---|---|---|---|---|---|
| Jan 5 | Rebook SMS | "Time to book..." | "Bella is due... Any change in health, or any bite?" | Booked in 7 days | 14% | 28% | 120 / 120 | Keep B |

This log, kept for a year, is your swipe file with evidence. A template version is in [`../experimentation-testing/test-log-template.md`](../experimentation-testing/test-log-template.md).

## Review rhythm

- **Weekly (5 minutes):** opt-outs, no-shows, any complaint.
- **Monthly (20 minutes):** the metric for each surface you changed; Google Ads asset report; update the log.
- **Quarterly (60 minutes):** visits per active client, add-on attach rate, new-client second-visit rate; refresh the VOC tally. Roll-up dashboard: [`../marketing-analytics-attribution/kpi-dashboard.md`](../marketing-analytics-attribution/kpi-dashboard.md).

## How a groomer makes money with this

- **Record baselines for five numbers this week**: booking start rate, reminder confirm rate, rebook-in-7-days rate, add-on attach rate, win-back reactivation rate.
- **Run one split at a time**, starting with the rebook nudge, because it has the most sends and the clearest dollar value.
- **Judge acquisition copy by second-visit rate**, not clicks, so you stop paying for one-time clients.
- **Watch opt-outs after every promotional text**; a list you burn is revenue you cannot message later.
- **Keep the copy log.** In a year you will have 10-20 proven lines specific to your market, which no template can give you.
