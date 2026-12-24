---
title: validate-data (Anthropic data plugin)
domain: skills
type: analytics-and-reporting
angle: anthropic-data--validate-data
skill_name: validate-data
publisher: Anthropic
source_url: https://github.com/anthropics/knowledge-work-plugins
kind: claude-skill
runs_on: [claude-code, cowork, claude-ai]
requires: [none]
licence: Apache-2.0
cost: free
maintenance: "installed data plugin v1.1.1; parent repo 38.6k stars, last push 2026-12-18 (observed 2026-12-24)"
verification: read-skill-text
jobs: [report-results]
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [comparison.md, anthropic-data--analyze.md, anthropic-data--explore-data.md, coreyhaines31--analytics.md, ../../01-marketing/customer-lifetime-value-unit-economics/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# validate-data (Anthropic data plugin)

## What it is

The quality-assurance skill in Anthropic's `data` plugin (installed v1.1.1; [anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins)). About 2,200 words in one `SKILL.md`. It reviews an analysis that already exists; it does not produce one.

## What it does

Checks an analysis for methodological errors, calculation mistakes, misleading charts and conclusions the data does not support, then issues a verdict in three grades: ready to share, share with caveats, or needs revision.

## Trigger conditions

`/validate-data`, or a request to review an analysis before presenting it, spot-check calculations, confirm a query's results look right, or judge whether conclusions follow from the data.

## Inputs and outputs

Input: the analysis in the conversation, or a file (markdown, notebook, spreadsheet), or a query with its results. Output: a validation report with the overall verdict, a methodology review, issues found with severity, calculation spot-checks, a chart review, suggested improvements, required caveats and a confidence assessment.

## Tools and connectors required

None.

## Method it encodes

- **Eight-step review**: methodology and assumptions, a pre-delivery checklist, known pitfalls, calculation verification, chart review, narrative review, improvements, confidence rating.
- **A checklist in four blocks**: data quality, calculations, reasonableness, presentation.
- **A named catalogue of pitfalls**, each with how to detect it: join explosion (rows multiplied by a bad join), survivorship bias, comparing an incomplete period to a complete one, a denominator that changes between periods, averaging averages, timezone mismatches, and selection bias in how segments were defined.
- **Sanity checks by magnitude** and cross-validation: recompute the number a second way, compare with a known external figure, check that parts sum to the whole.
- **A documentation template** (question, sources, definitions, method) so the analysis can be repeated next month.

Its stance is sceptical: a clean-looking number is not accepted until it has been reproduced.

## Quality and depth

The most transferable skill in the plugin. The pitfall catalogue is specific and each entry is a mistake that occurs in small-business data too. Its SQL-flavoured examples need translating. No scripts or evals.

## Maintenance, licence and cost

Apache-2.0, free, Anthropic-maintained.

## Fit for a grooming business

A groomer acts on single numbers ("Facebook ads cost me $38 per new client") and usually has nobody to check them. Four of the catalogued pitfalls hit grooming data directly:

- **Incomplete period**: this month's rebook rate looks terrible because clients seen last week have not had time to rebook.
- **Denominator shift**: no-show rate "improved" because cancelled appointments were added to the base.
- **Average of averages**: average ticket computed as the mean of each groomer's average, ignoring that one groomer does three times the volume.
- **Survivorship**: "clients who buy a package stay longer", measured only among clients who stayed long enough to be offered one.

The skill is jargon-heavy, so ask for the verdict in plain language. It is equally useful for checking a report an agency or an ad platform hands you.

## How a groomer makes money with this

- Run it on any number before spending against it. Catching one inflated "cost per new client" figure before scaling an ad budget pays for the habit; the money math is in [customer lifetime value and unit economics](../../01-marketing/customer-lifetime-value-unit-economics/_overview.md).
- Run it on the monthly report before it goes to a business partner, lender or franchisee.
- Use the documentation template once to write down how each KPI is calculated, so month-to-month changes reflect the business and not a changed formula.

Example prompt:

> /validate-data Here is the monthly report you (or my marketing agency) produced. Check it before I act on it: is each rate calculated on a complete period, are the same appointments in the numerator and denominator, is average ticket weighted by volume, and is "cost per booked new client" using all ad spend and only genuinely new clients? Give me a plain verdict and the caveats I should keep in mind.
