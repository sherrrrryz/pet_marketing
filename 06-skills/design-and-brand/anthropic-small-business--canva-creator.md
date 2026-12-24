---
title: canva-creator (Anthropic Small Business plugin)
domain: skills
type: design-and-brand
angle: anthropic-small-business--canva-creator
skill_name: canva-creator
publisher: Anthropic (knowledge-work-plugins, `small-business` plugin)
source_url: https://github.com/anthropics/knowledge-work-plugins/tree/main/small-business/skills/canva-creator
kind: claude-skill
runs_on: [cowork, claude-code, claude-ai]
requires: [Canva connector, an approved content brief; optional HubSpot Marketing Hub Professional (staging), Shopify or Square (product photos and prices)]
licence: Apache-2.0
cost: free (Claude plan; Canva and HubSpot plans are the user's own)
maintenance: "inside plugin v1.35.4 (2026-12-16); skill folder last commit 2026-12-17; repo 38.6k stars (observed 2026-12-24)"
verification: read-skill-text
jobs: [fill-the-book]
grooming_fit: 3
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [comparison.md, canva--canva-plugin-and-mcp.md, canva--create-flyer.md, cluster--canva-autofill-and-bulk-create.md, anthropic-small-business--brand-style.md, ../social-and-video/anthropic-small-business--social-content-engine.md, ../content-and-copy/anthropic-small-business--content-strategy.md, ../skill-ecosystems-and-collections/anthropic--small-business-plugin.md, ../../03-pet-marketing/seasonal-and-holiday-campaigns/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# canva-creator (Anthropic Small Business plugin)

## What it is

A one-shot campaign executor in Anthropic's `small-business` plugin: an approved content brief goes in, and a dated calendar, Canva social graphics, captions, email copy and a staged post queue come out. Source: [canva-creator/SKILL.md](https://github.com/anthropics/knowledge-work-plugins/blob/main/small-business/skills/canva-creator/SKILL.md) (about 19.8k characters; four reference files including a worked boutique campaign, all read in full). Day-to-day posting without a brief belongs to its sibling [social-content-engine](../social-and-video/anthropic-small-business--social-content-engine.md).

## What it does

Five gated stages: posting calendar, asset inventory, Canva design generation, copy drafting, staging in HubSpot. Canva is used for social posts only (Instagram, Facebook, X, LinkedIn). Email rows are written as plain text and handed to the owner to send from their own tool.

## Trigger conditions

The owner points at a finished brief and asks to run it. Without one, the skill sends the owner to `content-strategy` to make it.

## Inputs and outputs

Inputs: the brief (themes, channels, cadence, hard dates), product photos or a Canva brand kit, optionally a store catalog. Outputs: a calendar capped at 30 days, up to three design candidates per post exported as PNG files, captions, plain-text emails, a scheduled HubSpot queue or a CSV, and an HTML campaign page.

## Tools and connectors required

Canva is required for the design stage. The skill distinguishes account tiers: it says only Canva Enterprise can autofill brand templates, while on Pro and Teams the owner picks a template and adds the photos and text in Canva by hand, as the worked example shows. Its table says free accounts cannot upload photos through the connection. HubSpot social staging needs Marketing Hub Professional; below that the skill exports a CSV. Store connectors supply image links and prices read-only.

## Method it encodes

- **Pre-flight before work:** brief, Canva tier, HubSpot tier, where photos live, and a generation budget the owner approves.
- **Inventory image slots one by one.** A template with five slots and one photo produces four stock landscapes, so generation is blocked until the owner says how to fill them.
- **Look at every export.** A job reported as successful is not accepted until the image has been checked for placeholders, default text or the wrong product.
- **Stage, never publish on the spot.** Posts staged in HubSpot still go out at their set time unless the owner cancels them.
- **Prices come from the store or the brief,** never from memory.

## Quality and depth

Deep and unusually candid about where the Canva and HubSpot integrations break. It is a procedure for operating two tools reliably, not a design skill. Two things in the worked example should not be copied: stories are labeled 16:9 when the correct size is tall, 1080 by 1920; and one caption presents a customer quote as real although the brief shown contains none.

## Maintenance, licence and cost

Apache-2.0, Anthropic-maintained, plugin version 1.35.4 dated 2026-12-16. Free; the tier limits above decide how automatic it is. Tier claims are the skill's own statements and were not checked against Canva's or HubSpot's current plans.

## Fit for a grooming business

Fit 3. The discipline transfers (approve the calendar before generating, check every image, never invent a price), and a salon running a real seasonal push will get a consistent month of graphics. The baggage is the plumbing: full automation assumes Canva Enterprise and HubSpot Professional, neither typical for a groomer, so most owners will get design copies to finish in Canva and a CSV to schedule. It does not make flyers, price menus, report cards or signage; other files in this folder do.

## How a groomer makes money with this

1. Write a one-page brief for one push with a deadline: holiday bookings, a de-shedding special for spring, back-to-school slots.
2. Supply five or more real photos, each with the pet owner's written permission, so no slot is left to a placeholder.
3. Approve the calendar, pick one design per post, approve captions, then schedule from the CSV or queue.
4. Put the booking link and the last booking date in every offer row, and use only client quotes you can point to and have permission to use. Send the email only to clients who agreed to marketing email, with an unsubscribe link and your postal address.

Example prompt: "Run this holiday-booking brief: three weeks, Instagram and Facebook twice a week, one email. Use my brand kit and these six photos. Stories are 1080 by 1920. Do not write any client quotes. Show me the calendar first and do not schedule anything until I say so."
