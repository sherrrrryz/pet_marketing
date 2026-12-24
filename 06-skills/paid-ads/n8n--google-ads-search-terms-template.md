---
title: Google Ads search terms analysis workflow (n8n template 15385)
domain: skills
type: paid-ads
angle: n8n--google-ads-search-terms-template
skill_name: Analyze Google Ads search terms and get negative keyword suggestions with OpenAI GPT-5.4-mini
publisher: Zeljislav Petrovic (zepix), on the n8n template library
source_url: https://n8n.io/workflows/15385-analyze-google-ads-search-terms-and-get-negative-keyword-suggestions-with-openai-gpt-54-mini/
kind: agent-template
runs_on: [n8n]
requires: [n8n instance, Google Ads API developer token and OAuth, OpenAI API key, Google Sheets OAuth]
licence: not stated
cost: free template; you pay for n8n hosting and model API calls
maintenance: "listing says last updated 8 months ago (observed 2026-12-24)"
verification: listing-only
jobs: [run-ads, report-results]
grooming_fit: 3
applies_to: [salon, multi-location]
revenue_lever: cost
related: [google--ads-mcp.md, cluster--third-party-ads-mcp-servers.md, agricidaniel--paid-ads.md, comparison.md, ../../01-marketing/paid-search/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Google Ads search terms analysis workflow (n8n template 15385)

## What it is

A free workflow template in the n8n library, included as the non-Claude equivalent for this category. It is a fixed automation, not a conversational skill: it runs on a schedule, pulls search terms from Google Ads, has a language model grade them, and writes a spreadsheet. I read the [listing page](https://n8n.io/workflows/15385-analyze-google-ads-search-terms-and-get-negative-keyword-suggestions-with-openai-gpt-54-mini/), not the workflow file, so verification is listing-only.

## What it does

- Fetches every search term that triggered an ad in the last 30 days, with campaign, ad group, match type, status and metrics.
- Drops terms with fewer than 5 impressions and no clicks.
- Has the model score each term for intent and relevance and suggest exclusions or additions, with match type, level (account, campaign or ad group) and priority.
- Groups recurring problem terms into a themed negative list.
- Writes an "inference summary" of the assumptions the model made where business context was thin.

## Trigger conditions

A schedule trigger every 30 days, plus a manual trigger.

## Inputs and outputs

Input: credentials and, by implication, a description of the business for the model prompt. Output: a new Google Sheet per run with three tabs: search terms analysis, global exclusions list, and inference summary.

## Tools and connectors required

A Google Ads API developer token in a manager account and OAuth with the Google Ads scope, an OpenAI key, and Google Sheets access. The listing asks for a developer token; Google's documentation says developer tokens were retired in September 2026, so the Google step may need updating before this runs. Other models can replace OpenAI in n8n.

## Method it encodes

Report only. In its default form the workflow does not write to the ad account. The listing mentions pushing approved exclusions back to Google Ads as an optional customization the user would build. The inference-summary tab is a good design choice: it makes the model state what it guessed about the business, which is where a generic model goes wrong on a local service.

Other templates seen in the same search, none opened: one that sends wasteful terms to Slack with approve buttons before adding negatives (10718), one that sends wastage alerts to chat tools (14449), a read-only account audit data pull (16310), and a weekly performance email (12288).

## Quality and depth

Shallow by design. One task, done on a timer. No strategy and no memory between runs beyond the spreadsheets. Eight months without an update against an API that changes every few weeks is a risk.

## Maintenance, licence and cost

Free to import. Running cost is n8n (self-hosted or cloud) plus a few cents of model calls a month at small-account volumes (unsourced estimate).

## Fit for a grooming business

The task is the right one. Reviewing search terms is the most valuable recurring job in a small Search account, and most owners never do it. The delivery is the problem: getting API access and wiring three sets of credentials is beyond most groomers. This suits a freelancer or agency running it for several grooming clients, or a future grooming agent that embeds the same loop. Compared with the skills in this folder, the trade is clear: the template runs unattended and cannot be talked to; a skill explains itself but only runs when asked. A groomer would need to edit the model prompt to say what they do and do not offer (for example cats, mobile visits, self-wash, breeds declined), or the relevance scores will be poor. Method background: [paid search for groomers](../../01-marketing/paid-search/_overview.md).

## How a groomer makes money with this

- We read only the listing. Have whoever manages your site read every step of the workflow before connecting accounts, keep it report-only, and set it up once, then read the exclusions tab monthly and add the negatives by hand.
- Use the inference summary to correct the prompt, so next month's list is better.
- If set-up is out of reach, get the same result by exporting search terms and pasting them into an agent with an audit skill.

Example prompt (for the model step inside the workflow): "You are reviewing search terms for a single-location dog and cat grooming salon in Denver. We offer full grooms, baths, nail trims and de-shedding. We do not offer boarding, daycare, training, veterinary care, mobile visits or self-wash. Mark any term about those, about jobs, courses or products, as an exclusion with match type and level."
