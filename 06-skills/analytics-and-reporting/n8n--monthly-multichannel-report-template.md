---
title: n8n template 20271 — AI-written multi-channel ad performance PDFs (Rahul Joshi)
domain: skills
type: analytics-and-reporting
angle: n8n--monthly-multichannel-report-template
skill_name: "Send AI-written multi-channel ad performance PDFs with GA4, Google Ads, Meta and GoHighLevel"
publisher: Rahul Joshi (n8n community creator)
source_url: https://n8n.io/workflows/20271
kind: agent-template
runs_on: [n8n]
requires: [n8n instance, GA4 OAuth, Google Ads OAuth plus developer token and manager account ID, Meta access token, OpenAI API key, PDFShift API key, Google Drive, GoHighLevel token]
licence: not stated
cost: template free; needs n8n hosting plus paid OpenAI, PDFShift and GoHighLevel accounts
maintenance: "listing says last updated about 3 months before 2026-12-24"
verification: listing-only
jobs: [report-results, run-ads]
grooming_fit: 2
applies_to: [multi-location]
revenue_lever: other
related: [comparison.md, anthropic-marketing--performance-report.md, windsor-ai--claude-plugin.md, cluster--digital-marketing-pro-reporting.md, ../../01-marketing/customer-lifetime-value-unit-economics/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# n8n template 20271: AI-written multi-channel ad performance PDFs

## What it is

A free workflow template in the n8n template library ([listing](https://n8n.io/workflows/20271)) by community creator Rahul Joshi. It is included as the non-Claude equivalent in this category: instead of a skill an agent loads on request, it is a scheduled automation that produces a monthly report with no one asking. **Verification: the listing page only**; the workflow JSON was not opened or run.

Other n8n reporting templates surfaced in the same search and were not opened: 12124 (GA4, Google Ads, Meta Ads and HubSpot, weekly and monthly routes), 10062 (monthly Google Ads analysis to Slack), 13993 (weekly GA4 summary by email).

## What it does

Per the listing, on the first of each month it loads a roster of clients, pulls current and previous period numbers from GA4, Google Ads and Meta Ads for each, merges them into one KPI model with period-over-period changes, has an OpenAI model write an executive summary and recommendations, renders a branded HTML report to PDF, saves it to Google Drive and emails it to the client through GoHighLevel.

## Trigger conditions

A schedule: 9:00 AM on the first day of the month. No conversational trigger.

## Inputs and outputs

Input: a client roster (IDs and email addresses) configured inside the workflow, and credentials for every service. Output: a PDF report per client, a Drive link, and an email with the PDF attached.

## Tools and connectors required

The longest dependency list in this folder: an n8n instance; GA4 and Google Drive OAuth; Google Ads OAuth with a developer token and a manager account ID; a Meta access token with ad account IDs; an OpenAI API key; a PDFShift API key; and a GoHighLevel private integration token, location ID and sender address. Missing any one stops the run. There is no paste-in fallback.

## Method it encodes

A fixed pipeline rather than a method: compute the two date windows, fetch, merge into one model with blended paid-media metrics, summarise with a small language model that returns structured JSON, template into HTML, convert, store, send. The analytical content is whatever the model writes from the KPI table; the listing describes no validation step, benchmark set or attribution logic.

## Quality and depth

Cannot be judged from a listing. Structurally it shows the trade-off between a template and a skill. The template is hands-off and repeatable but rigid: its metric set is fixed in code nodes, and changing "what counts as a conversion" means editing the workflow. A skill is flexible and conversational but someone has to ask.

## Maintenance, licence and cost

Free to import. Licence not stated on the listing. Running costs are n8n hosting, OpenAI usage, PDFShift and GoHighLevel subscriptions (prices not checked).

## Fit for a grooming business

Low as shipped. It is an agency tool: a roster of clients, white-label PDFs, delivery through an agency CRM. A single salon has one "client" and would be maintaining seven credentials, including a Google Ads developer token that requires an application to Google, to receive a page it could get by pasting two exports into a chat. Its metric set is ad and web metrics only; it has no path to appointment data, so the report omits rebook rate, no-shows and ticket, the numbers that matter most.

Why record it then:

1. **It is what a groomer's marketing agency may already be running.** If the monthly PDF you receive looks machine-written and covers only clicks, sessions and spend, this is the genre. Ask for booked new clients to be added.
2. **It is the pattern for the scheduled half of a growth agent.** A monthly report should arrive without being requested. For a Claude-based setup the equivalent is a scheduled task that runs the skill combination in [comparison.md](comparison.md) on the first of the month.
3. **A multi-location group with an operations person** could adapt it: replace the roster with locations and GoHighLevel with plain email.

For the no-code automation landscape more broadly see the `crm-and-automation/` category.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Do not build it for one salon. The hours are better spent on the conversion and retention fixes a simpler report already points to ([unit economics](../../01-marketing/customer-lifetime-value-unit-economics/_overview.md)).
- Copy the scheduling idea: put a recurring first-Monday task in whatever tool you use, so the report happens every month. A report that exists monthly beats a better report that exists twice a year.
- If an agency sends you a report like this, reply with one request: add new clients booked and cost per booked new client, by channel.

Example prompt (to an agent helping a multi-location operator adapt it):

> I run four grooming locations, each with its own Google Ads account and GA4 property. Review n8n template 20271 and tell me what I would need to change to send myself one monthly PDF with a section per location, delivered by plain email instead of GoHighLevel, and where I could add new-client counts from a Google Sheet. List every credential I would need before I start.
