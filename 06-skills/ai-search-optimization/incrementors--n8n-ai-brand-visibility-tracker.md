---
title: Track weekly brand visibility in ChatGPT and Perplexity (n8n template by Incrementors)
domain: skills
type: ai-search-optimization
angle: incrementors--n8n-ai-brand-visibility-tracker
skill_name: Track weekly brand visibility in ChatGPT and Perplexity with Google Sheets, Gmail and Slack
publisher: Incrementors (n8n community template 20597)
source_url: https://n8n.io/workflows/20597-track-weekly-brand-visibility-in-chatgpt-and-perplexity-with-google-sheets-gmail-and-slack/
kind: agent-template
runs_on: [n8n]
requires: [n8n instance, OpenAI API key, Perplexity API key, Google Sheets, Gmail, Slack]
licence: not stated
cost: free template; OpenAI and Perplexity API usage and n8n hosting are paid separately
maintenance: "template page showed an update about two months before 2026-12-24"
verification: listing-only
jobs: [get-found, report-results]
grooming_fit: 3
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [cluster--ai-visibility-tracker-mcp-servers.md, alirezarezvani--aeo.md, local-falcon--mcp-server.md, comparison.md, ../../04-ai/no-code-workflows/setup-and-tools.md, ../../04-ai/ai-x-marketing/ai-search-and-aeo/aeo-audit-checklist.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Track weekly brand visibility in ChatGPT and Perplexity (n8n template by Incrementors)

## What it is

A free workflow template in the n8n template library ([template 20597](https://n8n.io/workflows/20597-track-weekly-brand-visibility-in-chatgpt-and-perplexity-with-google-sheets-gmail-and-slack/)), published by a creator account named Incrementors. It is the non-Claude equivalent in this category: a do-it-yourself AI-visibility tracker that runs on a schedule instead of a subscription dashboard. Verification is the template's listing page only; I did not import the workflow or inspect its nodes. The n8n library has several similar templates (others add Gemini, Claude, Notion, or a DataForSEO back end); this one was chosen as representative because its description was the most complete.

## What it does

Once a week it reads a list of prompts from a Google Sheet, asks each one several times in ChatGPT (with web search) and in Perplexity through their APIs, checks each answer for the brand name and the brand's domain, and writes the results back to the sheet. It emails an HTML summary and posts a Slack alert if the mention rate falls sharply.

## Trigger conditions

A weekly schedule node. It can also be run by hand.

## Inputs and outputs

Inputs, kept in a spreadsheet: brand name, domain, competitor names, how many times to repeat each prompt, the report email address, and the list of active prompts. Outputs: a Results tab (one row per prompt and engine), a History tab (weekly roll-up with overall mention rate, citation rate, share of voice, weak prompts and week-over-week change), an emailed report, and a Slack message when the mention rate drops by ten points or more (the threshold is adjustable).

## Tools and connectors required

An n8n instance (cloud or self-hosted), API credentials for OpenAI and Perplexity, and Google Sheets, Gmail and Slack connections. Nothing works without the two model API keys. No tracker subscription is needed.

## Method it encodes

- **Repeat runs.** Each prompt is asked several times and summarized as a rate with a stability label (always, usually, sometimes, never), which is the right way to treat answers that change between runs.
- **Mention versus citation.** A mention is the brand name in the answer text; a citation is the brand's domain among the cited links.
- **Competitors and sources captured.** It records which competitors were named and which domains were cited most, which is the actionable part.
- **Trend over snapshot.** A history tab and an alert on decline.
- **Spreadsheet as the interface.** The owner edits prompts in a sheet, not in the workflow.

The template page does not describe the exact formulas, and name matching by plain text can miscount a business whose name is a common word.

## Quality and depth

A sensible minimal design that mirrors what paid trackers do. Limits: only two engines, neither of them Google's (so no AI Overviews, AI Mode or Gemini, where local answers lean on Google Business Profile data); API answers can differ from what the consumer apps show; and the queries carry no user location, so "near me" prompts must be rewritten with an explicit city or neighborhood. Community templates are unreviewed code; read the nodes before connecting accounts.

## Maintenance, licence and cost

Free to use from the template page; no licence text was shown. Running cost is API usage: for example 10 prompts × 5 repeats × 2 engines × about 4 weeks is roughly 400 calls a month, which at typical API prices is a few dollars (unsourced estimate), plus n8n hosting.

## Fit for a grooming business

**Local coverage: none by design, but it is easy to localize.** The listing does not mention local businesses or geography. Because the prompts are free text, a groomer simply writes them with the city in ("Who are the best dog groomers in Round Rock, TX for anxious dogs?"). That makes this the cheapest automated way to keep the monthly log that almost every skill in this category recommends. It suits an owner who already uses n8n or has someone who can set it up (see [`04-ai` no-code set-up](../../04-ai/no-code-workflows/setup-and-tools.md)); for anyone else, ten prompts pasted by hand once a month is less work than maintaining a workflow. It tells you *whether* you are named and *who* is cited, never *why*; pair it with [`ai-local-search`](garrettjsmith--ai-local-search.md) for the fixes.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

1. Load 10 prompts: three "best groomer in [city]" variants, three service-specific (cat grooming, mobile, de-shedding), two problem-led (matted doodle, senior dog), two branded.
2. Add the two or three nearest competitors by name.
3. Read the weekly email for two things only: prompts where you are "never" named, and the domains cited for those prompts. Get listed or reviewed on those domains.
4. When a fix ships (new Yelp photos, Bing Places claimed, 15 new reviews), note the date in the sheet and watch the next four weeks.

Example instruction for the person setting it up: "Import the weekly brand-visibility template into n8n. Before connecting any account, walk me through every node and what it sends where. Set repeats to 5, and rewrite my 'near me' prompts to include 'in Round Rock, TX'."
