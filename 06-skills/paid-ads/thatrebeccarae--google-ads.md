---
title: google-ads and the paid-media plugin (thatrebeccarae/claude-marketing)
domain: skills
type: paid-ads
angle: thatrebeccarae--google-ads
skill_name: google-ads (siblings facebook-ads, microsoft-ads, linkedin-ads, tiktok-ads, competitor-ads-analyst)
publisher: Rebecca Rae Barton (thatrebeccarae; install path dgtldept/claude-marketing)
source_url: https://github.com/thatrebeccarae/claude-marketing/tree/main/skills/google-ads
kind: claude-plugin
runs_on: [claude-code, cursor, gemini-cli, github-copilot]
requires: [none for advice; optional Google Ads API credentials for the bundled Python path]
licence: MIT
cost: free
maintenance: "274 stars, last push 2026-12-15, skill version 1.0.0 dated 2026-03-11 (observed 2026-12-24)"
verification: read-skill-text-partial
unread: "no record of reading its five reference files"
jobs: [run-ads, report-results]
grooming_fit: 3
applies_to: [salon, multi-location]
revenue_lever: cost
related: [agricidaniel--paid-ads.md, coreyhaines31--ads.md, comparison.md, ../../01-marketing/paid-search/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# google-ads and the paid-media plugin (thatrebeccarae)

## What it is

A Google Ads expertise and scored-audit skill, one of nine in the `paid-media` plugin of Rebecca Rae Barton's `claude-marketing` repository (57 skills), at [github.com/thatrebeccarae/claude-marketing](https://github.com/thatrebeccarae/claude-marketing/tree/main/skills/google-ads). The skill's own install block points to `dgtldept/claude-marketing`. I read `google-ads` in full and the opening of `facebook-ads`, which has the same structure.

## What it does

- Audits a Google Ads account against a 74-check list and returns a weighted score.
- Advises on campaign types, bidding, audiences, tracking and Performance Max.
- Diagnoses rising cost per acquisition and low Quality Score.

## Trigger conditions

Any question about Google Ads, PPC, search advertising, Performance Max, Shopping, display, YouTube ads or paid search optimization.

## Inputs and outputs

Inputs: account data the user provides (exports or pasted tables) and targets. Outputs: a prioritized audit. For a scored audit the skill requires the agent to read two companion files first, the scoring rules and the checklist, and to grade each check pass, warning, fail, unknown or not applicable, with evidence coverage reported beside the score.

## Tools and connectors required

None for the advisory path. The folder also holds an `.env.example` and a `requirements.txt` for the Google Ads Python library, so a technical user can pull data by API with their own credentials. The example file still asks for a developer token.

## Method it encodes

A fixed audit order: conversion tracking first, then structure, budget and bidding, keywords, ad copy, Shopping, Performance Max, audiences, landing pages, competition, and recommendations ranked by revenue impact. It gives a benchmark table (for example search click-through rate 4 to 6% as good, under 3% as a warning) and a model account tree.

Eight hard rules bind every recommendation, including: never broad match without smart bidding; flag anything with cost per acquisition over three times target; always recommend enhanced conversions; require at least three themed negative lists; no edits during a learning phase; brand and non-brand in separate campaigns; brand exclusions on Performance Max when a brand Search campaign exists. A check is unknown when data is missing, and it must not be failed, passed or estimated.

In the checklist I found three checks that matter for local advertisers: location targeting should be set to people in the area, not people interested in it; an ad schedule should exist when the business has clear hours; and a phone-based business fails if it has no call asset and gets a warning if the asset has no call tracking.

## Quality and depth

Medium to deep. The checklist (24 KB) with IDs and severity weights is the asset; the `SKILL.md` body is a competent summary. The benchmark table is generic, with no source per number. The audit order and scoring idea overlap heavily with [Paid Ads by AgriciDaniel](agricidaniel--paid-ads.md), which is more rigorous about evidence but far heavier to install.

## Maintenance, licence and cost

MIT, free. Repository pushed 2026-12-15; the skill's metadata says it was last tested in March 2026, so platform details may lag.

## Fit for a grooming business

Useful as a lightweight second opinion on a Search account: paste exports, get a graded list. Much of the checklist will be not applicable (Shopping, Merchant Center, YouTube, Demand Gen). The brand and non-brand separation rule and the three-list negative rule are sensible for a salon; the Performance Max guidance is ecommerce-shaped. I found no mention of Local Services Ads in the skill or its checklist. Call tracking appears only as the one call-asset check, with no set-up method. No guidance is tied to small budgets. See [paid search for groomers](../../01-marketing/paid-search/_overview.md).

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Run a scored audit twice a year and fix the critical items first (tracking, location setting, negatives).
- Use the three-times-target rule to stop keywords that spend without booking.
- Ask it to mark which checks do not apply to a single-location service business so the score is honest.

Example prompt: "Run a scored Google Ads audit on these exports for my one-location grooming salon, $800 a month, Search only. Mark Shopping, video and app checks as not applicable. Give me the score with evidence coverage and the five fixes that would save the most money."
