---
title: Performance Max for a Local Grooming Business — Store Goals, Lead Gen and When It Wastes Money
domain: ai
type: ai-paid-ads
angle: pmax-for-local-services
applies_to: [salon, mobile, multi-location]
revenue_lever: acquisition
related: [_overview.md, local-services-ads-and-ai.md, ai-max-and-search-smart-bidding.md, budget-and-bidding-guardrails.md, conversion-tracking-for-ai-bidding.md, mistakes-and-failure-modes.md, ai-ad-creative.md, ../../../01-marketing/paid-search/, ../../../01-marketing/paid-search/performance-max-and-smart-campaigns.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Performance Max for a local grooming business

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## Three different things now carry the "Performance Max" name

| Flavor | Where ads run | You pay for | Fit for a groomer |
|---|---|---|---|
| **Pay-per-lead goals** (the former Local Services Ads) | Search and Maps only | Valid leads | Best first step. See [local-services-ads-and-ai.md](local-services-ads-and-ai.md) |
| **Store goals** (former Local campaigns) | Search, Maps, YouTube, Display, Gmail, Discover, tuned to your physical location | Clicks / impressions | Sometimes useful for a storefront salon; weak for one location on a small budget |
| **Standard (online goals)** | All Google inventory | Clicks / impressions | Only with clean conversion tracking and roughly $1,000+ a month |

This file covers the second and third. The pay-per-lead version shares the name but not the behavior: Google states it serves only on Search and Maps and is keywordless ([Google Ads Help](https://support.google.com/google-ads/answer/17213585)).

## Performance Max for store goals

**What it is.** A campaign that promotes your Business Profile location across Google and optimizes to offline outcomes: store visits, store sales, and "local actions" such as call clicks and direction clicks ([Google Ads Help](https://support.google.com/google-ads/answer/12971048)).

**The catch for a single salon.** Google recommends at least 10 locations for campaigns using store visits or store sales, and at least 5 locations for campaigns using local actions ([Google Ads Help](https://support.google.com/google-ads/answer/12971048)). Store-visit measurement also requires an account that already qualifies for it. A one-location groomer falls below both recommendations, so the campaign optimizes to direction clicks and call clicks, which are weak signals for an appointment business. People do not walk in for a groom.

**Local customer optimization (new in 2026).** A setting inside store-goals campaigns that prioritizes people who are near or interested in your area and ready to act, across Maps, Waze and local Search formats. It is available only on campaigns optimizing solely to offline goals and is not compatible with online goals ([Google Ads Help](https://support.google.com/google-ads/answer/17198659); [Search Engine Land](https://searchengineland.com/google-adds-local-customer-optimization-to-performance-max-484785)).

**When store goals is worth a test**

- A storefront salon with walk-in services (nail trims, self-wash, retail) where a visit is the sale.
- A chain with 5+ locations.
- A grand opening where awareness inside a 3-mile radius is the goal for four weeks.

**Setup outline** ([Google Ads Help](https://support.google.com/google-ads/answer/13717300))

1. Link your verified Google Business Profile to Google Ads (Tools > Data manager, or the location asset step in campaign creation).
2. New campaign > objective "Local store visits and promotions" > Performance Max.
3. Choose the location(s). Set a daily budget and an end date four to six weeks out.
4. Assign values to goals. Google's own example is store visit $25, call $10. For a groomer with no store-visit eligibility, value call clicks higher than direction clicks.
5. Turn on Local customer optimization in "Budget and bidding optimization".
6. Add assets: 5+ headlines, 5 descriptions, 10+ real photos, logo, one video of at least 10 seconds (if you add none, Google may auto-generate one).

## Standard Performance Max for leads

Standard PMax can drive bookings and calls for a groomer, but it is the campaign type most likely to waste a small budget. Reasons:

1. **It optimizes to the cheapest conversion.** If "phone click" or "page view" is counted, it finds cheap versions of those on Display and YouTube. Search Engine Land's lead-gen guidance describes PMax defaulting to cheap conversions unless goals are tied to quality outcomes ([Search Engine Land](https://searchengineland.com/how-to-reduce-low-quality-leads-from-performance-max-campaigns-468687)).
2. **It needs data.** Google's lead-gen best practices point to target-based bidding only at 15+ conversions in 30 days ([Google Ads Help](https://support.google.com/google-ads/answer/13775965)). At $400 a month you will not have that.
3. **It competes with your own Search campaign and brand name.** Without a brand exclusion it will happily spend on people searching your salon's name, who would have come anyway.
4. **Spam form fills.** PMax lead forms attract bots. Google recommends lead-specific goals (qualified lead, book appointment) which trigger extra invalid-traffic protection, and reCAPTCHA or qualifying questions on forms ([Google Ads Help](https://support.google.com/google-ads/answer/13775965)).

### Controls that now exist (use all of them)

- **Campaign-level negative keywords**, available to all PMax advertisers, applying to Search and Shopping inventory ([Google Ads Help](https://support.google.com/google-ads/answer/16451273)). Paste the grooming negative list from [ad-account-audit-prompts.md](ad-account-audit-prompts.md).
- **Search terms reporting** for all PMax campaigns ([Search Engine Land](https://searchengineland.com/google-expands-performance-max-asset-search-term-reporting-capabilities-451068)).
- **Channel performance report** on the Insights page, showing spend and conversions by Search, YouTube, Display, Gmail, Discover, Maps ([Google](https://support.google.com/google-ads/answer/16451273)).
- **Budget report** projecting end-of-month spend ([Google, 2026 updates](https://business.google.com/us/accelerate/resources/articles/new-performance-max-steering-and-reporting-updates-coming-in-2026)).
- **Brand exclusions** (campaign settings) so it does not bid on your own name.
- **Location: "Presence" only.** In Locations > Location options choose people in or regularly in your area, not "presence or interest".
- **Final URL expansion off**, or exclude pages such as careers, blog and policies, so traffic lands on the booking page.

### A go / no-go test for standard PMax

Run it only if all five are true:

- [ ] Booking completions and qualified calls are tracked as primary conversions (not clicks or page views).
- [ ] You have 15+ real conversions a month from Search or LSA already.
- [ ] You can give it $25+ a day for 6 weeks without touching it (unsourced estimate of a workable floor).
- [ ] You have 10+ real photos and one short video of your own dogs and shop.
- [ ] Your LSA and Search campaigns are already limited by available searches, not by budget.

If any box is empty, the money does more in LSA or Search.

### Reading the result after 6 weeks

Open Insights > Channel performance. Healthy for a groomer: most conversions from Search and Maps, cost per booked appointment within 1.5× your Search campaign. Unhealthy: most spend on Display or YouTube with conversions that are short calls or forms from outside your area. If unhealthy, pause it; there is no dial that fixes a channel mix on a small budget.

## Worked example

A salon spends $900 a month: $450 LSA, $450 Search. LSA yields 18 leads at $25; Search yields 12 leads at $37.50. The owner moves $300 from Search to a new standard PMax campaign with "phone click" as a conversion. PMax reports 40 conversions at $7.50 and looks like the best campaign in the account. The front desk logs 5 real enquiries from it, 2 booked. Real cost per booked appointment: $150, against about $50 to $75 for the other two. The reported number was true and useless. The fix was either to change the conversion to booked appointments and wait, or to move the $300 back. (Illustrative numbers; unsourced estimate.)

## How a groomer makes money with this

- Treat "Performance Max" as three products. Say yes to pay-per-lead, maybe to store goals for walk-in services, and not yet to standard PMax until the five-box test passes.
- If you run standard PMax, add negative keywords, brand exclusion and presence-only location on day one, and check the channel report every two weeks.
- Judge it by booked appointments counted at the front desk or in your grooming software, never by the platform's conversion count alone.
- Multi-location groups with 5+ sites should test store goals with Local customer optimization, one campaign per metro, and compare cost per booked appointment against Search.
