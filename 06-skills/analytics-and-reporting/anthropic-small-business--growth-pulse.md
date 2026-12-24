---
title: growth-pulse (Anthropic Small Business plugin)
domain: skills
type: analytics-and-reporting
angle: anthropic-small-business--growth-pulse
skill_name: growth-pulse
publisher: Anthropic (knowledge-work-plugins, `small-business` plugin)
source_url: https://github.com/anthropics/knowledge-work-plugins/tree/main/small-business/skills/growth-pulse
kind: claude-skill
runs_on: [cowork, claude-code, claude-ai]
requires: [none (exports work); optional HubSpot, Square / Stripe / PayPal, Shopify, QuickBooks, TikTok Ads, Mailchimp, Gmail or Microsoft 365]
licence: Apache-2.0
cost: free (Claude plan)
maintenance: "inside plugin v1.35.4 (2026-12-16); skill folder last commit 2026-12-17; repo 38.6k stars (observed 2026-12-24)"
verification: read-skill-text
jobs: [report-results, run-ads]
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [comparison.md, anthropic-small-business--business-pulse.md, anthropic-small-business--report-builder.md, cluster--anthropic-small-business-briefs-and-reports.md, anthropic-marketing--performance-report.md, coreyhaines31--attribution.md, ../paid-ads/anthropic-small-business--ad-manager.md, ../skill-ecosystems-and-collections/anthropic--small-business-plugin.md, ../../01-marketing/marketing-analytics-attribution/_overview.md, ../../03-pet-marketing/marketing-metrics-and-benchmarks/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# growth-pulse (Anthropic Small Business plugin)

## What it is

The growth-side reporting skill in Anthropic's `small-business` plugin: one page that says whether marketing and sales are working and names three actions for the week. Source: [growth-pulse/SKILL.md](https://github.com/anthropics/knowledge-work-plugins/blob/main/small-business/skills/growth-pulse/SKILL.md) (about 9.8k characters, plus four reference files, all read in full). Its finance-side twin is [business-pulse](anthropic-small-business--business-pulse.md).

## What it does

Pulls sales, pipeline, ad, email and inbox data plus public reviews in one parallel batch, computes five views, connects them into a single explanation of the period, and ends with three ranked actions, or says plainly that nothing is urgent.

## Trigger conditions

Questions about how marketing or sales is doing, whether a campaign paid off, where leads come from, or where to put next month's money. Narrow questions get one slice of the report.

## Inputs and outputs

Inputs: whatever is connected, or a CRM export, sales report and ads CSV. Outputs: a chat pulse and an HTML page with a panel and status per view, plus the three actions.

## Tools and connectors required

None required. The skill is written to say something useful on one source and more on six. Missing views are marked "n/a" and listed, not dropped. TikTok is the only native ads source; Google Ads arrives by CSV. Reviews come from web research or pasted text. If QuickBooks is connected, its revenue figure wins; revenue claimed by Mailchimp or an ad platform is shown separately. Response time needs CRM timestamps, so without a CRM or an inquiry log it is unavailable.

## Method it encodes

- **Five views:** channel trend, funnel conversion, campaign return, product performance, customer sentiment.
- **The story, not the dashboard.** Named cross-view readings: spend and cost per lead rising together means saturation; strong lead volume with a falling win rate points at lead quality or response speed; one product carrying the trend means fragile growth; falling sentiment with steady revenue is an early warning.
- **Default thresholds** (reference file, to be tuned per owner): for example red when one channel exceeds 80% of revenue, when a funnel stage loses more than 70%, when median first response exceeds 24 hours (green is under one), when repeat purchase rate falls more than 10%, or when the 90-day review average falls below 3.8. Win rate is green at 20% and red under 10%; return on ad spend is green at 3x.
- **Three actions,** each with what to do, the number behind it and what it is worth, ranked by size not ease.
- **Refusals:** no invented attribution, no CRM forecast value reported as revenue, no double-counting a sale that appears in two systems, no manufactured urgency.

## Quality and depth

Medium-deep; its value is the synthesis and honesty rules. It is not an attribution method. One warning: the worked example gets its own cost per lead wrong (USD 3,200 for 47 leads is about USD 68, not the 18 shown), so check the arithmetic.

## Maintenance, licence and cost

Apache-2.0, Anthropic-maintained, plugin version 1.35.4 dated 2026-12-16. Free.

## Fit for a grooming business

Fit 4. The question it answers is the one a groomer asks, and the zero-connector path fits an owner whose data lives in booking-software exports. What needs translating: "leads, qualified, won" becomes inquiries, booked first visits and second visits; "products" becomes services and add-ons; Square or Stripe supply revenue but not client source, so the owner must export new clients by source. The win-rate bands suit sales deals; most groomers should set a much higher target for inquiries that book. There is no rebooking-within-interval, no-show or new-client view unless the owner asks for it, and Google Business Profile calls and direction requests are not among its sources.

## How a groomer makes money with this

Before sharing an export, delete card details, addresses and anything the job does not need, and use a client number instead of names and phones where you can.

1. Each month export appointments (with client source and service) and any ad reports; ask for the pulse.
2. Act on the largest of the three actions only. If response speed is red, fix that before buying more leads.
3. Tell it your own thresholds once (for example, rebooking within eight weeks), and log when each inquiry arrived and was answered.

Example prompt: "Here are last month's and this month's appointment exports (with phone numbers, emails, addresses, card details and vet notes removed) and my Google Ads report. Is my marketing working? Treat inquiries, first visits and second visits as the funnel, and give me three actions with what each is worth."
