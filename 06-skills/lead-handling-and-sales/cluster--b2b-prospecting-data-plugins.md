---
title: B2B prospecting data plugins — Apollo, Clay, Lusha, ZoomInfo, Hunter, Leadfeeder, Vibe Prospecting
domain: skills
type: lead-handling-and-sales
angle: cluster--b2b-prospecting-data-plugins
skill_name: apollo, clay, lusha, zoominfo, hunter, leadfeeder, vibe-prospecting
publisher: Apollo.io, Clay, Lusha, ZoomInfo, Hunter.io, Leadfeeder, vibeprospecting.ai (Explorium)
source_url: https://github.com/anthropics/claude-plugins-official
kind: claude-plugin
runs_on: [claude-code, cowork]
requires: [a paid account with the respective data vendor; each plugin bundles the vendor's MCP server or CLI]
licence: MIT (Apollo, Lusha, ZoomInfo, Hunter); Apache-2.0 (Leadfeeder); not stated (Clay); unknown (Vibe Prospecting)
cost: plugins free; each needs a paid or credit-metered vendor subscription
maintenance: "all pushed between 2026-12-08 and 2026-12-24 except Vibe Prospecting, whose repo returned 404 (observed 2026-12-24)"
verification: read-readme
jobs: []
grooming_fit: 1
applies_to: [multi-location]
revenue_lever: other
related: [comparison.md, cluster--coreyhaines31-prospecting-and-cold-email.md, hubspot--hubspot-sales.md, ../crm-and-automation/, ../../05-lead-conversion/_taxonomy.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# B2B prospecting data plugins

## What it is

Seven plugins in the official Claude Code marketplace (`anthropics/claude-plugins-official`, read from the local `marketplace.json`) that connect Claude to a B2B contact or company database. They are one cluster because they do one job: find business decision-makers and their emails or phone numbers. For each I read the marketplace entry, listed the repo's skills, and read one skill's frontmatter. Vibe Prospecting is `verification: listing-only`: its source repo (`explorium-ai/vibeprospecting-plugin`) returned 404 on 2026-12-24, so only the marketplace description was seen.

## What it does

| Plugin | Source repo | Skills seen | Core job |
|---|---|---|---|
| `apollo` | apolloio/apollo-mcp-plugin (46 stars, MIT) | prospect, enrich-lead, sequence-load, analytics, gtm-strategist, onboarding | Find and rank prospects from an ICP, enrich, load into sequences |
| `clay` | clay-run/agent-plugins (163 stars) | about 40, including searches, sequences-writing, signals, workflows-inbound-lead-routing | Query Clay tables, search its GTM database, build workflows and Sequencer campaigns through the Clay CLI |
| `lusha` | lusha-oss/lusha-mcp-plugin (MIT) | prospect, enrich-contact, lookalike-prospect, score-my-list, outreach-sequence and six more | Call-ready lists with verified phone numbers |
| `zoominfo` | Zoominfo/zoominfo-mcp-plugin (MIT) | about 35, including score-leads, build-list, meeting-prep, call-coaching, objection-blocker-tracker | Search, enrich, score, and chained rep workflows |
| `hunter` | hunter-io/claude-plugin (MIT) | 15, including domain-search, email-finder, email-verifier, cold-email-coach | Find and verify professional email addresses |
| `leadfeeder` | Leadfeeder/leadfeeder-mcp-plugin (Apache-2.0) | daily-visitor-brief, visitor-company-brief, find-my-buyer, outreach-companion, add-to-pipeline | Identify *companies* visiting a website and who to contact there |
| `vibe-prospecting` | not reachable | not seen | Natural-language B2B search, match, enrich and export |

## Trigger conditions

"Build a lead list", "find me [title] at [company type]", "enrich this contact", "who visited my site", "score these leads".

## Inputs and outputs

Input: an ideal customer profile in words, a domain, or a list of names. Output: ranked tables of people and companies with contact data, often saved back to the vendor's lists or a CRM. Several skills stage approvals before spending credits.

## Tools and connectors required

Each needs its vendor account and OAuth sign-in. Without the account the skills have nothing to query.

## Method it encodes

Search first and show results before enriching (Apollo); return verified phone numbers alongside emails (Lusha); tier leads Hot / Warm / Cold with a response-time SLA per use case and fail loudly on a mistyped email rather than guess (ZoomInfo `score-leads`); chain discovery, contact search, verification and enrichment (Hunter); rank visiting companies by fit and engagement (Leadfeeder). The common opinion is credit discipline: preview, confirm, then spend.

## Quality and depth

Vendor-built and competent; ZoomInfo's and Leadfeeder's skills are long (18k and 30k characters for the two I measured). All are wrappers around their own data, so quality equals the vendor's coverage.

## Maintenance, licence and cost

All actively pushed in December 2026 apart from the unreachable Vibe Prospecting repo. Plugins are free; the data is not, and pricing was not checked here.

## Fit for a grooming business

Very low, and it should be said plainly: these databases index employees of companies. A pet owner looking for a groomer is not in them. Leadfeeder identifies visiting *companies* by network, which is meaningless for household traffic. The single defensible use is the same partner-outreach job described in the [prospecting and cold-email file](cluster--coreyhaines31-prospecting-and-cold-email.md), and for a local list of 30 vets and trainers a Google Maps search by hand is cheaper than any of these subscriptions. A franchisor recruiting franchisees, or a grooming-software or pet-product company, is the real audience.

The marketplace's `apollo-skills` plugin is unrelated: it is Apollo GraphQL developer tooling, not Apollo.io sales data.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

1. Do not buy a prospecting-data subscription to find grooming clients. Spend the money on answering the leads you already get (see [speed-to-lead](anthropic-small-business--speed-to-lead.md)).
2. If you run a multi-location group selling corporate pet-benefit or property-management partnerships, a single month of Apollo or Hunter is enough to build the partner list; set the end date when you start. Emails need your mailing address and an opt-out, and Canada has consent rules.
3. Franchise development teams can use them as designed.

Example prompt: "Using Hunter, find the practice manager's verified email for these 25 veterinary clinics in my county and put them in a list called 'Referral partners'. Show me the credit cost before you run it."
