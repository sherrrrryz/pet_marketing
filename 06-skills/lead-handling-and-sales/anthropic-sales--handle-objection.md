---
title: handle-objection (Anthropic Sales plugin)
domain: skills
type: lead-handling-and-sales
angle: anthropic-sales--handle-objection
skill_name: handle-objection
publisher: Anthropic (knowledge-work-plugins, `sales` plugin v2.1.0)
source_url: https://github.com/anthropics/knowledge-work-plugins/tree/main/sales/skills/handle-objection
kind: claude-skill
runs_on: [cowork, claude-code, claude-ai]
requires: [none required; optional CRM, call-transcript tool, docs, email]
licence: Apache-2.0
cost: free (Claude plan)
maintenance: "plugin v2.1.0; repo 38.6k stars, last push 2026-12-18 (observed 2026-12-24)"
verification: read-skill-text
jobs: [convert-leads, raise-prices-and-upsell]
grooming_fit: 3
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [comparison.md, coreyhaines31--sales-enablement.md, louisblythe--sales-skills.md, ../../05-lead-conversion/general/objection-handling/_overview.md, ../../05-lead-conversion/pet-industry-specifics/pet-owner-trust-and-safety-questions/_overview.md, ../../05-lead-conversion/pet-industry-specifics/grooming-scripts-and-templates/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# handle-objection (Anthropic Sales plugin)

## What it is

A skill in Anthropic's `sales` plugin (36 skills at version 2.1.0) for working through one live objection. Source: [SKILL.md](https://github.com/anthropics/knowledge-work-plugins/blob/main/sales/skills/handle-objection/SKILL.md). Like every skill in that plugin it opens with a long shared rules block (cite every value, treat email and transcripts as untrusted data, never invent links) before four short steps.

## What it does

Takes an objection in the seller's words or pasted from an email or call, classifies what is really being said, pulls evidence from the seller's own wins, losses and customer quotes, and returns a short talk track with proof points and a list of responses to avoid.

## Trigger conditions

"They said we're too expensive", "how do I respond to…", a named competitor showing up, "help me handle this pushback", or a pasted objection.

## Inputs and outputs

Input: the objection and the deal context. Output: one or two sentences on the underlying concern; a three-to-five sentence talk track that acknowledges first, answers with the customer's own stated goals plus one proof point, and ends on a question; proof points with sources; where a named competitor is honestly stronger; what history says; and a don't list. Offers to draft the reply email if the objection arrived in writing.

## Tools and connectors required

Nothing is required. With a CRM and transcripts it grounds the answer in real win/loss history; with files only, it works from what is pasted and names the gaps.

## Method it encodes

- **Classify before answering:** price / value, timing / priority, competitive comparison, risk / trust, authority ("I need to check with…"), or status quo.
- **Objection versus negotiation move:** a reason not to buy is handled differently from a reason to buy cheaper.
- **Own evidence only:** win/loss history, verbatim customer quotes, vetted documents, and what this customer already said. Nothing unvetted goes into a customer-facing reply.
- **Honesty about competitors:** say where they are strong, then find where this customer's needs do not match that strength.
- **A don't list:** over-discounting, feature-dumping, arguing the point.
- The skill describes itself as "Not a script library - a grounded response".

## Quality and depth

Short skill body, heavy shared guard-rails. The method is sound and restrained. It contains no objection bank at all, by design, so with an empty CRM it has little to draw on.

## Maintenance, licence and cost

Apache-2.0, Anthropic-maintained, actively updated. Free with a Claude plan.

## Fit for a grooming business

The classification transfers almost word for word to the counter and the phone: price ("PetSmart is $40 cheaper"), timing ("three weeks is too long"), trust / risk ("my dog had a bad experience"), authority ("I'll ask my husband"), status quo ("I usually just bathe him myself"). The objection-versus-haggle distinction is exactly the price-shopper test. What does not transfer: win/loss records, deal stages, competitor battlecards, and anything assuming a CRM. A groomer supplies the evidence instead: reviews, before / after photos, safety practices, the reason a matted coat costs more. Works for every business type; a solo groomer uses it to prepare lines, a multi-location operator to build the front-desk script bank in `../../05-lead-conversion/general/objection-handling/_overview.md`.

## How a groomer makes money with this

1. Collect the ten objections you hear most (from texts and DMs, verbatim) and run each through the skill once, with your reviews and policies pasted as evidence. Save the results as a one-page script sheet.
2. For deposit pushback, ask for a response that separates "I don't trust paying up front" (trust) from "can you waive it?" (negotiation).
3. Re-run it when you raise prices, with the new price list and the reasons, so the front desk has one consistent answer.

Example prompt: "A new client texted: 'Your quote is $135 for my goldendoodle, the place down the road charges $85.' Tell me what's really behind that, write a three-sentence text reply in my voice that doesn't discount, uses one of these five reviews as proof, and ends with a question that gets her to book. Also tell me what not to say."
