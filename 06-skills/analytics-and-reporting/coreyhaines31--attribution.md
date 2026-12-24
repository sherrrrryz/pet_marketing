---
title: attribution (coreyhaines31/marketingskills)
domain: skills
type: analytics-and-reporting
angle: coreyhaines31--attribution
skill_name: attribution
publisher: Corey Haines (coreyhaines31)
source_url: https://github.com/coreyhaines31/marketingskills/blob/main/skills/attribution/SKILL.md
kind: skill-pack
runs_on: [claude-code, cowork, codex, cursor, gemini-cli]
requires: [none for interpretation; a website plus an analytics tool for the build track]
licence: MIT
cost: free
maintenance: "68.2k stars, last push 2026-12-22; skill version 1.2.1 (observed 2026-12-24)"
verification: read-skill-text
jobs: [report-results, run-ads]
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [comparison.md, coreyhaines31--analytics.md, alirezarezvani--campaign-analytics.md, callrail--mcp.md, ../../01-marketing/customer-lifetime-value-unit-economics/_overview.md, ../../01-marketing/customer-lifetime-value-unit-economics/cac-and-payback.md, ../../01-marketing/paid-search/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# attribution (coreyhaines31/marketingskills)

## What it is

The skill in Corey Haines's `marketingskills` pack for answering "which marketing actually produced this revenue" ([source](https://github.com/coreyhaines31/marketingskills/blob/main/skills/attribution/SKILL.md)). A long `SKILL.md` with five reference files (models, measurement approaches, playbooks by business type, demo-form attribution, first-party tracking), all read in full.

## What it does

Two tracks. **Interpretation**: choose a model, choose a measurement approach, and reconcile the conflicting numbers reported by ad platforms, web analytics, the CRM and customers themselves. **Own your attribution**: instrument first-party tracking that joins an anonymous website visit to a later conversion, including a conversion that completes on someone else's domain such as a hosted booking page.

## Trigger conditions

When the user asks which marketing drives revenue, whether a channel is really working, which numbers to trust, or how to credit word of mouth, podcasts and other untrackable sources.

## Inputs and outputs

Input: the conflicting numbers and the decision they inform; business type, sales cycle and primary conversion (read from the pack's shared context file if present). Output: an "attribution readout": the question, the chosen source of truth, a table of what each source claims per channel with the gap, the tolerance and a judgment, and an allocation with stated confidence.

## Tools and connectors required

None for interpretation. The build track needs control of the website, an analytics tool that can merge identities, and a booking tool that carries tracking data through and reports each booking back automatically. Calendly, for one, passes only UTM link tags.

## Method it encodes

- **Expectation setting.** Attribution is directional; every model is an opinion; platform-reported conversions always sum to more than real conversions.
- **Three paradigms** (multi-touch, mix modelling, incrementality) and a blunt sizing rule: on a small budget with a short cycle, clean UTMs, last-non-direct click and a self-reported survey beat a sophisticated model, with an occasional on/off test of one channel.
- **Self-reported attribution as a first-class signal.** Ask "how did you first hear about us?" at the moment of conversion, plus "what made you look now?". Keep the original words beside a tidy channel name, allow "unknown", and record whether the source was self-reported, tracked or guessed. Start the question as optional: a required field can cost bookings and invite filler answers.
- **Reconciliation rules.** Pick one source of truth for the count, normally the system where money is recorded. Never add up conversions across platforms. Count the bookings that could not be linked. Report "platforms claim N, we can verify M" and carry source and date range on every figure.
- **Settings fix without a developer**: exclude your own login, checkout and booking addresses from referral sources, so they stop taking credit.
- **Build-track guardrail**: pass only an anonymous ID to a third-party page.

## Quality and depth

Deep, opinionated and explicit about its own limits and its boundaries with neighbouring skills. Its business-type playbooks are B2B SaaS, e-commerce and blended product-led; there is no local-service playbook in any file. The build track does not discuss visitor consent, so check privacy rules before adding tracking.

## Maintenance, licence and cost

MIT, free; 68,194 stars; pushed two days before observation.

## Fit for a grooming business

The interpretation track fits a groomer better than anything else in this category, because it takes word of mouth seriously. A typical case: Google Ads claims 14 conversions, the booking software shows 22 new clients, and most say a neighbour sent them. The skill's answer is right for grooming: the booking software is the count, everything else explains where those 22 came from, and the claims are never added up.

What does not transfer: mix modelling and formal holdout tests need budgets no single salon has, and the build track is developer work, justified only for a multi-location brand. Phone calls are barely covered; see [callrail--mcp.md](callrail--mcp.md).

## How a groomer makes money with this

- Before installing, have someone read the instructions and any scripts, and keep that exact version; a community pack can change after you check it.
- Ask "How did you first hear about us?" as an optional free-text question online, or in person at first check-in, and record the answer. It is the simplest way to see referrals, vet recommendations and neighbourhood groups.
- Once a month, divide each channel's spend by new clients in the booking software who named that channel. Treat it as directional, since people misremember, but use it rather than the ad platform's figure in [CAC and payback](../../01-marketing/customer-lifetime-value-unit-economics/cac-and-payback.md).
- Before cutting a channel that "has no conversions", pause it for a few weeks outside holiday peaks and see whether new-client bookings, branded search and direct visits fall.

Example prompt:

> Using the attribution skill: last month Google Ads reported 14 conversions on $420, Meta reported 9 on $180, my booking software shows 22 new clients, and intake answers were Google 9, neighbour or friend 7, Instagram 3, vet 2, blank 1. Give me an attribution readout with the booking software as source of truth and a defensible cost per booked new client for each paid channel, with confidence levels.
