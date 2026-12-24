---
title: local-services-ads-manager (InsightfulPipe local-skills)
domain: skills
type: paid-ads
angle: insightfulpipe--local-services-ads-manager
skill_name: local-services-ads-manager
publisher: InsightfulPipe (Insightful-Pipe)
source_url: https://github.com/Insightful-Pipe/local-skills/tree/main/skills/local-services-ads-manager
kind: skill-pack
runs_on: [claude-code, claude-ai, codex, cursor]
requires: [none; optional InsightfulPipe MCP with Google Ads, CallRail, Google Business Profile, DataForSEO]
licence: MIT
cost: free skill; InsightfulPipe MCP pricing not checked; DataForSEO calls are paid
maintenance: "2 stars, last push 2026-12-10 (observed 2026-12-24)"
verification: read-skill-text
jobs: [run-ads, convert-leads, report-results]
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: cost
related: [garrettjsmith--lsa-ads.md, insightfulpipe--local-lead-ads-planner.md, google--ads-mcp.md, comparison.md, ../../01-marketing/paid-search/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# local-services-ads-manager (InsightfulPipe)

## What it is

An audit skill for a running Google Local Services Ads account, from the vendor InsightfulPipe's free `local-skills` pack (12 skills) at [github.com/Insightful-Pipe/local-skills](https://github.com/Insightful-Pipe/local-skills). I read all four files: `SKILL.md`, the how-to guide, and the sample input and output.

## What it does

- Follows each lead to an outcome and prices booked jobs by job type and area.
- Lists missed calls that were charged, by hour and day type.
- Finds leads that may deserve a credit and drafts the feedback text.
- Compares reviews with nearby rivals and judges whether to raise the budget.

## Trigger conditions

Requests to audit Local Services Ads or "Google Guaranteed", or questions about costly or spam leads.

## Inputs and outputs

With no connection: the last 30 days' lead export, pasted settings (budget, bidding, job types, service areas, hours) and job outcomes. The owner also gives the most a booked job may cost. Without that figure the skill uses the account's own average, which cannot show that the whole account is too expensive. Output: a dated report with verdicts per job type and area, and a list of fixes.

## Tools and connectors required

It runs from pasted exports alone. With the publisher's connector it can also query Google Ads, CallRail and Business Profile directly. The author marks the CallRail and DataForSEO paths, and the budget change itself, as untested. Hours and job types must always be pasted.

## Method it encodes

Booked jobs decide: nothing is called good on cost per lead alone. Eight checks run in order, from charges and booked jobs through areas, missed calls, credits and reviews to budget and settings. Rows with fewer than five charged leads are marked too few to judge.

An answer rate under 90% is a fix. The budget is raised only when it is capped (90% or more used) and cost per booked job is at or under target, in steps of 20%, and only after weak job types and areas are switched off. Google no longer has a dispute button and no longer credits leads for services or areas you do not serve, so those are fixed in settings. Repeat contact within 15 days is not charged again, and a call missed in business hours is charged once the caller waits more than 20 seconds. The agent must never promise a credit or invent detail.

With the connector it can change the Local Services budget and tag CallRail calls, each after a yes to the exact change.

## Quality and depth

The most detailed LSA skill found, with tiny adoption (2 stars). The worked example has every connection live, so it does not show the paste-only route. It also ranks a budget increase first while 16% of phone leads go unanswered. Fix the phones first.

**Lead disputes: this skill is right.** Google no longer supports manual disputes and applies credits automatically after a 30-day assessment ([Google Ads Help](https://support.google.com/google-ads/answer/18550592?hl=en)); job-type and location mismatches are no longer credited ([Local Services Help](https://support.google.com/localservices/answer/15100654?hl=en)). The 15-day and 20-second rules match those pages. The [garrettjsmith skill](garrettjsmith--lsa-ads.md) is out of date on this. Checked 2026-12-24.

The larger gap is the platform: it does not mention Google's phased move of LSA into Performance Max pay-per-lead campaigns ([Google](https://support.google.com/google-ads/answer/17213585?hl=en)). Its queries look for the old campaign type, so the connected route will probably need changes once an account migrates (inference).

## Maintenance, licence and cost

MIT, free. Pushed 2026-12-10.

## Fit for a grooming business

Strong in method: it measures booked appointments per dollar and calls missed while hands are on a dog. Its examples are trades. Whether a given groomer can run these ads is covered in [paid search for groomers](../../01-marketing/paid-search/_overview.md). A solo groomer can use the paste path, which is also safer once an account has migrated.

Two limits matter. A small account split by service and ZIP code will mostly read "too few to judge", so judge the total, or combine two or three months. And the skill never asks whether you have open appointments, so ignore a budget increase when you are booked out.

**Privacy.** The report hides callers' names and full numbers, but the raw data does not. The skill asks for booked jobs with phone numbers, and the connected route passes caller details and call summaries through InsightfulPipe. Before pasting, delete names and addresses, and mark each lead booked or not yourself so phone numbers can go too (keep a simple code for repeat callers). If you record calls, check your state's consent rule.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version. Before sharing an export, delete card details, addresses and anything the job does not need, and use a client number instead of names and phones where you can.

- Mark booked leads daily, then export monthly. Cut services or ZIP codes only where at least five charged leads show a booked-job cost well above your ceiling.
- Use the missed-call table to decide if you need an answering service.
- Submit the drafted feedback on poor leads through Google's lead survey; treat any credit as a bonus, not a plan.

Example prompt: "Here is my Local Services lead export for the last 30 days, with names, addresses and phone numbers removed, and my settings. A new grooming client is worth about $450 in year one and I'll spend up to $60 to win one. Show cost per booked client by service and ZIP, list every charged call I missed and when. I have about 10 open appointments a week, so tell me whether to change my budget."
