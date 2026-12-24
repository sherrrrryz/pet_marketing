---
title: canva-create-flyer (Canva)
domain: skills
type: design-and-brand
angle: canva--create-flyer
skill_name: canva-create-flyer
publisher: Canva
source_url: https://github.com/canva-sdks/canva-skills/blob/main/plugins/canva/skills/canva-create-flyer/SKILL.md
kind: claude-skill
runs_on: [claude-code, claude-ai, cowork, codex, cursor, antigravity]
requires: [Canva MCP connector]
licence: Apache-2.0
cost: free skill; needs a Canva account
maintenance: "skill v1.0, last-verified 2026-11-25 in its metadata; repo last push 2026-12-21"
verification: read-skill-text
jobs: [fill-the-book, get-found, raise-prices-and-upsell]
grooming_fit: 5
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [canva--canva-plugin-and-mcp.md, cluster--canva-autofill-and-bulk-create.md, vistaprint--ai-connector.md, optimize-overseas--lob-mcp.md, comparison.md, ../../03-pet-marketing/_taxonomy.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# canva-create-flyer (Canva)

## What it is

One skill inside Canva's official plugin ([source](https://github.com/canva-sdks/canva-skills/blob/main/plugins/canva/skills/canva-create-flyer/SKILL.md)). It makes a single-page flyer in the user's Canva account from a written brief.

## What it does

Collects the facts the flyer must carry, settles paper size and brand starting point, generates an editable design, checks every date, price and contact detail against what the user supplied, repairs layout defects, and returns the edit link plus a print-ready file when asked.

## Trigger conditions

Requests for a flyer, flier, leaflet or handout for an event, offer or announcement. It declines and hands off when the request is really a batch (one flyer per store), an edit to an existing flyer, a social resize, an Instagram post, or a plain image.

## Inputs and outputs

Input: what, when, where, who, price or offer, the single response action with its phone, URL or handle, and any must-include legal text. Output: one new Canva design (edit link) and, on request, an exported print PDF. It reports assumptions, anything unverified and manual steps left.

## Tools and connectors required

Requires the Canva MCP `create-design` tool. Uses brand kits, brand templates, upload, read, export and resize tools when they are exposed. With no Canva connector it tells the user and stops.

## Method it encodes

The premise: a flyer is judged in about three seconds, on paper, and cannot be clicked. So a wrong date or phone number is the worst defect, and contact details must be printed in full.

So the agent builds a fact sheet before any tool call and verifies the finished design against it. It asks one grouped question for missing facts and is forbidden from filling a gap with a plausible value. If a weekday and a date disagree, it asks which is right. It assumes print unless told otherwise, portrait orientation, and picks US Letter for US and Canadian users based on address, currency or spelling. It aims for a headline of about seven words, one call to action and 60 to 80 words in total. It only edits the design it created, and asks once before saving repairs.

The formats reference covers A4, A5, A6, DL, US Letter and Half Letter. In the publisher's own test, a half-letter request came back as A4, and resizing it left the call-to-action banner over the address. So the skill rechecks size and every fact after a resize. Bleed and crop marks are left to you in Canva's download options. It will not call a QR code working unless you supplied the image.

## Quality and depth

I read the skill and its one reference in full. Deep for a single-artifact skill: ten steps, a hand-off table, a formats table with observed failures, and a verification pass that most design skills lack. Its strength is fact discipline, not aesthetics; visual quality depends on Canva's generator and the brand kit.

## Maintenance, licence and cost

Apache-2.0, versioned 1.0 with a verification date of 2026-11-25. Free; a Canva account is required. Print-quality export options depend on the Canva plan (not verified here).

## Fit for a grooming business

Usable as-is for US Letter flyers, vet-office handouts and new-neighbor offers: single page, few facts, one action. The fact check matters because a mistyped phone number on 1,000 pieces is a real loss.

Door hangers and postcards are not in its size table. Give the printer's exact dimensions, expect a resize, and set bleed yourself. Upload your own dog photos: the skill says generated images should not stand in for real subjects without telling you. Print one proof before a full run, as its reference advises. The score stays at 5 because the standard flyer job needs no adaptation.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- New-client offer flyer for apartment lobbies, vet offices and pet stores. If 500 flyers bring 5 new clients at a $75 groom and half rebook every six weeks, first-year sales are roughly $1,800 (unsourced estimate), before groomer pay, printing and the discount.
- Slow-day filler: a "Tuesday and Wednesday bath special" handout for the counter.
- Price-increase notice as a clean one-pager instead of a taped-up note.

Example prompt: "Make a US Letter flyer for Wag and Wash Grooming: $15 off a first full groom for new clients, valid until February 28, book at 555-0134 or wagandwash.example. Use my brand kit and the photo I uploaded, which the owner gave written permission to use. Check the page size and every fact, then export a print PDF and tell me what I still need to set for bleed."
