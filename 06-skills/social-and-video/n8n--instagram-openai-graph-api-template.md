---
title: Create and publish Instagram posts with OpenAI and Facebook Graph API (n8n template 22955)
domain: skills
type: social-and-video
angle: n8n--instagram-openai-graph-api-template
skill_name: Create and publish Instagram posts with OpenAI and Facebook Graph API
publisher: Paolo Ronco (n8n community template)
source_url: https://n8n.io/workflows/22955-create-and-publish-instagram-posts-with-openai-and-facebook-graph-api/
kind: agent-template
runs_on: [n8n]
requires: [n8n with Data Tables, OpenAI API key, Creatomate API key, SMTP account, Meta OAuth app, Instagram professional account, public HTTPS address for n8n]
licence: not stated
cost: free template; OpenAI and Creatomate usage is paid
maintenance: "n8n template page read 2026-12-24; listed as updated about a month earlier"
verification: listing-only
jobs: [fill-the-book]
grooming_fit: 2
applies_to: [salon, multi-location]
revenue_lever: acquisition
related: [comparison.md, cluster--instagram-graph-api-mcp.md, buffer--buffer-mcp.md, ../../04-ai/no-code-workflows/setup-and-tools.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# n8n template: Instagram posts with OpenAI and the Graph API

## What it is

A community workflow template on n8n.io, the non-Claude equivalent chosen for this category: instead of a skill that an assistant follows in conversation, it is a fixed automation of 84 nodes that runs on a trigger. Only the template's listing page was read; the workflow file itself was not opened or imported. It represents a family of n8n social templates seen in search results (others route through third-party posting services or use a Google Sheet as the calendar) that were not individually opened.

## What it does

Despite the title, the listing describes video output: it reads selected facts from a public web page, has OpenAI write the social copy, has a second OpenAI pass review it for factual consistency and grammar, renders a four-scene video or a four-part video carousel in Creatomate, emails a human an expiring approval link for the exact package, and after approval publishes to Instagram through Meta's Graph API. It keeps a job journal in n8n Data Tables and records the resulting media identifiers and links.

## Trigger conditions

A manual trigger or an optional daily schedule. It skips source-page revisions it has already processed.

## Inputs and outputs

Input: a public web page the user is authorised to process, with CSS selectors for the title and fact blocks, plus editorial settings and current model prices. Output: a rendered video or carousel with caption, published to Instagram or held in preview mode, and journal rows for recovery.

## Tools and connectors required

All of: n8n with Data Tables, OpenAI credentials, a Creatomate key for rendering, SMTP for the approval email, a publicly reachable HTTPS address for the approval link, a Meta developer app with publishing permission and an Instagram professional account. Missing any one stops the flow.

## Method it encodes

- Deterministic pipeline with gates: reserve a job, check request limits and a local budget reservation, generate, independently review with at most one correction, render, assemble, approve, publish, reconcile.
- Human approval is mandatory and bound to the exact package; the link expires.
- A preview mode records approval without publishing, for testing.
- Idempotence by source revision, so the same content is not posted twice.
- The listing warns that the local budget reservation is not a billing cap, that render links are temporary, and that the workflow and schedule start inactive.

## Quality and depth

For a free template the engineering is careful: a second-model review, an approval step, a journal and a dry-run mode. It is also heavy: five external services and a self-hosted or cloud n8n instance. The content source is a web page of facts, which is the wrong input for a groomer.

## Maintenance, licence and cost

Free to import. Running cost is OpenAI tokens plus Creatomate renders plus n8n hosting; no figures are quoted because none were read. A single community author maintains it. Licence terms for the template were not stated on the page read.

## Fit for a grooming business

Low as shipped, useful as a pattern. A salon's content starts from phone photos of today's dogs, not from facts on a web page, so the first third of the workflow would have to be replaced with a photo intake step such as a shared album or a form. A technically inclined multi-location operator could do that and keep the valuable back half: AI caption, second-pass check, email approval, publish, log. For a single salon, a chat assistant with [buffer--buffer-mcp.md](buffer--buffer-mcp.md) reaches the same result with one service instead of five. The comparison is instructive for anyone designing a groomer agent: skills are flexible but depend on the model following instructions; a workflow template is rigid but its approval gate cannot be skipped. See [../../04-ai/no-code-workflows/setup-and-tools.md](../../04-ai/no-code-workflows/setup-and-tools.md).

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

1. Single salon: do not adopt; use a scheduler connector.
2. Chain with an automation person: replace the web-page source with a form where each groomer uploads before and after photos, pet name and a consent tick-box.
3. Keep the approval email going to the location manager; nothing posts without a click.
4. Log every published post with the groomer's name to see whose work draws the most bookings.
5. Run in preview mode for two weeks before turning publishing on.

Example brief for whoever sets it up: "Import template 22955 in preview mode. Replace the web-page reader with a form trigger that accepts two photos, pet name, breed, groomer name and a required owner-consent checkbox. Keep the OpenAI caption and review steps, the email approval to the manager and the journal. Publish only after approval."
