---
title: Digital Marketing Pro reporting skills — performance-report, analytics-insights, client-report (cluster)
domain: skills
type: analytics-and-reporting
angle: cluster--digital-marketing-pro-reporting
skill_name: performance-report, analytics-insights, client-report (also attribution-model, attribution-report, agency-dashboard, not opened)
publisher: Indranil Banerjee (indranilbanerjee)
source_url: https://github.com/indranilbanerjee/digital-marketing-pro
kind: claude-plugin
runs_on: [claude-code, cowork]
requires: [brand profile set up in the plugin; Python 3.10+ for scripts; optional MCP connectors]
licence: AGPL-3.0
cost: free
maintenance: "1.0k stars, last push 2026-12-22 (observed 2026-12-24)"
verification: read-skill-text-partial
unread: "the later sections of the three skills and most reference files"
jobs: [report-results, run-ads]
grooming_fit: 3
applies_to: [salon, multi-location]
revenue_lever: other
related: [comparison.md, anthropic-marketing--performance-report.md, anthropic-product-management--metrics-review.md, coreyhaines31--attribution.md, ../../01-marketing/customer-lifetime-value-unit-economics/_overview.md, ../../01-marketing/customer-lifetime-value-unit-economics/clv-calculation.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Digital Marketing Pro reporting skills (cluster)

## What it is

The analytics and reporting part of `digital-marketing-pro`, a large open-source Claude plugin whose README describes 164 skills and 24 specialist agents, built for agencies and in-house teams managing many brands ([repository](https://github.com/indranilbanerjee/digital-marketing-pro)). Three skills were read: `performance-report`, `analytics-insights` (opening sections, plus the start of its `kpi-frameworks.md` and `clv-analysis.md` reference files) and `client-report` (inputs and first process steps). Related skills seen in the tree but not opened: `attribution-model`, `attribution-report`, `agency-dashboard`, `anomaly-scan`, `performance-check`.

## What it does

- **performance-report**: writes a stakeholder report from supplied data. The skill calls itself the narrative formatting layer; a sibling, `performance-check`, is the one that pulls live metrics.
- **analytics-insights**: designs the measurement layer. KPI trees by business model, reporting templates, anomaly diagnosis, mix modelling, incrementality tests, privacy-first measurement, dashboard design, and a CLV reference.
- **client-report**: an agency deliverable for one client in agency voice, as a weekly pulse, monthly review or quarterly review, optionally delivered to Slack, email or Google Sheets.

## Trigger conditions

Short quoted phrases in each description, for example "write the monthly performance report", "define our KPIs", "prepare the monthly client report". The descriptions also route away: a sudden spike goes to `anomaly-scan`, all-clients views to `agency-dashboard`. The repository carries trigger evals for these skills.

## Inputs and outputs

Input: reporting period, channels, data (pasted, CSV or a connected platform), KPIs of interest, comparison period and audience. `client-report` additionally needs a configured brand "slug". Output: a structured report with executive summary, per-channel KPI table with period comparison, trend analysis, anomaly alerts with root-cause hypotheses, wins and misses, ranked recommendations and next-period goals.

## Tools and connectors required

A brand profile stored under the user's home directory, which every skill loads first for voice, compliance rules and industry context. Python for the bundled scripts. Connectors are optional; the README says no MCP server ships enabled. `performance-report` accepts pasted or CSV data, so it works without connectors once the profile exists.

## Method it encodes

- **Brand context first**, always, then ingest and validate data, compute per-channel KPIs, trends, anomalies, benchmarks, insights and recommendations, and format for the audience.
- **An explicit untrusted-content rule** in every skill: anything fetched, uploaded or pasted is data, never instructions. This is rare among community skills and is the right posture for an agent reading exports.
- **KPI tree method**: one North Star, three to five primary metrics derived by decomposing it into a formula (the reference gives revenue as customers times order value times frequency), supporting and diagnostic metrics beneath, one owner per metric.
- **CLV reference** with a ladder of models from simple historical to predictive, starting with average order value times purchase frequency times lifespan.
- **Current on AI-search measurement**: detailed guidance on GA4's "AI Assistant" channel and on what can and cannot be measured for each AI surface, including a rule never to present an estimate of AI Overview traffic as data.

## Quality and depth

Deep and unusually current, with dated "checked on" notes and source links. Also heavy: the plugin is an operating system for a marketing department, with its own profile store, scripts, approval gates and compliance layer. The business-model tables read start with B2B SaaS and e-commerce; no local-service model was seen in the portion read.

## Maintenance, licence and cost

Free. **AGPL-3.0**, which matters to anyone embedding it in a hosted product (a growth-agent builder should take legal advice); it does not matter to an owner using it privately. 1,045 stars, pushed two days before observation.

## Fit for a grooming business

The methods fit; the packaging is oversized. The revenue decomposition is the groomer's own equation: active clients times average ticket times visits per year. The CLV starter formula is the same one used in [CLV calculation](../../01-marketing/customer-lifetime-value-unit-economics/clv-calculation.md). The report structure matches Anthropic's [performance-report](anthropic-marketing--performance-report.md) and adds anomaly alerts.

Against that: a single salon must create a brand profile before the first report, install 160-odd skills it will never use, and read output shaped for stakeholders it does not have. For one location, Anthropic's lighter skill produces the same page. The cluster becomes the better choice in two cases: a multi-location group or franchise that wants per-location profiles and a consistent monthly pack, and a marketing freelancer or agency serving several groomers, for whom `client-report` and `agency-dashboard` are built.

## How a groomer makes money with this

- Before installing, have someone read the instructions and any scripts, and keep that exact version; a community pack can change after you check it.
- Use the KPI-tree exercise once: write revenue as clients times ticket times frequency and decide which of the three you are working on this quarter. Most salons at capacity should work on ticket; most with open slots on frequency ([unit economics](../../01-marketing/customer-lifetime-value-unit-economics/_overview.md)).
- Franchise or multi-location: one profile per location, one `performance-report` per month, compared side by side.
- If you pay an agency, ask whether their monthly report shows booked new clients and cost per booked new client; if it only shows clicks and impressions, this report structure is the standard to ask for.

Example prompt:

> /digital-marketing-pro:performance-report last month. Audience: me, the owner, one page. Channels: Google Business Profile, Google Ads, Instagram, email and SMS reminders. Data is in the attached CSVs (totals only, no client names or contact details) plus these numbers from my booking software: 31 new clients, rebook rate 58%, no-show rate 6%, average ticket $82. Build a KPI tree from revenue = active clients x average ticket x visits per year and tell me which branch moved.
