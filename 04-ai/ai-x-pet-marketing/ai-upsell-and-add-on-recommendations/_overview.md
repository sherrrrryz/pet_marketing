---
title: AI upsell and add-on recommendations — overview
domain: ai
type: ai-upsell-and-add-on-recommendations
angle: overview
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: upsell
related: [recommendation-rules-by-breed-and-coat.md, checkout-and-booking-upsells.md, membership-and-package-design.md, retail-recommendations.md, scripts.md, playbook.md, tools-and-vendors.md, by-business-type.md, mistakes-and-failure-modes.md, metrics-and-revenue-impact.md, ../personalized-pet-owner-messaging/_overview.md, ../ai-rebooking-and-winback/_overview.md, ../../ai-x-pet-grooming/grooming-software-ai-features/_overview.md, ../../../02-pet-grooming/add-ons-upsells/_overview.md, ../../../03-pet-marketing/add-ons-and-upsells/_overview.md, ../../../01-marketing/upsell-cross-sell-average-ticket/_overview.md, ../../../02-pet-grooming/recurring-revenue-programs/membership-models.md, ../../../02-pet-grooming/retail-and-product-sales/_overview.md]
sourcing: mixed
last_updated: 2026-12-24
---

# AI upsell and add-on recommendations

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## What this type is

Using AI to decide which single add-on, package, plan or product to offer each pet at each visit, based on coat, season, visit history and groomer notes, and to put that offer in front of the owner or the groomer at the right moment in the right words.

For a grooming business this is not a learned recommendation engine. It is a short rule table that carries the groomer's judgment, a language model that applies the rules to messy records and writes the message, and the booking page, text tool and front desk that deliver it. As of Dec 2026 I found no grooming software that documents per-pet AI add-on suggestions; the build described here uses the software you have plus a roughly $20-a-month AI assistant.

## Why it matters for grooming revenue

- Most add-ons go unsold because nobody asked, or the wrong one was offered. A relevant, priced, one-reply offer to every eligible pet fixes both without depending on a confident salesperson.
- The largest upsell is frequency. Moving a curly-coated dog from an eight-week to a four-week alternating cycle is worth about $340 a year per dog in sales in the worked example (about $139 kept in a commission salon); AI finds those dogs in your history.
- Worked base case for a 3-groomer salon at about $35,000 a month: sales of roughly $11,000 a year from add-on attach, $6,800 from a maintenance plan and $9,500 in retail, about 6% of revenue. About $12,700 of that is kept after groomer pay, product and card fees. A sober first-year plan is half of that. A solo groomer's base case is $6,200 to $8,500 in sales, about $4,600 to $6,300 kept.
- The only published acceptance figure for AI-suggested add-ons is a vendor claim from the beauty-salon market (about 25%, [Zenoti](https://www.zenoti.com/blog/the-add-on-your-guest-would-have-said-yes-to)). There is no grooming benchmark; measure your own.
- It is a third or fourth project. If your book is full, a price increase earns more for less work; if you miss calls or lose clients between visits, fix those first.

## Files in this folder

| File | What it contains |
|---|---|
| [recommendation-rules-by-breed-and-coat.md](recommendation-rules-by-breed-and-coat.md) | The rule table: seven coat groups to first / second / never offers, season windows, history rules, blocks, priority order, the prompt that applies the rules to an export, a worked April example |
| [checkout-and-booking-upsells.md](checkout-and-booking-upsells.md) | The six touchpoints (online booking, phone / chat, pre-visit text, check-in card, mid-groom text, checkout), what each platform's booking add-ons do, what to automate, touchpoint-by-touchpoint dollar math |
| [membership-and-package-design.md](membership-and-package-design.md) | Using AI to find plan candidates in visit history, choose a structure, model the price and the cannibalization leak, write tiers; software support and auto-renewal law in brief |
| [retail-recommendations.md](retail-recommendations.md) | The closed SKU list, the per-pet home-care card and its prompt, replenishment rules, honest retail math, guardrails against health claims and invented products |
| [scripts.md](scripts.md) | Copy-paste pre-visit texts by coat, mid-groom approval texts, check-in lines, plan and membership pitches, retail lines, AI receptionist lines, and six prompts (voice setup, batch offers, offer card, note-to-text, objections, tone check) |
| [playbook.md](playbook.md) | Fundamentals in one page, then the 14-day setup, the weekly 30-minute loop, the go / no-go table and a solo-groomer worked example |
| [tools-and-vendors.md](tools-and-vendors.md) | What MoeGo, Gingr, Square and others document for add-ons and memberships, demo questions, AI assistant and automation prices as of Dec 2026, monthly cost by setup, what not to buy |
| [by-business-type.md](by-business-type.md) | Home-based, mobile, salon and multi-location: constraint, best touchpoint, offer mix, tooling, setup time and worked math for each |
| [mistakes-and-failure-modes.md](mistakes-and-failure-modes.md) | Twelve AI-specific failures ranked by damage, the quieter failures, where AI is not worth it, pre-send and monthly checklists, a recovery message |
| [metrics-and-revenue-impact.md](metrics-and-revenue-impact.md) | Published numbers and their quality, the eight metrics and two guard metrics, a tally sheet, a holdout test for small shops, the three-lever revenue model, 90-day targets |

## The 3 highest-payoff actions

1. **Write the coat-to-offer rule table and start the 48-hour pre-visit text.** One pet, one true reason, one offer, one price, reply Y. Send only to clients with marketing-text consent and no opt-out, 10am-7pm Monday to Saturday, no legal holidays, with your business name and a STOP line. This is the largest and fastest gain: about $500 a month in sales for the example salon from this touchpoint alone, roughly half of it kept. Start with [recommendation-rules-by-breed-and-coat.md](recommendation-rules-by-breed-and-coat.md) and [scripts.md](scripts.md).
2. **Use your visit history to find the curly and drop-coated dogs on long intervals and offer them a pre-booked maintenance cycle.** Discount of 5% at most if you pay commission, none for dogs already on schedule, no auto-billing. About $340 a year per dog in sales, about $139 kept. See [membership-and-package-design.md](membership-and-package-design.md).
3. **Print a daily offer card for staff and report attach rate by groomer.** It removes forgetting and narrows the gap between your best and worst seller without any automation. See [checkout-and-booking-upsells.md](checkout-and-booking-upsells.md) and [metrics-and-revenue-impact.md](metrics-and-revenue-impact.md).

Before any of these: record a baseline (attach rate and add-on dollars per appointment) and turn on the two rules that protect trust, "declined twice, stop asking" and "no offer is a valid answer".

## Limits to state plainly

- The groomer's eyes on the day beat any record. Staff can veto every suggestion.
- No health claims, no selling on health findings; those go to the owner as an observation and a vet referral.
- Under about 100 active clients, or with a two-item menu, skip the system.
- Offer texts are marketing messages: consent and opt-out rules apply ([tcpa-and-ai-calls-texts.md](../../risks-and-compliance/tcpa-and-ai-calls-texts.md)). Auto-billed memberships fall under ROSCA and state auto-renewal laws ([compliance-checklist.md](../../risks-and-compliance/compliance-checklist.md)).

## Neighbouring types

Within `04-ai/`:

- [personalized-pet-owner-messaging](../personalized-pet-owner-messaging/_overview.md): the pet-profile data model and tone that these offers draw on
- [ai-rebooking-and-winback](../ai-rebooking-and-winback/_overview.md): rebooking is worth more than any add-on; lapsed clients go there, not into plan offers
- [ai-loyalty-referral-and-community](../ai-loyalty-referral-and-community/_overview.md): loyalty mechanics that sit next to memberships
- [ai-pet-lifecycle-marketing](../ai-pet-lifecycle-marketing/_overview.md): puppy and senior offers by life stage
- [pet-owner-trust-and-ai-acceptance](../pet-owner-trust-and-ai-acceptance/_overview.md): how owners react to automated offers; complaint recovery
- [grooming-software-ai-features](../../ai-x-pet-grooming/grooming-software-ai-features/_overview.md): feature and price truth for grooming platforms
- [ai-dynamic-pricing-and-quoting](../../ai-x-pet-grooming/ai-dynamic-pricing-and-quoting/_overview.md): pricing the base service and surcharges
- [computer-vision-coat-breed-style](../../ai-x-pet-grooming/computer-vision-coat-breed-style/_overview.md) and [pet-health-and-skin-detection](../../ai-x-pet-grooming/pet-health-and-skin-detection/_overview.md): image-based inputs, and why they should not drive offers unattended
- [ai-receptionist-and-phone](../../ai-x-pet-grooming/ai-receptionist-and-phone/_overview.md) and [ai-lead-capture-chat-and-dm](../../ai-x-marketing/ai-lead-capture-chat-and-dm/_overview.md): agents that can make the offer at booking
- [ai-personalization-and-segmentation](../../ai-x-marketing/ai-personalization-and-segmentation/_overview.md): segmenting a client list from a CSV
- [no-code-workflows](../../no-code-workflows/_overview.md), [prompt-library](../../prompt-library/_overview.md), [tools-landscape](../../tools-landscape/_overview.md), [cost-and-roi](../../cost-and-roi/_overview.md), [risks-and-compliance](../../risks-and-compliance/compliance-checklist.md)

Other domains:

- [02-pet-grooming/add-ons-upsells](../../../02-pet-grooming/add-ons-upsells/_overview.md): the add-on catalog, margins, time math, staff incentives
- [02-pet-grooming/recurring-revenue-programs](../../../02-pet-grooming/recurring-revenue-programs/membership-models.md): membership and package mechanics, billing, breakage
- [02-pet-grooming/retail-and-product-sales](../../../02-pet-grooming/retail-and-product-sales/_overview.md): what to stock, suppliers, margins, sales tax
- [03-pet-marketing/add-ons-and-upsells](../../../03-pet-marketing/add-ons-and-upsells/_overview.md): menu design and human scripts for pet owners
- [01-marketing/upsell-cross-sell-average-ticket](../../../01-marketing/upsell-cross-sell-average-ticket/_overview.md): general upsell frameworks and benchmarks
- [05-lead-conversion/pet-industry-specifics/grooming-scripts-and-templates](../../../05-lead-conversion/pet-industry-specifics/grooming-scripts-and-templates/): first-contact scripts

## How a groomer makes money with this

- This week: write the seven-row rule table, tag your pets by coat group, record your baseline, and load the pre-visit text templates.
- Next week: pilot the pre-visit offer on half the book, opted-in clients only, and print the daily offer card.
- This month: run the candidate prompt on your visit history and offer the maintenance cycle to the dogs on long intervals.
- After that: add home-care cards with one product line, and review the eight metrics monthly.
- Throughout: one offer per visit, no health claims, no discounts on add-ons, a person reads every new template, and the schedule is protected before the ticket is.
