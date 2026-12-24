---
title: Lease and contract review with AI - abstracts, dollar schedules, grooming-specific clauses and negotiation asks
domain: ai
type: ai-business-planning-and-finance
angle: lease-and-contract-review
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: cost
related: [_overview.md, loan-and-financing-analysis.md, expansion-and-second-van-decision.md, mistakes-and-failure-modes.md, ../../risks-and-compliance/privacy-and-client-data.md, ../../risks-and-compliance/hallucination-and-brand-risk.md, ../../../02-pet-grooming/salon-buildout-layout/lease-terms.md, ../../../02-pet-grooming/salon-buildout-layout/site-selection-and-demographics.md, ../../../02-pet-grooming/unit-economics/cost-structure-benchmarks.md, ../../../02-pet-grooming/staffing-compensation/employee-vs-contractor-classification.md, ../../../06-skills/ops-and-bookkeeping/anthropic-small-business--contract-review.md, ../../../06-skills/ops-and-bookkeeping/cluster--anthropic-legal-plugin.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Lease and contract review

General information, not legal advice. An AI assistant is not a lawyer, can miss or misread a clause, and does not know your state's landlord-tenant or contract law. Use it to get prepared and to cut the lawyer's bill, not to replace the lawyer on anything you will be bound to for years.

A commercial lease is the largest contract most salon owners ever sign: about $211,000 over five years in the example below. Most sign it after one skim. An assistant will read all 40 pages, pull out every dollar and deadline, and draft the questions, in about an hour of your time. The trade knowledge on what terms to want is in [02-pet-grooming/salon-buildout-layout/lease-terms](../../../02-pet-grooming/salon-buildout-layout/lease-terms.md); this file is the AI method.

## What to expect from an AI read

| Reliable | Needs a human |
|---|---|
| Listing rent, escalators, deposits, fees and dates as written | Whether a clause is enforceable in your state |
| Building a year-by-year cost schedule | Whether the rent is fair for that centre |
| Spotting one-sided or unusual clauses and explaining them plainly | What the landlord will actually concede |
| Finding what is missing (no exclusivity, no renewal option, no cap) | Reading exhibits that were not uploaded, or a poor scan |
| Drafting a term-by-term counter-proposal | Final wording of an amendment |

Long scanned PDFs are the main failure point: if the scan is an image, the model may silently skip pages. Ask it to list the section numbers and page count it read, and compare with the document.

## Step 1: prepare the document

1. Get the full lease including exhibits (rules, work letter, CAM estimate, guaranty).
2. Remove or black out your Social Security number, tax ID, bank details and home address on the guaranty page. The analysis does not need them. Data handling rules are in [privacy-and-client-data](../../risks-and-compliance/privacy-and-client-data.md).
3. Use a paid plan with training on your data switched off, or a business plan.

## Step 2: the lease abstract prompt

```
Attached is a commercial lease I am considering for a dog grooming salon in [CITY, STATE].
First, list every section and exhibit you can read, with page numbers, so I can confirm nothing
is missing. Then produce a lease abstract as a table, quoting the section number for each item:
- Parties, premises, square footage (and how it is measured), permitted use
- Term, commencement and rent-start dates, renewal options and how renewal rent is set
- Base rent by year; escalator; free-rent period
- Additional rent: CAM, taxes, insurance (NNN), how they are estimated, reconciled and capped;
  management or admin fees; my share percentage
- Utilities and how water is metered
- Security deposit, personal guaranty (scope, cap, any burn-off)
- Tenant improvement allowance, who does the work, what happens to improvements at the end
- Repair and replacement responsibility: HVAC, plumbing, drains, water heater, storefront, roof
- Assignment and subletting, including on sale of my business
- Default, cure periods, late fees, landlord remedies, acceleration of rent
- Relocation, demolition, early termination, continuous-operation and operating-hours clauses
- Exclusivity and restrictions on other tenants; restrictions on me (noise, odour, animals in
  common areas, signage, parking)
- Every deadline that requires written notice from me, as a dated list
Where the lease is silent on an item, write "NOT ADDRESSED". Do not infer.
```

## Step 3: the dollar schedule

```
Using only figures from the abstract, build a year-by-year table of total occupancy cost:
base rent, estimated NNN charges growing at [4]% a year unless the lease caps them, utilities I
estimate at $[600] a month, and any fees. Show cost per month, per year, and as a percent of
revenue assuming revenue of $[360,000] in year 1 growing [3]% a year. Then show the same table
under each change I might negotiate: [2 months free base rent; escalator 2% instead of 3%;
CAM increases capped at 3% a year; TI allowance of $20 per sq ft]. Use spreadsheet formulas.
```

Worked example: the model salon's 1,200 sq ft at $26 base and $7 NNN per sq ft, a 3% base escalator and NNN growing 4% a year (model inputs from [salon-pnl-model](../../../02-pet-grooming/unit-economics/salon-pnl-model.md); growth rates are my assumptions).

| Year | Base per sq ft | NNN per sq ft | Annual cost | % of flat $360,000 revenue |
|---|---|---|---|---|
| 1 | $26.00 | $7.00 | $39,600 | 11.0% |
| 2 | $26.78 | $7.28 | $40,872 | 11.4% |
| 3 | $27.58 | $7.57 | $42,186 | 11.7% |
| 4 | $28.41 | $7.87 | $43,542 | 12.1% |
| 5 | $29.26 | $8.19 | $44,943 | 12.5% |
| **Total** | | | **$211,142** | |

Rent that starts at 11% of revenue reaches 12.5% by year 5 unless revenue grows about 3.2% a year. That is one more reason for an annual price increase.

What each negotiated term is worth over the five years:

| Ask | Value |
|---|---|
| Tenant improvement allowance of $20 per sq ft | $24,000 up front |
| Two months of free base rent | $5,200 |
| CAM increases capped at 3% a year instead of running at 8% (about $900 if they run at the 4% in the table above) | $4,682 |
| Escalator of 2% instead of 3% | $3,279 |
| Guaranty limited to 6 months of rent after year 2 | Cuts personal exposure at month 24 from about $130,700 of remaining rent to about $21,000 |

The guaranty line is not a saving on paper, and it is the one that protects your house.

## Step 4: grooming-specific clause check

General lease checklists miss what makes a grooming salon different: water, hair, noise and animals.

```
Review the lease against this list for a dog grooming salon. For each item say: covered
favourably / covered unfavourably / not addressed, quote the section, and draft one sentence
I could propose.
1. Permitted use broad enough for grooming, self-wash, retail, and add-on services I may add
   (daycare, training, mobile dispatch).
2. Exclusivity: no other grooming business, and no pet store or vet offering grooming, in the centre.
3. Plumbing: who installs and maintains hair interceptors and floor drains; who pays for drain
   backups caused by hair.
4. Water: sub-metered or shared by square footage. Grooming uses far more water than a shop tenant.
5. HVAC: capacity for dryers and humidity; who replaces the unit if it fails; cap on my cost.
6. Noise and odour: any clause letting the landlord default me for barking or smell complaints.
7. Animals in common areas, pet relief area, waste disposal.
8. Parking and short-stay spaces for drop-off and pick-up; van parking if I run mobile units.
9. Hours: any requirement to open set hours or days; access early mornings.
10. Signage rights including the pylon sign.
11. Assignment on sale of the business without the landlord taking a fee or resetting rent.
12. Restoration: do I have to remove tubs and plumbing at the end of the term.
13. Permits: a written right to cancel, with my deposit back, if zoning, building or animal
    permits are refused; no rent before approval.
```

## Step 5: questions for the attorney and the counter-proposal

```
From the abstract and clause check, write: (a) the 10 questions I should ask a commercial lease
attorney in [STATE], ordered by dollars at risk; (b) a one-page term-by-term counter-proposal
to the landlord's broker in a polite, businesslike tone, with my five most valuable asks first
and two I am willing to trade away. Mark anything where state law is likely to matter.
```

Sending the attorney the full lease with an abstract, a dollar schedule and ten ranked questions can shorten the review, perhaps to one or two hours (my estimate, unsourced). Ask for a fixed fee.

## Other contracts worth the same treatment

| Contract | What to make the AI extract |
|---|---|
| Card processing agreement | Term and auto-renewal, early termination fee, monthly minimums, rate tiers, whether the terminal is on a separate non-cancellable lease |
| Grooming software subscription | Price-increase rights, auto-renewal notice window, who owns and can export client data, fees on payments processed through it. Feature truth is in [grooming-software-ai-features](../grooming-software-ai-features/_overview.md) |
| Equipment lease | True rate (see [loan analysis](loan-and-financing-analysis.md)), evergreen renewal, buyout price, who insures |
| Van conversion purchase agreement | Deposit refundability, delivery date and remedies for delay, warranty on the conversion versus the chassis, change-order pricing |
| Franchise disclosure document and agreement | Every recurring fee as a percent of revenue, territory protection, required purchases, renewal and transfer fees, what Item 19 does and does not include. See [franchise-item-19-benchmarks](../../../02-pet-grooming/unit-economics/franchise-item-19-benchmarks.md) |
| Booth rental or contractor agreement | Control terms that could make the groomer an employee in your state; see [employee-vs-contractor-classification](../../../02-pet-grooming/staffing-compensation/employee-vs-contractor-classification.md) |
| Employment agreement with a non-solicit or non-compete | Enforceability varies sharply by state (California voids most employee non-competes; model knowledge, verify). Ask the AI for the questions, and an employment attorney for the answer |
| Marketing or AI-agent vendor contract | Minimum term, who owns the ad account and phone number, cancellation, data use. See [tools-landscape/vendor-evaluation-checklist](../../tools-landscape/vendor-evaluation-checklist.md) |

A generic prompt for any of them:

```
Summarise this contract in a table: what I pay and when; how long I am bound; how it renews and
the exact notice needed to stop it (with the calendar date if signed today); what it costs to
leave early; what the other side can change unilaterally; what I am promising; what happens to my
data, equipment or phone number at the end. Quote the section for each. List the five clauses
most unfavourable to me and what a reasonable alternative would say.
```

Put every notice deadline the AI finds into your calendar with a 60-day reminder. Missed auto-renewal windows are the most common avoidable contract cost for a small shop (my observation, unsourced).

## Where AI review goes wrong

- It summarizes the lease it expected, not the one you uploaded. Always require section numbers and spot-check three.
- It treats the landlord's CAM "estimate" as the cost. Estimates are reconciled later, usually upward.
- It answers legal questions confidently. "Is this guaranty enforceable?" is not a question it can settle.
- It misses what sits in a separate document: the rules and regulations exhibit, the guaranty, a side letter.

## How a groomer makes money with this

1. Before any lease meeting, run steps 2 to 4. Walk in knowing the five-year total ($211,142 in the example) and your ranked asks. Check permits first, and sign only if you can leave when a permit is refused.
2. Ask for a TI allowance, free rent, a CAM cap and a lower escalator together. In the example they are worth about $37,000 over the term.
3. Negotiate the guaranty down. In the example a cap removes about $110,000 of personal exposure at month 24.
4. Get exclusivity in writing. A competing groomer two doors down could cost you more than the rent saving.
5. Run every existing contract through the generic prompt once this year and calendar the notice dates. Cancel or renegotiate anything on auto-renew that you would not buy again today.
