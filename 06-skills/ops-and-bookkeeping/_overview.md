---
title: Ops and bookkeeping skills — overview
domain: skills
type: ops-and-bookkeeping
angle: overview
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: cost
related: [comparison.md, ../_taxonomy.md, ../../02-pet-grooming/_taxonomy.md, ../../02-pet-grooming/staffing-compensation/pay-model-comparison.md, ../../02-pet-grooming/no-shows-deposits/policy-design.md, ../../02-pet-grooming/hiring-training-retention/recruiting-channels-and-job-ads.md, ../../02-pet-grooming/unit-economics/salon-pnl-model.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Ops and bookkeeping skills

## What this category covers

Packaged agent capabilities for the back office of a grooming business: keeping the books, closing the month, forecasting cash, paying bills, preparing payroll and tax material, managing retail stock, hiring, writing SOPs, policies and handbooks, reviewing contracts, and the connectors that reach the money systems (QuickBooks, Xero, Square, Stripe, PayPal, Gusto). Marketing skills are elsewhere (see `../_taxonomy.md`).

## Why it matters for grooming revenue

None of this brings in a new client. It decides how much of each grooming dollar the owner keeps, and whether growth decisions rest on real numbers:

- Price increases, commission rates and a second hire are all margin decisions. They need a closed, trustworthy P&L (`../../02-pet-grooming/unit-economics/salon-pnl-model.md`).
- Labor is the largest cost in a salon. Pay errors lose groomers; groomer turnover is expensive (`../../02-pet-grooming/hiring-training-retention/turnover-cost-math.md`).
- An empty grooming table is lost capacity. Faster, better hiring and written SOPs fill and keep tables productive.
- A no-show policy only recovers money if it is written, consented to and survives a chargeback (`../../02-pet-grooming/no-shows-deposits/policy-design.md`).
- Owner hours spent on paperwork are hours not spent grooming or selling.

## Files in this folder

| File | One line |
|---|---|
| [comparison.md](comparison.md) | Side-by-side table, money-movement risk by connector, picks by job, back-office stacks, gaps |
| [anthropic-small-business--month-end-prep.md](anthropic-small-business--month-end-prep.md) | Monthly close with payout reconciliation; `/close-month` chain |
| [anthropic-small-business--cash-flow-snapshot.md](anthropic-small-business--cash-flow-snapshot.md) | 30/60/90-day cash forecast |
| [anthropic-small-business--payroll-prep.md](anthropic-small-business--payroll-prep.md) | Timesheet checks and staged payroll; `/plan-payroll` chain |
| [anthropic-small-business--tax-season-organizer.md](anthropic-small-business--tax-season-organizer.md) | Quarterly estimates and 1099 prep for the accountant; `/tax-prep` chain |
| [anthropic-small-business--ap-processor.md](anthropic-small-business--ap-processor.md) | Bills from email or photos to coded entries; `/pay-the-bills` chain |
| [anthropic-small-business--inventory-planner.md](anthropic-small-business--inventory-planner.md) | Retail reorder and dead-stock planning; `/restock` chain |
| [cluster--anthropic-small-business-hiring.md](cluster--anthropic-small-business-hiring.md) | Job post, interview guide, offer letter, applicant screening |
| [anthropic-small-business--contract-review.md](anthropic-small-business--contract-review.md) | Plain-English review of leases and vendor contracts |
| [cluster--anthropic-small-business-invoice-chase-and-grants.md](cluster--anthropic-small-business-invoice-chase-and-grants.md) | Overdue-invoice reminders and grant or bid drafting; marginal for pay-at-pickup groomers |
| [cluster--anthropic-finance-plugin.md](cluster--anthropic-finance-plugin.md) | Corporate accounting methods: reconciliation, variance analysis, statements |
| [anthropic-operations--process-doc.md](anthropic-operations--process-doc.md) | SOP template skill, plus capacity-plan and vendor-review |
| [cluster--anthropic-human-resources-plugin.md](cluster--anthropic-human-resources-plugin.md) | Office-employer HR skills: interview kit, offers, onboarding, policy lookup |
| [cluster--anthropic-legal-plugin.md](cluster--anthropic-legal-plugin.md) | In-house legal skills; compliance-check is the useful one |
| [intuit--quickbooks-plugin.md](intuit--quickbooks-plugin.md) | Intuit's new QuickBooks plugin, and what the retiring one loses |
| [square--mcp-server.md](square--mcp-server.md) | Square's official MCP server |
| [xero--mcp-server.md](xero--mcp-server.md) | Xero's MCP server |
| [gusto--mcp-server.md](gusto--mcp-server.md) | Gusto's official payroll MCP server |
| [stripe--mcp-server.md](stripe--mcp-server.md) | Stripe's MCP server and developer plugin |
| [paypal--mcp-server.md](paypal--mcp-server.md) | PayPal's MCP server and developer plugin |
| [wingspan--contractor-payments-plugin.md](wingspan--contractor-payments-plugin.md) | Contractor onboarding and draft payables |
| [legalzoom--legal-plugin.md](legalzoom--legal-plugin.md) | Contract review with handoff to a paid attorney consult |
| [cluster--anthropic-office-file-skills.md](cluster--anthropic-office-file-skills.md) | xlsx, docx, pdf for commission sheets, price lists, policies |
| [onewave-ai--bookkeeping-close.md](onewave-ai--bookkeeping-close.md) | Community reconciliation and close skill working from exports |
| [onewave-ai--employee-handbook-builder.md](onewave-ai--employee-handbook-builder.md) | Community handbook builder with state-check flags |
| [owner-rx--sop-creator.md](owner-rx--sop-creator.md) | Community SOP writer at fifth-grade reading level |
| [cluster--alirezarezvani-finance-and-bizops.md](cluster--alirezarezvani-finance-and-bizops.md) | Community close, analyst, process-mapper and capacity skills |
| [cluster--n8n-quickbooks-bookkeeping-templates.md](cluster--n8n-quickbooks-bookkeeping-templates.md) | Non-Claude equivalent: n8n templates that auto-post to QuickBooks |

## The landscape

The field changed in May 2026 when Anthropic launched Claude for Small Business ([announcement](https://www.anthropic.com/news/claude-for-small-business)). The `small-business` plugin in [anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) was at version 1.35.4 with 44 skill folders on 2026-12-24, and its configuration points to 35 hosted connectors, including QuickBooks, Xero, Zoho Books, MYOB, Square, Stripe, PayPal, Shopify, Gusto, Ramp, Expensify and DocuSign. Roughly a third of its skills are back-office; they are the centre of this category and noticeably more cautious than anything else here (explicit approval gates, "absent is not zero", no guessing).

Around it sit three layers:

1. **Anthropic's older role plugins** (`finance`, `operations`, `human-resources`, `legal`, each v1.3.0): 35 skills written for corporate departments. Mostly templates and methodology; low fit for a small shop.
2. **Vendor connectors and plugins**: Intuit, Square, Xero, Gusto, Stripe and PayPal each publish an official MCP server; Wingspan and LegalZoom publish service-backed plugins. These give access, not method, and several can change books or move money.
3. **Community skills**: large packs (alirezarezvani, 31.6k stars; onewave-ai, 488 stars) contain a few strong back-office skills among hundreds of others; single-purpose skills such as OwnerRx's `sop-creator` exist but are thinly maintained. Mass-generated packs contribute shells with a title and no content.

Outside the Claude ecosystem, n8n's template library has free bookkeeping workflows that post straight to QuickBooks with no review step.

Nothing in this category is built for grooming, salons or any appointment-based service business.

## Checked and dropped

- `receipts` (Anthropic, official marketplace): not expense receipts; it reports a developer's own Claude Code usage. Irrelevant.
- `sumup` (official marketplace): developer skills for building SumUp payment integrations; the listed source repo returned 404 to `gh api` on 2026-12-24. Dropped.
- `mercadopago`: developer integration toolkit for a Latin American processor. Out of scope.
- `airwallex-agentos`: multi-currency treasury and supplier payments; read the marketplace entry only. Not relevant to a US groomer.
- `netsuite-finance-analyst`: ERP for much larger companies. Dropped as instructed.
- `shippo`: official plugin with rate-shopping, label-purchase and tracking skills (repo verified). Relevant only to a groomer shipping retail; it can buy labels, which spends money. Not catalogued.
- `gc-ai`: needs a GC AI legal knowledge-base account; aimed at in-house counsel. Read the marketplace entry and repo listing only.
- `carta-*`, `chronograph-*`, `zocks-advisor`, `govtribe`: finance-adjacent marketplace plugins for investors, advisors and government contractors. Irrelevant.
- Small Business plugin `business-pulse`, `report-builder` and `report-pack` belong to `analytics-and-reporting`.
- Homebase, When I Work, Deputy: search found only third-party MCP servers (UsefulAPI, Zapier, Composio, Truto, community repos). No vendor-published server found. Not opened, not catalogued.
- ADP: search showed an ADP-published MCP connector for Microsoft Copilot Studio (Preview) and third-party servers for Claude; no ADP connector for Claude confirmed.
- FreshBooks, Wave, Clover: only third-party or community MCP servers appeared in search; none vendor-official. Not opened.
- Toast: skipped as instructed.
- `lionelsimai/claude-skills-collection` `waiver-release` (repo holds about 10,600 skill files): opened; 38 lines of generic template with no waiver content. Dropped as boilerplate. The same pack's policy and bookkeeping skills were not opened.
- `alirezarezvani` `saas-metrics-coach`, `stock-analysis`, `passive-deal-screener`: listed only; not relevant.
- Stripe, PayPal plugin developer skills (integration best practices): noted inside the connector files, not catalogued separately.

## Related knowledge in other domains

- Grooming trade and business: `../../02-pet-grooming/_taxonomy.md`
- Pay models, commission math, tips, classification: `../../02-pet-grooming/staffing-compensation/pay-model-comparison.md`, `../../02-pet-grooming/staffing-compensation/commission-rates-and-math.md`, `../../02-pet-grooming/staffing-compensation/tips-handling.md`
- Hiring and training: `../../02-pet-grooming/hiring-training-retention/recruiting-channels-and-job-ads.md`, `../../02-pet-grooming/hiring-training-retention/onboarding-and-sops.md`
- No-shows and deposits: `../../02-pet-grooming/no-shows-deposits/policy-design.md`, `../../02-pet-grooming/no-shows-deposits/chargebacks-and-legal-limits.md`
- Sales tax: `../../02-pet-grooming/licensing-regulation/sales-tax-on-grooming-by-state.md`, `../../02-pet-grooming/retail-and-product-sales/sales-tax-on-retail.md`
- Liability and waivers: `../../02-pet-grooming/insurance-liability/_overview.md`
- Retail: `../../02-pet-grooming/retail-and-product-sales/_overview.md`
- Unit economics: `../../01-marketing/customer-lifetime-value-unit-economics/_overview.md`
- AI risk and compliance: `../../04-ai/risks-and-compliance/_overview.md`
- Other domains: `../../01-marketing/_taxonomy.md`, `../../03-pet-marketing/_taxonomy.md`, `../../04-ai/_taxonomy.md`, `../../05-lead-conversion/_taxonomy.md`

Notes on choices: the brief suggested linking `hiring-training-retention/_overview.md` and `no-shows-deposits/_overview.md`; neither file existed on 2026-12-24, so links go to existing files in those folders. Skills that chain (for example `/close-month`) are filed under their core skill.

## How a groomer makes money with this

Before installing any community skill, have someone read its instructions and every script, and install from that exact source.

1. Install the Small Business plugin, connect the POS and the ledger read-only, and close last month. Knowing true monthly profit comes before every other decision.
2. Build a commission-and-tips workbook with the xlsx skill so pay is right every period.
3. Write and attorney-check the cancellation and deposit policy, and get each client's agreement to it. Then apply it evenly: a person checks every fee first, and only clients who accepted the policy are charged.
4. When a table is empty and you are turning clients away, check that the extra bookings cover the wage, then run the hiring skills.
5. Keep every connector that can move money or change books on per-action approval. See `comparison.md` for which ones those are.
