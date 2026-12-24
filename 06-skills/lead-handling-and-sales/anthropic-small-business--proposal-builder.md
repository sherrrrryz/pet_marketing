---
title: proposal-builder (Anthropic Small Business plugin)
domain: skills
type: lead-handling-and-sales
angle: anthropic-small-business--proposal-builder
skill_name: proposal-builder
publisher: Anthropic (knowledge-work-plugins, `small-business` plugin)
source_url: https://github.com/anthropics/knowledge-work-plugins/tree/main/small-business/skills/proposal-builder
kind: claude-skill
runs_on: [cowork, claude-code, claude-ai]
requires: [none required; optional accounting ledger (QuickBooks, Xero and others), payments (Square, Stripe, PayPal), Drive or M365, DocuSign, Apollo]
licence: Apache-2.0
cost: free (Claude plan; connectors are the user's own)
maintenance: "inside plugin v1.35.4 (2026-12-16); repo last push 2026-12-18 (observed 2026-12-24)"
verification: read-skill-text
jobs: [convert-leads, raise-prices-and-upsell]
grooming_fit: 2
applies_to: [salon, mobile, multi-location]
revenue_lever: pricing
related: [comparison.md, anthropic-small-business--speed-to-lead.md, ../../05-lead-conversion/pet-industry-specifics/grooming-intake-before-quoting/_overview.md, ../../05-lead-conversion/pet-industry-specifics/breed-and-species-specific-leads/_overview.md, ../../05-lead-conversion/_taxonomy.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# proposal-builder (Anthropic Small Business plugin)

## What it is

The quoting skill in Anthropic's `small-business` plugin: it turns discovery material into a priced proposal, estimate or statement of work. Source: [SKILL.md](https://github.com/anthropics/knowledge-work-plugins/blob/main/small-business/skills/proposal-builder/SKILL.md) (about 15k characters) with five reference files, all read in full. `pricing_method.md` is the one that matters most here.

## What it does

Reads a call transcript, voice memo, jobsite photos, RFP or rough notes; prices the job from the owner's own past invoices; builds a branded DOCX / PDF on the owner's template; flags risks to the owner; routes for signature; and on acceptance triggers a deposit invoice.

## Trigger conditions

Whenever a quote, bid, estimate, proposal or SOW is the deliverable, including when the owner just describes a job they looked at.

## Inputs and outputs

Inputs: the discovery material, past invoices or a rate card, a template. Outputs: a costed document with the arithmetic shown, a private risk note, optionally a signature request and a deposit invoice.

## Tools and connectors required

Works from uploads alone. A ledger gives line-level comparables; Square, Stripe and PayPal give totals only, so export your ticket detail. Deposits go out through QuickBooks, Zoho Books, PayPal or Stripe; Square is not listed. DocuSign works only if a matching template is already in your account; otherwise you upload the file yourself.

## Method it encodes

- **Price from history, never from scratch.** Find two or three comparable past jobs (same work type, scale, customer type), then adjust for stated differences and show the sum, so the owner can check it in seconds.
- **Rate-card cross-check:** if the derived price is more than about 15% from the rate card, say which was used and why.
- No industry averages and no invented rates; a price with no basis is left blank for the owner.
- **Every assumption goes in the customer's copy with its cost:** "this price assumes X; if not, add Y." A "not included" list is mandatory.
- Photos can show condition, never size.
- Lost quotes are recorded with the reason, so the next price is sharper.
- Risks go to the owner, not into the customer document.
- Signature and deposit steps each need approval.

## Quality and depth

Deep, but shaped around project work (rooftop HVAC units, RFPs, signatures). Nothing in it understands a price list with modifiers.

## Maintenance, licence and cost

Apache-2.0, Anthropic-maintained, current. Free with a Claude plan.

## Fit for a grooming business

Low as built, but two ideas are worth taking. First, quote from what you actually charged similar dogs. Second, state the assumption and its price: "this assumes the coat is brushed out; if it is matted, add $X." That settles the argument before pickup. A grooming quote is a 20-second range ("standard poodles in that condition run $110–$140, final price at check-in"), not a signed document, so the proposal machinery, e-signature and SOW structure are baggage. Real uses for a groomer are narrow: commercial or recurring accounts (a daycare, a rescue, a breeder, a senior-living community with on-site pet days), mobile fleet contracts, and multi-pet household packages. Its deposit step is an invoice or payment link, not a card-on-file booking deposit.

## How a groomer makes money with this

1. Export 12 months of tickets from the booking software (breed, weight, service, add-ons, price; delete client names, phones and addresses first) and ask for a derived price table by breed group, size band and coat condition, with the comparables shown. That is a quote sheet built from your own history.
2. Compare the derived table with your posted prices; anything more than 15% apart is either under-pricing or an unwritten surcharge to formalize.
3. Use the full proposal flow only for B2B accounts: a written estimate for weekly bath days at a daycare, with a deposit invoice on acceptance.

Example prompt: "Here is my ticket export for the last year. For each breed group and weight band, show what I actually charged for a full groom, the range, and how much matting or dematting added. Flag any group where my posted starting price is more than 15% below what I really charge, and write one line per group saying what the price assumes and what matting adds."
