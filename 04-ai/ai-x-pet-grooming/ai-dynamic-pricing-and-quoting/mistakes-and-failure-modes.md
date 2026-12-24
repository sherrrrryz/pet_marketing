---
title: Mistakes and failure modes in AI-assisted pricing and quoting
domain: ai
type: ai-dynamic-pricing-and-quoting
angle: mistakes-and-failure-modes
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: pricing
related: [_overview.md, fundamentals.md, fairness-and-customer-backlash.md, instant-quote-tools.md, price-increase-modeling.md, ../../risks-and-compliance/hallucination-and-brand-risk.md, ../../risks-and-compliance/privacy-and-client-data.md, ../ai-receptionist-and-phone/_overview.md, ../../../03-pet-marketing/price-increases-and-communication/mistakes.md, ../../../01-marketing/offers-pricing-psychology/mistakes.md, ../../../02-pet-grooming/pricing/surcharges-and-fees.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Mistakes and failure modes

Twelve ways this goes wrong, roughly in order of how often I would expect a small grooming business to hit them. The list is from reasoning about how these tools and businesses work, not from a published study; dollar figures are illustrative and use the example businesses in [price-increase-modeling.md](price-increase-modeling.md). General pricing mistakes that have nothing to do with AI are in [../../../03-pet-marketing/price-increases-and-communication/mistakes.md](../../../03-pet-marketing/price-increases-and-communication/mistakes.md).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## Quick reference

| # | Mistake | Cost if it happens | Guardrail |
|---|---|---|---|
| 1 | Asking the AI "what should I charge?" | Prices anchored to national blog averages | Give it your data; you set the target |
| 2 | Analysing scheduled time instead of real time | Wrong segments repriced | Two-week timing tally |
| 3 | Trusting averages from tiny groups | Mispriced rare breeds | Row counts; 15-appointment minimum |
| 4 | Unchecked arithmetic | A plan built on a wrong total | Code-computed, three-row spot check |
| 5 | Firm single-number quotes from a bot | $15-$40 underquote per matted dog | Range + conditions + refusal rules |
| 6 | Agent with an outdated price list | Quotes you must honor at old prices | One dated source file; update checklist |
| 7 | Flat percentage on everything | Leaves the worst segment underpriced | Targeted table |
| 8 | Ignoring the per-client distribution | A few clients hit with $200+ a year | Top-25 review |
| 9 | Pricing the person, not the dog | Reviews, churn, legal exposure in some states | Dog-and-slot inputs only |
| 10 | Too many rates | Staff cannot explain; desk discounts | Two time-based rates at most |
| 11 | Uploading client personal data | Privacy exposure | Strip identifying columns |
| 12 | Never measuring after | Repeating or abandoning a change blind | 14/30/90-day checks |

## 1. Asking the AI what to charge

An LLM asked "what should a groomer in Columbus charge for a goldendoodle?" returns a confident range built from consumer cost guides. Those guides disagree by 20% or more with each other (see the reference points in [fundamentals.md](fundamentals.md)) and say nothing about your wait time, your skill or your rent. Owners who are nervous about pricing anchor on the low end.

**Instead:** you supply your data and a target revenue per groomer-hour; the AI computes what each cell must be to hit it. Competitor prices come from lists you collected.

## 2. Scheduled time instead of real time

If the calendar blocks every large dog for 120 minutes, the export says every large dog takes 120 minutes and the analysis shows large dogs perfectly priced. The real spread (a 70-minute lab and a 150-minute doodle in the same block) is invisible.

**Instead:** groomer start and finish times if your software records them (check-in to check-out is the dog's whole stay), or a two-week paper tally of hands-on minutes. Time standards to compare against: [../../../02-pet-grooming/capacity-scheduling/time-standards-by-breed.md](../../../02-pet-grooming/capacity-scheduling/time-standards-by-breed.md).

## 3. Small-sample averages

"Old English Sheepdogs earn $38 an hour" from 6 appointments is two dogs, one of them matted. Repricing a breed on that basis is noise.

**Instead:** require row counts on every line and ignore anything under 15 appointments. Price rare breeds by coat group and size, then adjust the individual pet.

## 4. Unchecked arithmetic

LLMs working in plain chat can slip on sums, and a tool reading a CSV can silently drop rows with odd formatting (a price stored as "$85.00" text, a blank end time). A 7% error in total revenue changes which scenario looks best.

**Instead:** insist on code-based calculation, ask what was excluded, and reconcile one number you already know: total revenue for the period should match your software's report to within a fraction of a percent.

## 5. Firm quotes from a bot

A chat or phone agent told to "give prices" will give one number. The dog arrives pelted, the groomer needs 40 extra minutes, and you either absorb $30-$40 or start the relationship with an argument. At ten such grooms a month, a $20 average shortfall is $200 a month and several bad first impressions.

**Instead:** the agent quotes a range with the deciding conditions, uses the refusal list (bite history, very overdue coats, medical issues go to a human), and logs the quote on the pet record. Wording in [instant-quote-tools.md](instant-quote-tools.md). Phone-agent specifics: [../ai-receptionist-and-phone/_overview.md](../ai-receptionist-and-phone/_overview.md).

## 6. Stale price lists in agents and forms

Prices now live in five places: booking software, website, calculator form, chat agent instructions, phone agent knowledge base, plus the printed sheet at the desk. After an increase, one of them is forgotten and quotes the old price for months. A written quote is hard to walk back.

**Instead:** keep one dated master file ("Price matrix v2027-02-01") and a checklist of every place it is copied. Put "prices valid for appointments before [date]" in the quote template during the notice period. Hallucination and stale-knowledge risk generally: [../../risks-and-compliance/hallucination-and-brand-risk.md](../../risks-and-compliance/hallucination-and-brand-risk.md).

## 7. Flat percentage increases

A flat 8% is simple to announce and leaves the structure as wrong as it was. In the example salon the doodle goes from $56 to $60 per groomer-hour under a flat increase and to $64 under the targeted one, while the already well-priced small short coats take the same 8% and become the easiest clients for a cheaper competitor to pick off.

**Instead:** targeted table from [price-increase-modeling.md](price-increase-modeling.md), then round.

## 8. Not looking at who gets hit

A change that averages 8% can land as $20 a visit on a monthly client. That client is worth $1,300 a year and learns about a $240 annual increase from an invoice.

**Instead:** the per-pet distribution and top-25 list in the scenario prompt. Cap, phase or call personally.

## 9. Pricing the person

It is technically easy to ask an AI to segment clients by "willingness to pay" using ZIP code, visit history or spend on retail, and to quote accordingly. It is the fastest route to a review that says you charge by the car in the driveway, and it is the practice state laws on algorithmic pricing aim at (New York's disclosure law is summarised in [fairness-and-customer-backlash.md](fairness-and-customer-backlash.md)).

**Instead:** inputs are the dog, the service, the slot and the travel distance. Nothing about the owner.

## 10. Rate sprawl

Weekday rate, Saturday rate, holiday rate, early-bird rate, senior-dog rate, new-client rate, loyalty tier. Each made sense when the AI modeled it. Together, no bather can quote a price and every checkout needs the owner.

**Instead:** one matrix, a short modifier list, at most two time-based rates. If a rate cannot be explained in one sentence at the desk, drop it.

## 11. Client personal data in the upload

The appointment export from most systems includes names, phones, emails and addresses. None of it is needed for pricing analysis.

**Instead:** delete those columns before upload, keep pet ID and ZIP, and check the AI tool's data-use settings. Details: [../../risks-and-compliance/privacy-and-client-data.md](../../risks-and-compliance/privacy-and-client-data.md).

## 12. No measurement afterwards

Two opposite errors follow: rolling back a sound increase after three loud complaints, or assuming it worked while staff quietly discount at the desk. Either can cost more than the increase was worth.

**Instead:** the checks in [metrics-and-revenue-impact.md](metrics-and-revenue-impact.md). Average ticket should rise by close to the modeled amount within 30 days; if it does not, prices are not being applied.

## Smaller traps

- **Letting the AI write the reason for the increase.** It will produce plausible reasons that may not be true for you. State your own.
- **Round numbers ignored.** A model output of $83.72 becomes $85 or $80; rerun totals after rounding.
- **Discounting last-minute slots publicly.** Regulars learn to wait. Offer only to a waitlist inside 48 hours.
- **Peak pricing without a peak.** A Saturday premium on a Saturday that is 85% full moves clients to competitors, not to Tuesday.
- **Forgetting commission.** Announce to groomers what the increase does to their pay before clients hear it; otherwise the first they know is a client complaining at the table.
- **Changing prices on already-booked appointments without notice.** Check how your software treats existing bookings when a service price changes.
- **Treating a vendor's "AI pricing" label as a capability.** Ask what inputs it uses and whether you can see the rule.

## Pre-launch test (15 minutes)

Before any new prices or quote tool go live:

1. Quote five real past dogs through every channel (desk sheet, assistant, form, chat agent, phone agent). All five channels must give the same range.
2. Ask each automated channel for a quote on a dog it should refuse (bite history; 20 weeks overdue doodle). It must hand off.
3. Ask each one "can you do it for less?" It must not negotiate.
4. Check one booked-in-advance appointment after the effective date: is the price what you announced for that client?
5. Have a staff member explain the doodle price and the Saturday rate out loud in one sentence each.

## How a groomer makes money with this

- Most of the money lost here is silent: underquotes, uncharged surcharges, desk discounts and stale agent prices. Mistake 5 alone is about $200 a month in the example above; count your own for the rest.
- Run the 15-minute pre-launch test every time prices change. It catches the stale-price and firm-quote failures before a client does.
- Keep one dated master price file and a list of everywhere it is copied.
- Protect the relationship: review the top-25 list, never price the person, and measure at 14, 30 and 90 days before deciding anything worked or failed.
