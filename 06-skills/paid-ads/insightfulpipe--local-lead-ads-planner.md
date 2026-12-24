---
title: local-lead-ads-planner (InsightfulPipe local-skills)
domain: skills
type: paid-ads
angle: insightfulpipe--local-lead-ads-planner
skill_name: local-lead-ads-planner
publisher: InsightfulPipe (Insightful-Pipe)
source_url: https://github.com/Insightful-Pipe/local-skills/tree/main/skills/local-lead-ads-planner
kind: skill-pack
runs_on: [claude-code, claude-ai, codex, cursor]
requires: [none; optional InsightfulPipe MCP with CallRail, Google Business Profile, Google Sheets]
licence: MIT
cost: free skill; InsightfulPipe MCP pricing not checked
maintenance: "2 stars, last push 2026-12-10 (observed 2026-12-24)"
verification: read-skill-text
jobs: [run-ads, report-results]
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: cost
related: [insightfulpipe--local-services-ads-manager.md, cluster--other-platform-ads-connectors.md, comparison.md, ../../01-marketing/paid-search/_overview.md, ../../01-marketing/customer-lifetime-value-unit-economics/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# local-lead-ads-planner (InsightfulPipe)

## What it is

A skill that grades spend on local lead platforms (Yelp Ads, Angi, Thumbtack and Nextdoor Ads) by booked jobs. It is part of InsightfulPipe's free `local-skills` pack at [github.com/Insightful-Pipe/local-skills](https://github.com/Insightful-Pipe/local-skills/tree/main/skills/local-lead-ads-planner). The `SKILL.md` is 17 KB, with a short how-to-use page and sample input and output files.

## What it does

- Cleans a lead list and scores each platform on cost per booked job.
- Sets the most a lead can cost from the owner's own margin.
- Gives a verdict per platform, then per category and service area.
- Compares your profile with neighbouring businesses (you supply their numbers), sets a reply-time target, and drafts credit requests.

## Trigger conditions

Questions such as whether Yelp ads are worth it, Thumbtack against Angi, or which lead source to cut.

## Inputs and outputs

Inputs: per platform, the billing model and spend from invoices; one row per lead with platform, time, ZIP, service, first reply time, outcome and job value; services, ZIP codes and hours; and two owner numbers, gross margin per job and the share of gross profit they will spend to win it. Output: a dated report with a verdict per platform, the top five actions, and a list of what could not be checked.

## Tools and connectors required

None. The four lead platforms have no connector in the publisher's product, so their numbers come from exports, invoices and screenshots. CallRail, Business Profile and Google Sheets can be read through the publisher's MCP; the CallRail path is marked untested. With CallRail connected it can mark junk calls and tag leads, only after you approve the exact change.

## Method it encodes

The window is the 90 complete days ending 14 days before today, so recent leads have had time to book; a job counts if booked within 30 days of its lead. The ceiling on lead cost comes from the business's own economics: job value times margin times the share of profit you will spend (default 40%). Answered calls under 60 seconds are dropped; missed calls count as leads.

Verdicts are scale, keep, fix first, cut or not graded. A platform needs 10 valid leads in the window to be graded and 10 booked jobs to earn "scale", which means a 20% budget step and a 30-day recheck. "Fix first" means slow replies, missed calls, junk leads or a weak service may explain the cost. The reply-time target comes from your own booking rates, falling back to 30 minutes.

Credit drafts are for Angi and Thumbtack. Yelp and Nextdoor bill by click or impression, so the skill drafts only a billing review, and only after three or more spam leads within seven days.

## Quality and depth

I read the skill and its how-to-use page in full; there is no separate reference file. I only sampled the example output. Deep on unit economics. It is the only skill found that covers Yelp Ads, Nextdoor Ads, Angi or Thumbtack. Limits: no live data from those platforms, very low adoption, vendor-authored.

## Maintenance, licence and cost

MIT, free, pushed 2026-12-10.

## Fit for a grooming business

Good, with re-framing. Yelp and Nextdoor are the two platforms here that groomers actually buy (unsourced estimate). The examples are trades, and the 50% margin fallback is a trades figure, so supply your own. A solo groomer can fill in the outcome column by hand.

Two cautions. First, a small spender may get "not graded": in the publisher's sample, $540 on Nextdoor produced eight leads and no verdict. You still get the cost ceilings. Second, the skill prices a single job, while a grooming client typically rebooks every four to eight weeks (unsourced estimate). Ask for a second ceiling based on first-year value (see [unit economics](../../01-marketing/customer-lifetime-value-unit-economics/_overview.md)). The score stays at 4. For reply times, see `../../05-lead-conversion/_taxonomy.md`.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Once a quarter, list every Yelp and Nextdoor lead with whether it booked, and let the skill decide which platform to keep.
- Set a hard ceiling per lead before buying, and stop buying above it.
- Use the reply-time finding to decide on a text-back or answering service.

Example prompt: "I spent $420 on Yelp Ads and $300 on Nextdoor Ads over the last three months. Here is each lead with date, ZIP, service asked for, how fast I replied, and whether they booked. My gross margin on a groom is about 60%. Show the most I should pay per lead twice: once on an $80 first groom and once on $450 of first-year sales. If a platform has too few leads to grade, say so."
