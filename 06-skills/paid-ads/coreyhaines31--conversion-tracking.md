---
title: conversion-tracking (coreyhaines31/marketingskills)
domain: skills
type: paid-ads
angle: coreyhaines31--conversion-tracking
skill_name: conversion-tracking
publisher: Corey Haines (coreyhaines31)
source_url: https://github.com/coreyhaines31/marketingskills/tree/main/skills/conversion-tracking
kind: skill-pack
runs_on: [claude-code, claude-ai, cowork, codex, cursor, gemini-cli]
requires: [none; Google Tag Manager access helps; the user performs ad-account steps]
licence: MIT
cost: free
maintenance: "68.2k stars, last push 2026-12-22, skill version 1.1.0 (observed 2026-12-24)"
verification: read-skill-text-partial
unread: "most detection scripts, plus the JSON import files they are packaged in"
jobs: [run-ads, report-results]
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [coreyhaines31--ads.md, google--ads-mcp.md, comparison.md, ../../01-marketing/paid-search/_overview.md, ../../01-marketing/booking-funnel/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# conversion-tracking (coreyhaines31/marketingskills)

## What it is

A set-up-and-audit skill for ad conversion tracking, from Corey Haines's `marketingskills` pack: [skills/conversion-tracking](https://github.com/coreyhaines31/marketingskills/tree/main/skills/conversion-tracking).

I read `SKILL.md`, all nine references, both asset guides and the test prompts. Of the 28 scripts I read six in full (two Python helpers and the phone, thank-you page, Acuity and Wix Bookings detectors); the rest I checked by header and purpose only.

## What it does

- Sets up tracking to Google Ads, Meta, GA4, LinkedIn, TikTok and Microsoft.
- Audits tracking that is missing, doubled or mismatched.
- Compares server-side options with dated prices.
- Hands over a ready snippet for a named form or booking tool.

## Trigger conditions

Requests to set up, audit or fix conversion tracking, or questions about missing or doubled conversions.

## Inputs and outputs

Inputs: what counts as a conversion, where it must land, and which tool runs the moment. The agent inspects the site first, then asks once for the rest. Outputs: a Tag Manager import file or snippet, click-by-click account steps, and a verification checklist.

## Tools and connectors required

None. The scripts need no passwords or API keys: the build script takes only public tag IDs, and the detectors run in the visitor's browser. The owner performs the ad-account steps.

## Method it encodes

Fire on confirmed success, never on a button click. A tag firing is not a conversion arriving. Label each finding observed, reported or inferred. Diagnose before changing anything, and never test on a live site without a yes.

**References a groomer needs**

- *Google Ads* is the most useful. It compares phone-link taps (intent only), Google's free number for calls from ads, Google's free number swap on the website, paid call trackers, and importing booked calls. The two free Google methods cover different calls and should run together. The call-length threshold defaults to 60 seconds and should drop if bookings finish faster. On mobile, the tap-to-call link must be swapped as well as the visible number.
- *Conversion moments* explains how each booking tool signals success.
- *Audit playbook* and *discrepancies* explain what is normal: a 10 to 30% gap between Google Ads and GA4, and unreliable figures for the last three days.
- *Meta*, if you run Facebook or Instagram ads.

**References to skip:** ecommerce, LinkedIn and Microsoft, and most of server-side. The "platform calendar" of breakages covers only Shopify and WooCommerce.

## Quality and depth

Very deep and honest about limits. There are detectors for 22 form and booking tools, including Acuity, Calendly, Cal.com, Wix Bookings and Squarespace forms, plus four universal patterns.

Cautions:

- **Vendor interest.** The detectors were contributed by the makers of Converly, a paid tool in the server-side comparison, who also make Attributer. The skill requires disclosure when it names either.
- **Call ads.** It still lists call ads without saying Google has [ended creation of them and stops serving them in February 2027](https://support.google.com/google-ads/answer/16598240?hl=en). Use call assets.
- **Customer data.** It recommends switching on hashed email and phone matching early. Its consent advice centres on cookie banners and says nothing about telling customers. Google requires you to [disclose the sharing, and get consent where the law requires it](https://support.google.com/google-ads/answer/7475709?hl=en). It also mentions call recording without the consent rules, which vary by state.

## Maintenance, licence and cost

MIT, free, pushed 2026-12-22.

## Fit for a grooming business

High for calls. Bookings depend on your software. MoeGo, Gingr, DaySmart, Vagaro, Booksy, Setmore and Square Appointments are not covered. If booking happens in an embedded frame or on the vendor's own site, the generic patterns cannot see it. You need the vendor to return customers to a thank-you page on your site, offer its own tracking field, or send bookings out through an integration. Even a tracking field on the vendor's domain can lose the link back to the ad click.

Texts are a gap: the phone detector ignores text links, and no reference covers them. Local Services Ads are not covered either.

Paid server-side tools can wait. Feeding customer outcomes back for bidding also needs volume most groomers lack, though importing booked clients for reporting only has no minimum. See [paid search for groomers](../../01-marketing/paid-search/_overview.md).

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Before adding any snippet or script to your site, have whoever runs the site read it. Leave customer-data matching (hashed email and phone) off until your privacy notice covers it and you have any consent required.
- Before spending, set up both free Google call methods and one booking conversion, then prove a test booking arrives.
- Ask your booking vendor: "Can customers return to a page on my website after booking?"
- Count text leads by hand, asking each new client how they found you.
- Run the audit when Google shows clicks but no conversions.

Example prompt: "My salon site is on Squarespace with an embedded booking widget and a click-to-call number. I'm starting a $600/month Google Search campaign. Set up tracking so a completed booking and a real phone call each count once. Tell me first whether my booking widget can be tracked, then exactly what to click and how we verify a test arrived."
