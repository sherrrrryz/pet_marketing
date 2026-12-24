---
title: Local Business Ads Claude Skills (mardab96, AdLume) - 20 read-only checks for Google and Meta ads
domain: skills
type: paid-ads
angle: mardab96--local-business-ads-skills
skill_name: local-business-ads-claude-skills (20 skills)
publisher: mardab96 (AdLume)
source_url: https://github.com/mardab96/local-business-ads-claude-skills
kind: skill-pack
runs_on: [claude-code]
requires: [CSV exports from Google Ads or Meta, booking or client list with source, Python 3]
licence: MIT
cost: free; the publisher sells an ad agent called Lumy
maintenance: "0 stars, created 2026-11-18, last push 2026-12-23 (observed 2026-12-24)"
verification: read-skill-text-partial
unread: "18 of the 20 skill files, the Python helpers, and part of the data-export guide"
jobs: [run-ads, report-results]
grooming_fit: 4
applies_to: [salon, mobile, multi-location]
revenue_lever: acquisition
related: [comparison.md, anthropic-small-business--ad-manager.md, coreyhaines31--conversion-tracking.md, insightfulpipe--local-services-ads-manager.md, ../../01-marketing/paid-search/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Local Business Ads Claude Skills

## What it is

Twenty small skills for local businesses that buy calls and forms through Google or Meta ads. Each reads an export and returns a verdict. None changes an account. The examples are clinics, trades, real estate and law firms; pets are not mentioned.

## What it does

The most useful for a groomer:

- **Cost per booked job** by channel, counted from the booking system and not from the ad platform.
- **Lead to booked by campaign**, ignoring leads too young to have booked.
- **Ad schedule vs answer rate**: hours when ads run and nobody picks up.
- **Service area spend**, for money spent outside your towns.
- **Search term filter** for job seekers, do-it-yourself and out-of-area searches.
- **Scale or hold**, and a **weekly readout**.

Others check call and form tracking, click IDs, landing pages, contact forms, brand searches and Meta lead forms.

## Trigger conditions

Questions such as "what does a booked job cost us" or "when should ads run".

## Inputs and outputs

In: CSV exports, screenshots or page text. Out: a table giving finding, evidence, verdict, confidence and next step.

## Tools and connectors required

Claude Code on macOS or Linux (Windows through WSL), with Python. Uploading one skill to claude.ai breaks it, because all 20 share a common folder.

## Method it encodes

**A shared rulebook of 31 numbered thresholds.** Most are labelled as the author's own working rules, and the platform figures carry a source and check date. The ones that matter to a groomer:

- Under 20 booked jobs per channel, the answer is "needs data", never a guess.
- Small accounts pool similar campaigns on one platform over 90 days.
- A lead counts only after 14 days.
- Review a channel when a booking costs half or more of one job's gross profit.
- Look at a junk search from five clicks; other searches need 30.
- Low answer rates are a staffing problem before they are an ad problem.

## Quality and depth

Strong on evidence and honest about unverified numbers. Two of the 20 skill files, the README, the full threshold list and the output rules were read. The helpers were neither read nor run.

## Maintenance, licence and cost

Five weeks old, updated the day before this check, no stars. The README ends by advertising the publisher's paid agent.

## Fit for a grooming business

The closest match found to a $300 to $1,500 monthly budget. It still will not judge a tiny account: at three bookings a month from ads, even 90 days falls short of 20. One change is essential. It compares cost with the profit on **one** job, but a groomer's client returns, so use first-year gross profit and keep that choice fixed. It ignores Local Services Ads and open slots.

## How a groomer makes money with this

- Before installing, have someone who reads code check the instructions and scripts, and keep that exact version: 18 of the 20 skills and the Python helpers were not read. Remove client names and contact details from your exports.
- Run the answer-rate check first. A groomer with a dog on the table misses calls the ads have already paid for.
- Then cut out-of-area and junk searches.
- Raise the budget only when bookings, not clicks, support it and next week has openings.

Example prompt: "Use Cost Per Booked Job. Attached: 90 days of ad spend by channel and my new clients with how they found us. Count a completed first groom as a booked job. Use first-year gross profit of $210 per client. If there is too little data, say so and tell me what to collect."
