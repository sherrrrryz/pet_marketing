---
title: analytics (coreyhaines31/marketingskills)
domain: skills
type: analytics-and-reporting
angle: coreyhaines31--analytics
skill_name: analytics
publisher: Corey Haines (coreyhaines31)
source_url: https://github.com/coreyhaines31/marketingskills/blob/main/skills/analytics/SKILL.md
kind: skill-pack
runs_on: [claude-code, cowork, codex, cursor, gemini-cli]
requires: [none; GA4 / GTM / a product-analytics tool if implementing]
licence: MIT
cost: free
maintenance: "68.2k stars, last push 2026-12-22; skill version 2.3.2 (observed 2026-12-24)"
verification: read-skill-text
jobs: [report-results, run-ads]
grooming_fit: 3
applies_to: [salon, mobile, multi-location]
revenue_lever: other
related: [comparison.md, coreyhaines31--attribution.md, alirezarezvani--campaign-analytics.md, anthropic-data--validate-data.md, ../../01-marketing/paid-search/conversion-tracking.md, ../../01-marketing/customer-lifetime-value-unit-economics/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# analytics (coreyhaines31/marketingskills)

## What it is

The tracking-setup skill in Corey Haines's `marketingskills` pack ([source](https://github.com/coreyhaines31/marketingskills/blob/main/skills/analytics/SKILL.md)). It has a `SKILL.md`, three reference files (an event library, a GA4 implementation guide, a Google Tag Manager guide) and an evals file. The main file and all three references were read in full.

## What it does

Helps an agent set up or audit website and product tracking: decide what to track, write a tracking plan, name events, configure GA4 and GTM, define UTM conventions, and check whether a reported number was calculated correctly.

## Trigger conditions

When the user wants to set up or audit analytics, asks what to track or how to name events, mentions GA4, GTM, Mixpanel, PostHog or UTMs, or asks whether a metric is calculated right.

## Inputs and outputs

Input: the business context (it first looks for the pack's shared `.agents/product-marketing.md` context file), current tracking state, tech stack and privacy requirements. Output: a tracking plan table (event, category, properties, trigger, notes), naming conventions, and implementation guidance; or an audit with findings.

## Tools and connectors required

None to produce a plan. Implementing it requires access to the website, GA4 and usually GTM. Pair with [google--analytics-mcp.md](google--analytics-mcp.md) to read GA4 data.

## Method it encodes

Eight numbered principles. The first four are standard: track for decisions, start from the questions, name consistently, keep data clean. The later four are about honest analysis; three matter most here:

- **Compute, do not eyeball.** Every total, rate and change is derived from row-level data with a script or spreadsheet and cross-checked a second independent way.
- **Match observation windows.** A rate divides a numerator and denominator covering the same closed period; a cohort still inside its window is "pending", not failed, and is excluded from the denominator.
- **Findings are observed, causes are hypotheses.** A defect is reported with its location and the standard it breaks; an explanation is worded as "consistent with" until the data shows the mechanism.

Then the mechanics:

- **Event names** in lowercase with underscores, keeping the provider's own names where they exist.
- **UTM link tags** in lowercase with hyphens, one spelling per source, no personal data, and a test of the final link.
- **Partner and AI traffic:** patterns for newsletters, creators and communities, which need a custom channel group in GA4, and an AI-assistant channel read as a minimum.
- **Revenue per visitor by source** over a fixed 30 days, with newer groups marked pending.
- **A validation checklist** before trusting any number.

## Quality and depth

Deep and actively revised. The event library covers marketing sites, software and online shops. It has no phone-tap or appointment-booked event and no UTM example for Google Business Profile, so ask for both.

The setup guides need three checks:

- GA4 keeps detailed data for 2 months by default and 14 at most. Raise it, because clients return every six to eight weeks.
- Some GA4 wording looks dated, such as "conversions" where the main file says key events.
- The sample Meta pixel fires on every page, and consent settings are covered separately. Settle visitor consent before copying it.

## Maintenance, licence and cost

MIT, free. 68,194 stars and a push two days before observation.

## Fit for a grooming business

Split verdict. The **tracking-plan half** is aimed at someone who controls a website and a tag manager. A groomer's bookings mostly happen in a third-party widget, by phone or by text, where GA4 often cannot see them. What a groomer needs is small: tagged links for Google Business Profile, ads, email and social, and three events (booking started, booking completed, phone link tapped).

The **principles half** transfers completely and is worth borrowing even with no website. Matching windows stops a groomer misreading this month's rebook rate; computing every figure makes a monthly report trustworthy. They overlap with [validate-data](anthropic-data--validate-data.md).

For ad-platform tracking, see [conversion tracking](../../01-marketing/paid-search/conversion-tracking.md). Not relevant to home-based groomers without a site.

## How a groomer makes money with this

- Before installing, have someone read the instructions and any scripts, and keep that exact version; a community pack can change after you check it.
- Tag every link you control with UTMs (GBP website button, GBP booking link, Instagram bio, email footer). Within a month GA4 or the booking tool shows which one produces bookings, which is the input to cost per booked new client ([unit economics](../../01-marketing/customer-lifetime-value-unit-economics/_overview.md)).
- Track the tap on the phone number as an event; for many salons it is the largest conversion and the least measured.
- Apply the closed-window rule to rebooking so a new groomer is not judged on clients who have not yet had time to return.

Example prompt:

> Using the analytics skill, give me the smallest tracking plan that works for a grooming salon: a UTM convention for my Google Business Profile, Instagram, email and Google Ads links, and no more than five GA4 events covering booking and phone taps. My site is on Wix and booking happens in an embedded third-party widget. Tell me what I will not be able to see.
