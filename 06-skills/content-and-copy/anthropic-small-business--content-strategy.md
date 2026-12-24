---
title: content-strategy (Anthropic small-business plugin)
domain: skills
type: content-and-copy
angle: anthropic-small-business--content-strategy
skill_name: content-strategy
publisher: Anthropic
source_url: https://github.com/anthropics/knowledge-work-plugins/tree/main/small-business/skills/content-strategy
kind: claude-plugin
runs_on: [cowork, claude-code]
requires: [QuickBooks or PayPal or Square connector (optional; CSV export works)]
licence: Apache-2.0
cost: free (needs a paid Claude plan)
maintenance: "plugin v1.35.4; small-business folder last commit 2026-12-17; repo 38.6k stars (observed 2026-12-24); not installed on this machine"
verification: read-skill-text
jobs: [fill-the-book, raise-prices-and-upsell, report-results]
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: upsell
related: [coreyhaines31--content-strategy.md, cluster--anthropic-marketing-content-drafting.md, comparison.md, ../../02-pet-grooming/_taxonomy.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# content-strategy (Anthropic small-business plugin)

## What it is

One of the 44 skills in Anthropic's `small-business` plugin ([anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins/tree/main/small-business), v1.35.4). Unlike every other content-strategy skill in this folder, it starts from the till: it reads what actually sold and tells the owner what to promote for the next 30 days. The skill text and all three reference files were read in full.

## What it does

Pulls about 90 days of sales by product or service, ranks top performers and slow movers, layers in seasonality, and writes a short brief: push hard, hold steady, reposition or pause, seasonal opportunities, and offers to consider. It deliberately stops before calendars or assets; a sibling skill (`social-content-engine`) takes the approved brief from there.

## Trigger conditions

The owner asks what to post, what to promote this month, what is selling, or for a content plan.

## Inputs and outputs

Inputs: sales history from a connector or an uploaded export, the owner's choice of what "top performer" means (revenue, margin, velocity or a mix), and any seasonality they already know. Output: a 200 to 400 word brief, delivered in the owner's stored format preference (styled page by default; Word, markdown, Notion or Canva on request), with structured JSON for downstream skills.

## Tools and connectors required

QuickBooks, PayPal or Square connectors are the tested paths, with Shopify and Stripe mapped in a reference file. With nothing connected it accepts a named CSV export (for Square, the Item Sales report for the last 90 days) or a pasted list. QuickBooks is the weak source for ranking services: the skill reads the profit and loss there, and the plugin's own notes say the sales-by-product report can ignore the dates requested and cover only a small part of revenue. It may also ask to save an industry to your QuickBooks profile first. Prefer the Square or booking-software export.

## Method it encodes

- Ask how to measure success before ranking anything; do not assume revenue.
- Identify the top three to five, bottom three to five, and what is trending up or down in the last 30 days.
- Weight against seasonality; with under three months of data, fall back to industry benchmarks and confirm them with the owner.
- Get explicit owner approval before the brief feeds anything else.
- Do not read a trend into a one-off spike, ignore margin, or promote something the business cannot supply.

## Quality and depth

Medium: narrow and well finished, with connector quirks documented. The only worked example is a retail boutique, not a service business. It contains no writing guidance, by design.

## Maintenance, licence and cost

Apache-2.0, actively maintained by Anthropic (folder updated a week before this was written). Free with a plan that supports plugins.

## Fit for a grooming business

High, and the only skill here built for owner-operators instead of marketing teams. Most groomers take payment through Square or a grooming platform that exports item sales, so the no-connector path works on day one. Service lines map cleanly: full grooms, bath and brush, de-shedding, nail trims, teeth brushing, add-ons, retail. The margin-versus-revenue warning matters in grooming, where a 15-minute add-on can out-earn a discounted full groom per hour. Gaps: a sales export holds no cost or minutes per service, so margin per hour has to come from you. It does not know grooming seasonality (shedding season, holiday rush, summer shave-downs) unless told. The "cannot supply" check means open table slots here, so state how many you have.

## How a groomer makes money with this

- Run it at month start with the Square item report and promote the service with the best margin per hour, not the one with the most tickets.
- Use the "reposition or pause" list to decide which add-ons to bundle into a package instead of discounting.
- Feed the approved brief to a drafting skill for the month's posts and one blog article.

Example prompt: "What should I promote this month? Here is my Square Item Sales export for the last 90 days. Rank by profit per hour of table time: a full groom takes 2.5 hours, a bath and brush 1 hour, add-ons 10 to 15 minutes. Shedding season starts in March and I have about 12 open slots a week."
