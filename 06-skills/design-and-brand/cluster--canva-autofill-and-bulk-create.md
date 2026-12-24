---
title: canva-autofill, canva-bulk-create and canva-template-autofill-setup (Canva)
domain: skills
type: design-and-brand
angle: cluster--canva-autofill-and-bulk-create
skill_name: canva-autofill, canva-bulk-create, canva-template-autofill-setup
publisher: Canva
source_url: https://github.com/canva-sdks/canva-skills/tree/main/plugins/canva/skills
kind: claude-skill
runs_on: [claude-code, claude-ai, cowork, codex, cursor, antigravity]
requires: [Canva MCP connector, paid Canva plan, a brand template with data fields]
licence: Apache-2.0
cost: needs paid Canva subscription
maintenance: "repo last push 2026-12-21"
verification: read-skill-text
jobs: [rebook-and-retain, reviews-and-referrals, raise-prices-and-upsell, fill-the-book]
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [canva--canva-plugin-and-mcp.md, canva--create-flyer.md, cluster--anthropic-document-skills-pdf-docx-pptx.md, comparison.md, ../../03-pet-marketing/_taxonomy.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Canva autofill and bulk-create skills (Canva)

## What it is

Three related skills in Canva's official plugin ([folder](https://github.com/canva-sdks/canva-skills/tree/main/plugins/canva/skills)). `canva-autofill` fills one brand template with data; `canva-bulk-create` produces one design per row of a table; `canva-template-autofill-setup` prepares a template so the other two can use it. I read the first two in full and saw the third only in the manifest and README.

## What it does

Merges text, images and chart data into named fields that already exist in a Canva brand template. Layout, fonts, colors and logo placement stay as designed; only the tagged fields change.

## Trigger conditions

"Fill our template with this", "bulk create designs from this CSV", "one design per row", "a design for each product". The flyer skill routes batch requests here.

## Inputs and outputs

Input: a brand template (ID, link, or a search), plus data as an uploaded file, pasted table, JSON or URL. Output: one editable Canva design per record, each with a title derived from the row.

## Tools and connectors required

Canva MCP tools `search-brand-templates`, `get-brand-template-dataset` (or `get-design-dataset`), `autofill-design`, `upload-asset-from-url`. The skill's compatibility line says autofill is available on paid Canva plans. If the template has no data fields, the skill says so and stops instead of guessing.

## Method it encodes

Autofill follows five moves: find the source, read its schema, map the data, fill, hand off. The skill insists on reading the schema because field names are exact-match and case-sensitive, and most failures come from guessing them. It maps by meaning but writes with the template's own key, respects field types (a URL pasted into an image field fails), and fits copy to the space because autofill will not shrink a font to rescue a long string.

Bulk-create shows the parsed columns, row count and a preview, then presents a field-mapping table and asks for confirmation before creating anything. Images must be uploaded to Canva first to obtain an asset ID. Rows run sequentially to respect rate limits and ease debugging.

## Quality and depth

Medium to deep. Precise about the API's sharp edges, with explicit stop conditions. The weak point is setup: a groomer has to add data fields to a template in Canva once, which is the step most owners will not know how to do.

## Maintenance, licence and cost

Apache-2.0, actively maintained. Requires a paid Canva plan per the skill text; which tier unlocks brand templates could not be confirmed on Canva's own help page (HTTP 403 on 2026-12-24).

## Fit for a grooming business

Strong once templates exist. Grooming has several repeating, personalized print pieces: the pet report card, gift certificates with unique codes, birthday cards, per-location price menus, and "meet your groomer" posts. These are table-shaped jobs. The skills are written with product catalogs in mind, so the groomer re-labels fields as pet name, service, groomer, next-visit date.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Before uploading, delete every column the card does not need: phone, email, address, card details, vet records. Leave out any pet that has died, was hurt or has an open complaint.
- Report cards: export today's appointments from the booking software, autofill a report-card template with pet name, services done, coat notes and a suggested rebook date. A card that names the next date supports pre-booking.
- Gift certificates before the holidays: one row per certificate number and amount.
- Multi-location chains: one price menu template, one row per location.

Example prompt: "Here is today's appointment CSV, cut down to pet name, services, groomer and next visit. Use my 'Report Card' brand template and create one card per dog with pet_name, services, groomer and next_visit. Show me the field mapping first."
