---
title: Typeform MCP server (Typeform)
domain: skills
type: research-and-competitive-intelligence
angle: typeform--mcp
skill_name: Typeform MCP
publisher: Typeform
source_url: https://www.typeform.com/developers/mcp/
kind: mcp-server
runs_on: [claude-ai, chatgpt, any-mcp-client]
requires: [Typeform account (OAuth 2.0)]
licence: proprietary
cost: "Free plan allows 10 responses a month across all forms; Basic $39/month (100 responses), Plus $79 (1,000), Business $129 (10,000); cheaper billed annually (2026-12-24)"
maintenance: "vendor-hosted at https://api.typeform.com/mcp; release status not stated (observed 2026-12-24)"
verification: read-readme
jobs: [rebook-and-retain, reviews-and-referrals, raise-prices-and-upsell]
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [coreyhaines31--customer-research.md, cluster--anthropic-design-user-research-and-research-synthesis.md, anthropic-product-management--synthesize-research.md, alirezarezvani--market-research.md, comparison.md, ../../03-pet-marketing/_taxonomy.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Typeform MCP server

## What it is

Typeform's official hosted MCP server, documented on its developer site ([page](https://www.typeform.com/developers/mcp/)). It is the one survey connector I could verify from a vendor's own documentation. The page says native connectors exist in Claude and ChatGPT and that any client supporting Streamable HTTP can connect. I read the developer pages, including the full tool list and the plans page; I did not connect.

## What it does

Lets an agent build and manage surveys and read the results. Tool groups listed on the page:

- `forms-*` — create and edit fields, logic, publishing, preview
- `responses-*` — read, filter, paginate
- `insights-*` — aggregates, rankings, time series
- `automations-*` — email, webhook, delay, integration and AI steps
- `contacts-*` — lists, bulk upsert, field mapping
- `studies-*` — research studies and transcripts
- also pages, custom domains, themes and brand kits, plans and subscriptions

## Trigger conditions

No skill text. Tools are available after the user authorizes the connector.

## Inputs and outputs

A description of the survey wanted, or a form ID. Outputs are a published form link, response records and aggregate insights.

## Tools and connectors required

OAuth sign-in on first connect. The page notes the transport is Streamable HTTP only (clients configured for the older event-stream transport fail), that most tools need an account ID obtained from an accounts-list call first, and that EU accounts use different endpoints.

## Method it encodes

None. It will build whatever survey the agent designs, good or bad. Question wording, length, sample size and bias control must come from a method skill: the survey section of [coreyhaines31--customer-research.md](coreyhaines31--customer-research.md), the method table in [the Anthropic design skills](cluster--anthropic-design-user-research-and-research-synthesis.md), or the sample-size planner in [alirezarezvani--market-research.md](alirezarezvani--market-research.md).

## Quality and depth

A broad tool surface for a form product: creation, logic, response reading and aggregates in one connection, which closes the loop from "write the survey" to "synthesize the answers" without export files. Editing a form follows a safe order: validate, save to draft, then publish as a separate step. Deleting a form cannot be undone. Not available through MCP: deleting or bulk-exporting responses, embed codes, creating studies, editing brand kits, and changing the plan. A published automation can send email. No text-message tool was seen. Feature availability depends on the account's plan, checked when a tool is called.

## Maintenance, licence and cost

Vendor-hosted and proprietary. The free plan's 10 responses a month ([pricing](https://www.typeform.com/pricing)) is too few for a client survey. Basic at $39 allows 100, enough for a lapsed-client survey, and can be cancelled afterwards.

## Fit for a grooming business

Good, with one practical caveat. Surveying your own clients is the highest-value research a groomer can run and no other connector in this folder does it. Useful surveys:

- a two-question post-visit check;
- a one-question "how would you feel if you could no longer book with us" pulse to find your strongest advocates;
- a price-sensitivity or membership-interest survey before a change;
- a "why did you stop coming" form for lapsed clients.

The caveat: the form builder is not the distribution channel. Responses come from sending the link by text or email through the booking system, and from a QR code at the counter, so the connector does not by itself solve reach. Grooming software with built-in post-visit surveys may make a separate form tool unnecessary; check what yours offers first.

Google Forms would be the free alternative. I did not verify a dedicated Google Forms connector; the installed built-in Google Workspace skill covers Drive, Docs, Sheets and Slides per its description, and Anthropic's connector help page does not mention Forms.

## How a groomer makes money with this

Start with read-only access where it is offered, and keep approval on for every change, send or post.

- Send any survey only to clients with a recorded written opt-in to texts or marketing email, with an opt-out line. Leave out anyone who opted out, has an open complaint or whose pet has died.
- Before a price increase, survey active clients on what they value most; lead the announcement with those items.
- Send a three-question lapsed-client survey with a rebooking link at the end; the answers fix the cause and the link recovers some clients directly.
- Ask "what almost stopped you from booking?" of new clients and remove that obstacle from the booking page.
- Use the pulse answers to learn what to improve, not to choose who gets a review request. Ask every client for a review in the same neutral words; asking only happy ones is review gating.

Example prompt: *"Using Typeform: create a 4-question mobile-friendly survey for clients who haven't booked in 90+ days — main reason (multiple choice with 'other'), what would bring them back, rating of their last visit, optional comment — ending on my booking URL. Save it as a draft and show me before publishing; set up no automations or emails. Two weeks after I send it, read the responses and summarize reasons with counts."*
