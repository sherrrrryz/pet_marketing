---
title: 30-Day Website Conversion Playbook
domain: marketing
type: website-conversion-optimization
angle: playbook
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [cro-audit-checklist.md, metrics.md, homepage-anatomy.md, service-and-pricing-pages.md, trust-signals.md, mobile-and-speed.md, accessibility-ada.md, scripts-and-templates.md, ../booking-funnel/online-booking-ux.md, ../marketing-analytics-attribution/tracking-stack-setup.md]
sourcing: mixed
last_updated: 2026-12-24
---

# 30-Day Website Conversion Playbook

A sequenced plan an owner can run in roughly 12-15 hours total across four weeks (unsourced estimate). Do the weeks in order: measurement first, because without a baseline you cannot tell whether anything worked.

To see the method applied, read the [salon and mobile website teardowns](examples.md).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## Week 1 — Measure and observe (3 hours)

**Day 1: Baseline.**
1. Confirm Google Analytics 4 is installed and receiving data (setup: [`../marketing-analytics-attribution/ga4-basics.md`](../marketing-analytics-attribution/ga4-basics.md)).
2. Mark these as key events: booking completed (or booking-widget opened if the widget is on another domain), tap on phone link, tap on text/SMS link, contact form submit. Exact event list in [`metrics.md`](metrics.md).
3. Record last 30 days: visitors, % mobile, top 5 landing pages, and each conversion count. If you have no event tracking yet, use what you can count by hand: online bookings from new clients in your scheduling software, plus calls logged.

**Day 2: Watch real visitors.**
4. Install Microsoft Clarity — free with no traffic limits, with recordings and heatmaps ([Microsoft](https://learn.microsoft.com/en-us/clarity/faq)). Load it only after consent, keep it off booking and intake forms, and remove it when you finish. Add a line to your privacy policy that you use session analytics; recording tools carry legal risk in some states, so read [`website-privacy-cookies-and-session-replay.md`](../legal-compliance/website-privacy-cookies-and-session-replay.md) first.
5. After 3-5 days, watch 15 mobile recordings of the homepage. Tally: how far they scroll, what they tap, where they leave, any "rage taps" on things that are not links.

**Day 3: Audit.**
6. Run [`cro-audit-checklist.md`](cro-audit-checklist.md) on your phone over cellular data, not Wi-Fi. Score it.
7. Run the homepage and booking page through PageSpeed Insights (mobile tab). Note LCP, INP, CLS against Google's "good" thresholds of 2.5 s, 200 ms and 0.1 ([web.dev](https://web.dev/articles/defining-core-web-vitals-thresholds)).
8. Run the homepage through WAVE (free accessibility checker) and note the error count ([`accessibility-ada.md`](accessibility-ada.md)).

Output of week 1: a one-page baseline and a ranked fix list (use the ICE scoring in [`frameworks.md`](frameworks.md)).

## Week 2 — Fix the first screen and the path to booking (4 hours)

9. **Rewrite the hero** using the formula in [`homepage-anatomy.md`](homepage-anatomy.md): what + where + for whom, a proof line, one primary button, one secondary (call/text). Templates in [`scripts-and-templates.md`](scripts-and-templates.md).
10. **Add a sticky mobile bar** with two buttons: "Book online" and "Call" (or "Text"). Most builders have this as a built-in mobile action bar or a pinned section.
11. **Make the phone number a tap-to-call link** everywhere it appears (`tel:` link), and add an `sms:` link if you take texts.
12. **Shorten the path**: every "Book" button goes straight to the booking page or widget, never to a contact page. New clients answer the bite, health, age and vaccine questions before seeing times, but should not have to create an account ([`../booking-funnel/online-booking-ux.md`](../booking-funnel/online-booking-ux.md)).
13. **Kill the slider/video hero** if PageSpeed flagged LCP above 2.5 s. Replace with one compressed photo (under 200 KB — unsourced rule of thumb) of a finished dog in your actual space.

## Week 3 — Prices, proof, questions (4 hours)

14. **Publish starting prices** by size/coat with what is included, and state what changes the price ([`service-and-pricing-pages.md`](service-and-pricing-pages.md)).
15. **Add proof beside the CTA**: Google rating and review count, two short named reviews, credential badges you actually hold ([`trust-signals.md`](trust-signals.md)). Follow FTC rules on reviews: real reviews, no cherry-picked edits that change meaning ([`../legal-compliance/ftc-reviews-and-endorsements.md`](../legal-compliance/ftc-reviews-and-endorsements.md)).
16. **Add 6-8 FAQs** answering the phone questions you get weekly: vaccines required, how long it takes, matting policy, puppies' first groom, cancellation policy, service area.
17. **Add real photos**: you, the team, the tub and table area, the van interior for mobile. Remove stock photos of dogs you have never groomed.
18. **Show availability or wait time honestly**: "New clients: next openings in about 2 weeks" converts better than a calendar with no slots and prevents wasted calls (model-knowledge observation, not a sourced stat).

## Week 4 — Accessibility, cleanup, measure (3 hours)

19. Fix the top accessibility errors: color contrast on buttons and text, alt text on images, labels on form fields, link text that says where it goes. These overlap heavily with conversion fixes ([`accessibility-ada.md`](accessibility-ada.md)).
20. Check that name, address, phone and hours on the site match your Google Business Profile exactly ([`../local-seo-google-business-profile/citations-and-nap.md`](../local-seo-google-business-profile/citations-and-nap.md)).
21. Submit a real test booking, a test call and a test text from your phone. Confirm each arrives and each fires an event.
22. Start the after-period clock. Do not judge results for at least 4 weeks or 500 visitors, whichever comes later (unsourced rule of thumb for small-sample before/after reads).

## Day 60 — Read results and pick round two

Compare 4-8 weeks after vs. the baseline:

| Metric | Before | After | Note |
|---|---|---|---|
| Visitors | | | Should be similar; if traffic changed a lot, compare rates not counts |
| Booking + call + text conversions | | | |
| Conversion rate | | | Target: +1 to +2 points (hypothetical goal) |
| Mobile LCP | | | Target ≤ 2.5 s |
| New clients booked (from scheduling software) | | | The number that pays you |

Then pick the next round from Clarity recordings: usually service-specific pages, a better pricing table, or the booking widget itself.

## What not to do in the first 30 days

- Do not redesign from scratch or switch platforms unless the platform blocks a sticky bar, fast images or embedded booking ([`website-platforms.md`](website-platforms.md)).
- Do not add a chatbot, pop-up or blog before the hero, prices and proof are right.
- Do not run split tests; you do not have the traffic ([`fundamentals.md`](fundamentals.md)).

## How a groomer makes money with this

- Block three hours this week for Week 1. The baseline is what lets you prove the site is making you money later.
- Ship the Week 2 fixes (hero, sticky bar, tap-to-call, direct booking link) before anything else; they touch every visitor.
- Publish prices and proof in Week 3 and watch whether "how much is…" calls drop and online bookings rise.
- Re-run the audit every quarter; sites decay as plugins, photos and policies change.
