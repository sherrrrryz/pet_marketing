---
title: Ops and bookkeeping skills — comparison
domain: skills
type: ops-and-bookkeeping
angle: comparison
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: cost
related: [_overview.md, ../_taxonomy.md, ../../02-pet-grooming/_taxonomy.md, ../../02-pet-grooming/staffing-compensation/pay-model-comparison.md, ../../02-pet-grooming/no-shows-deposits/policy-design.md, ../../02-pet-grooming/hiring-training-retention/onboarding-and-sops.md, ../../04-ai/risks-and-compliance/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Ops and bookkeeping skills — comparison

All observations dated 2026-12-24. "SB" = Anthropic Small Business plugin.

## Side by side

| Skill | Publisher | Kind | Runs on | Scope | Depth | Opinionatedness | Required tools | Output format | Local-business fit | Cost |
|---|---|---|---|---|---|---|---|---|---|---|
| [month-end-prep](anthropic-small-business--month-end-prep.md) | Anthropic (SB) | skill | Cowork, Claude Code | Monthly close, payout reconciliation | deep | high | ledger or CSV exports | xlsx + PDF packet, page | 4 | free |
| [cash-flow-snapshot](anthropic-small-business--cash-flow-snapshot.md) | Anthropic (SB) | skill | Cowork, Claude Code | 30/60/90-day cash forecast | medium-deep | medium | one data source or CSV | chat + xlsx | 3 | free |
| [payroll-prep](anthropic-small-business--payroll-prep.md) | Anthropic (SB) | skill | Cowork, Claude Code | Hours, anomalies, staged run | deep | high | Gusto / QB Payroll or sheet | run sheet page | 3 | free |
| [tax-season-organizer](anthropic-small-business--tax-season-organizer.md) | Anthropic (SB) | skill | Cowork, Claude Code | US quarterly estimate, 1099 prep | deep | high | ledger or P&L export | accountant packet | 3 | free |
| [ap-processor](anthropic-small-business--ap-processor.md) | Anthropic (SB) | skill | Cowork, Claude Code | Bills to coded entries and pay run | deep | high | uploads; optional mail + ledger | run sheet; coded import file for QuickBooks, staged bills where supported | 3 | free |
| [inventory-planner](anthropic-small-business--inventory-planner.md) | Anthropic (SB) | skill | Cowork, Claude Code | Reorder and dead stock | deep | high | Shopify / Square or CSV | reorder list, draft POs | 4 | free |
| [job-post-builder + hiring-screener](cluster--anthropic-small-business-hiring.md) | Anthropic (SB) | skills | Cowork, Claude Code | Hiring packet and applicant funnel | deep | high | none; optional mail, calendar | DOCX files, shortlist | 4 | free |
| [contract-review](anthropic-small-business--contract-review.md) | Anthropic (SB) | skill | Cowork, Claude Code | Read and redline others' contracts | medium-deep | medium | none | summary + DOCX redline | 3 | free |
| [invoice-chase + grant-rfp-writer](cluster--anthropic-small-business-invoice-chase-and-grants.md) | Anthropic (SB) | skills | Cowork, Claude Code, Claude chat | Overdue-invoice reminders; grant and bid screening and drafting | deep | high | none (CSV or documents); optional ledger, payments, mail | reminder drafts; go or no-go, matrix, draft | 1 | free |
| [finance plugin](cluster--anthropic-finance-plugin.md) | Anthropic | plugin (8 skills) | Cowork, Claude Code | Corporate accounting methods | deep | medium | none; warehouse optional | text tables | 2 | free |
| [process-doc / operations](anthropic-operations--process-doc.md) | Anthropic | skill in plugin (9) | Cowork, Claude Code | SOP template, vendor review | shallow-medium | low | none | markdown | 3 | free |
| [human-resources plugin](cluster--anthropic-human-resources-plugin.md) | Anthropic | plugin (9 skills) | Cowork, Claude Code | Office-employer HR | shallow-medium | low | none | markdown | 2 | free |
| [legal plugin](cluster--anthropic-legal-plugin.md) | Anthropic | plugin (9 skills) | Cowork, Claude Code | In-house legal workflows | deep | medium | none; playbook file | markdown | 2 | free |
| [QuickBooks plugin](intuit--quickbooks-plugin.md) | Intuit | plugin + connector | Claude apps, Codex; US only | Categorize, reconcile, bank feed, reports (new plugin; the older one stops working January 2027) | deep | medium | QuickBooks Online | chat; writes to QBO | 4 | QBO subscription |
| [Square MCP](square--mcp-server.md) | Square | MCP server | any MCP client | Full Square API | n/a (connector) | none | Square account | API data | 4 | free server; seller-level booking writes need Appointments Plus or Premium |
| [Xero MCP](xero--mcp-server.md) | Xero | MCP server | any MCP client | Xero accounting API | n/a (connector) | none | Xero + developer app | API data | 3 | Xero subscription |
| [Gusto MCP](gusto--mcp-server.md) | Gusto | MCP server | Claude, ChatGPT, others | Payroll, staff, time | n/a (connector) | none (strict usage guidance) | Gusto admin | API data | 3 | Gusto subscription |
| [Stripe MCP](stripe--mcp-server.md) | Stripe | MCP server + plugin | any MCP client | Stripe API, analytics | n/a (connector) | none (confirmation flow) | Stripe account | API data | 3 | free |
| [PayPal MCP](paypal--mcp-server.md) | PayPal | MCP server + plugin | any MCP client | Invoices, orders, disputes, reports | n/a (connector) | none | PayPal business | API data | 2 | free |
| [Wingspan](wingspan--contractor-payments-plugin.md) | Wingspan | plugin + connector | Claude Code, Codex | Contractor roster, draft payables | medium | high (preview-first) | Wingspan account | drafts in Wingspan | 2 | Wingspan subscription |
| [LegalZoom](legalzoom--legal-plugin.md) | LegalZoom | plugin + connector | Claude apps | Contract review, attorney booking | medium | medium | LegalZoom connector, paid plan | findings; consult | 3 | plan priced in skill text |
| [xlsx / docx / pdf](cluster--anthropic-office-file-skills.md) | Anthropic | built-in skills | Claude apps | File creation and editing | deep (mechanics) | high on spreadsheets | none | files | 4 | free |
| [bookkeeping-close](onewave-ai--bookkeeping-close.md) | OneWave AI | skill | SKILL.md agents | Categorize, reconcile, close from exports | deep | very high | exports; Python | close package | 4 | free |
| [employee-handbook-builder](onewave-ai--employee-handbook-builder.md) | OneWave AI | skill | SKILL.md agents | Handbook with state-check flags | medium | high | none; web search | markdown + punch list | 4 | free |
| [sop-creator](owner-rx--sop-creator.md) | OwnerRx | skill | SKILL.md agents | Frontline SOPs | medium | high | none | markdown SOP | 4 | free |
| [alirezarezvani finance / bizops](cluster--alirezarezvani-finance-and-bizops.md) | alirezarezvani | skill pack | Claude Code, Codex, Cursor, Gemini CLI | Close scripts, analyst, process mapping | deep | high | exports; Python | script reports | 2 | free |
| [n8n QuickBooks templates](cluster--n8n-quickbooks-bookkeeping-templates.md) | InfyOm; Codez & AI | agent templates | n8n | Auto-post statements and invoices | medium | low | n8n, QBO, LLM key | QBO records | 2 | free template; hosting and API paid |

## How they actually differ

**Method versus access.** Half the folder is method (skills that tell an agent how to do a job) and half is access (connectors that let it reach a system). The connectors contain no bookkeeping knowledge. An agent given only the Square or Xero server will answer questions but will not know to compare net payouts with deposits, or that an own-account transfer is not income. The Small Business skills and OneWave's `bookkeeping-close` are where that knowledge lives.

**Owner-facing versus department-facing.** Anthropic publishes two generations. The role plugins (`finance`, `operations`, `human-resources`, `legal`) speak to corporate teams: SOX testing, RACI matrices, equity grants, negotiation playbooks. The Small Business plugin covers overlapping ground for an owner: `month-end-prep` versus `reconciliation` and `close-management`; `job-post-builder` and `hiring-screener` versus `interview-prep`, `draft-offer`, `onboarding` and `recruiting-pipeline`; `contract-review` versus `review-contract`. In each pair the Small Business version is the better fit for a groomer, and it adds approval gates and no-connector fallbacks the role plugins lack. Treat the role plugins as reference material.

**Near-duplicates.**
- Monthly close: `month-end-prep` (Anthropic), `bookkeeping-close` (OneWave), `month-end-close` (alirezarezvani), `reconciliation` (Anthropic finance). OneWave's has the strictest reconciliation logic and works from files; Anthropic's SB skill has the connectors and the owner narrative; alirezarezvani's is a controller's tool; the finance-plugin skill is a textbook.
- SOPs: `process-doc` (manager-oriented template with RACI), `sop-creator` (frontline, plain language, never invent steps), `process-mapper` (diagnosis of bottlenecks, not instructions). For a grooming floor, `sop-creator`'s rules are the right ones.
- Contract review: SB `contract-review`, legal-plugin `review-contract`, LegalZoom `/review-contract`. All three read and redline; only LegalZoom ends at a human attorney.
- Overdue invoices: SB `invoice-chase`, QuickBooks' own reminders (Intuit's `chase-overdue-invoices` exists only in the retiring plugin), OneWave `cowork-invoice-chaser` (seen by name only). SB `invoice-chase` checks recent payments first, so a customer who has just paid is not chased, and it sets tone from payment history. Low relevance to pay-at-pickup grooming.
- Hiring: SB hiring pair, HR plugin skills, OneWave `cowork-hiring-screener` and `hiring-scorecard` (seen by name only).
- OneWave's pack mirrors several SB skill names (`cowork-invoice-chaser`, `cowork-hiring-screener`, `inventory-reorder-planner`); I did not read those, so I cannot say whether they are forks.

**Opinionatedness.** Highest in `bookkeeping-close` ("never plug"), `payroll-prep` (never guess a punch, never submit), `hiring-screener` (score only the rubric), `inventory-planner` (fixed cover targets), `sop-creator` (hard writing limits) and the xlsx skill (formulas only, recalculate). Lowest in the HR and operations templates and in the n8n workflows, which post without review.

**Output.** The SB skills produce files and on-screen pages (xlsx, PDF, DOCX). The role plugins and community skills mostly produce markdown. Connectors produce raw data or records in the vendor system.

**Local-business fit.** Nothing here is written for an appointment-based service business. The SB plugin's examples are contractors, shops and distributors; its assumptions that break for groomers are receivables (groomers have almost none), hourly-only payroll (groomers are mostly commission plus tips) and purchase orders.

## Which connectors can move money or change the books

Based on vendor documentation read on 2026-12-24. "Gate" means a control outside the model's own judgment.

| Connector | Read | Change records / books | Move or commit money | Built-in gate | Suggested default for a groomer |
|---|---|---|---|---|---|
| Intuit QuickBooks | reports, invoices, bills, payroll data | Yes: categorize, match and post transactions, reconcile. Payroll writes are not in the new plugin's skill list | Sends invoices and records payments (per the plugin's connector description) | Skills ask for confirmation; no vendor-side approval described | Read-only skills freely; approve each write |
| Xero | accounts, reports, bank lines, payroll (NZ/UK) | Yes: invoices, bank transactions, manual journals, contacts, items; payment records | Records payments in the ledger; no bank transfer described | OAuth scopes only | Request `.read` scopes only |
| Square | whole API | Yes: catalog, customers, bookings, team, inventory, invoices | Yes: API includes payments and refunds | Local server `DISALLOW_WRITES=true`, though two customer-group calls slip past it; hosted server by OAuth scopes | Read-only until a specific write job needs more |
| Stripe | charges, payouts, disputes, subscriptions, analytics | Yes: customers, prices, coupons, invoices, subscriptions | Yes: refunds; Treasury send and transfer | Stripe-enforced human confirmation in the Dashboard for refunds and money movement; agent keys with limited permissions | Read-only permissions; approve in Dashboard |
| PayPal | transactions, invoices, disputes | Yes: invoices, products, subscriptions | Yes: refunds, pay order, accept dispute claim | None described beyond client approval; sandbox default locally | Enable invoice and reporting tools only |
| Gusto | staff, time, payroll, reports | Yes: time records, payroll inputs, company members | Yes: `run_payroll` submits payroll | OAuth scopes; vendor says confirm every call and use in isolation | Read and stage; submit payroll yourself |
| Wingspan | contractors, payables | Drafts only | No: "paying stays in the Wingspan app" | Preview-then-apply with request IDs | Safe by design |
| LegalZoom | plan entitlements, attorney availability | Books a consultation | No payments described in what I read | Skill stops on any tool failure | Low risk |
| n8n templates | — | Yes: post sales receipts, purchases and bills automatically | No | None | Add an approval step before use |

Read-only by nature: every non-connector skill in this folder. The SB skills add their own rule on top of whatever connector they use: nothing is entered, sent or paid without an explicit yes, and payroll is never submitted by the skill. That rule lives in the skill text, so it binds only when the agent is working through the skill; the connector's tools remain callable directly. Keep per-tool approval switched on in the client. General AI risk guidance: `../../04-ai/risks-and-compliance/_overview.md`.

## Which to choose for which job

The OneWave, OwnerRx, alirezarezvani and n8n picks are community work, and we did not run or fully read their scripts. Before using one, have someone technical read its instructions and any scripts, and install that exact version. Remove account numbers and client names from any file you give it.

| Grooming job | Best pick | Runner-up | Why |
|---|---|---|---|
| Weekly bookkeeping check (sales, fees, payouts, tips) | Square MCP read-only (or your processor's connector) | QuickBooks `create-reports` | The POS is where grooming revenue detail lives |
| Monthly close with connectors | SB `month-end-prep` | Intuit `reconcile` for QuickBooks-only owners | Net-payout matching, flags, owner narrative, packet |
| Monthly close from bank exports, no connectors | OneWave `bookkeeping-close` | SB `month-end-prep` CSV path | Strictest reconciliation rules; handles batched deposits |
| "Can I afford this hire or dryer?" | SB `cash-flow-snapshot` | xlsx skill with your own model | Forecast with stated opening balance and named risks. It counts only money already owed to you, so supply your expected weekly takings |
| Commission, hourly floor and tip calculation | xlsx skill with your rules | SB `payroll-prep` for hourly staff only | No skill encodes commission pay; a formula workbook does |
| Payroll checks before submitting | SB `payroll-prep` | Gusto MCP read-only questions | Anomaly checks and one-by-one flag review |
| Quarterly estimated tax and 1099 list | SB `tax-season-organizer` | none | Only skill found; US federal only. Tell it the 1099 threshold is $2,000 for 2026 payments; its text still says $600 |
| Sales tax on retail versus services | none | — | No skill found; rules are state-dependent, ask your accountant |
| Supplier bills and receipts | SB `ap-processor` | n8n template with an approval step added | Deduplication and two approvals |
| Overdue invoices to a rescue or boarding partner | SB [invoice-chase](cluster--anthropic-small-business-invoice-chase-and-grants.md) | QuickBooks' own reminders | Excludes possibly paid invoices, one email per customer; rarely needed when clients pay at pickup |
| Deciding whether a grant or shelter contract is worth an application | SB [grant-rfp-writer](cluster--anthropic-small-business-invoice-chase-and-grants.md) | none | Forces a go or no-go before any drafting; written for nonprofits and government bidders |
| Retail shelf reorder | SB `inventory-planner` | xlsx skill | Velocity, stockout dates, dead stock |
| Hiring a groomer or bather | SB `job-post-builder` then `hiring-screener` | HR plugin `interview-prep` | Checkable requirements, fair screening, replies to all |
| Employee handbook | OneWave `employee-handbook-builder` | docx skill from scratch | Interviews the owner, flags state checks |
| SOPs for the grooming floor | OwnerRx `sop-creator` | Anthropic `process-doc` | Plain language, one action per step, no invented steps |
| No-show and deposit policy, service agreement, matted-coat release | docx skill plus this graph's policy files, then attorney review (LegalZoom plugin or local counsel) | legal plugin `compliance-check` for a list of questions | No drafting skill exists; enforceability is state law |
| Lease or software contract before signing | SB `contract-review` | LegalZoom `/review-contract` with attorney handoff | Owner-language risks and redline |
| Paying contract groomers | Wingspan (only if truly contractors) | SB `tax-season-organizer` for 1099s | Draft-only writes; classification must be settled first. For 1099s, use the $2,000 threshold for 2026 payments |
| Finding the shop's capacity bottleneck | alirezarezvani `process-mapper` | Anthropic `capacity-plan` | Value-add versus wait timing; neither models a calendar |

## Minimal back-office stacks

**Solo groomer (home-based or one van, no employees).**
- Claude with the Small Business plugin and the built-in xlsx, docx and pdf skills.
- One connector: the payment processor (Square or Stripe), read-only. Add QuickBooks or Xero read-only if a ledger exists; if not, bank and card CSV exports with `month-end-prep` or `bookkeeping-close`.
- Monthly: close the month. Quarterly: `/tax-prep` for the estimate. Yearly: packet to the accountant.
- Once: cancellation and deposit policy and service agreement drafted with docx, reviewed by an attorney.
- Skip: payroll, hiring, handbook, AP, invoice chasing, grants, Wingspan, the role plugins.

**Three-location chain (roughly 10-30 staff).**
- Small Business plugin for close, cash forecast, bills, inventory and hiring.
- Connectors: ledger (QuickBooks or Xero) with location or class tracking; the POS or processor; Gusto or QuickBooks Payroll in read-and-stage mode. All writes on per-action approval; payroll submitted by a person.
- A commission and tips workbook per pay period (xlsx), fed by POS sales by team member and location.
- `inventory-planner` per location with transfers before reorders.
- `employee-handbook-builder` once, then attorney review; `sop-creator` for each floor procedure, the same at every location; Anthropic HR `policy-lookup` over the finished handbook for managers.
- `variance-analysis` from the finance plugin for location-versus-location and month-versus-month review.
- A named bookkeeper or accountant reviewing the monthly packet. The skills prepare; a person signs off.

## What is missing

1. **Commission payroll for groomers.** No skill computes commission from POS sales by groomer, tests it against the minimum-wage floor for hours worked, allocates tips, or handles redo and refund adjustments. `payroll-prep` is hourly-only.
2. **Sales tax.** No skill separates taxable retail from grooming services (taxable in some states, not others), reconciles tax collected against tax owed, or prepares a state filing.
3. **Client-facing policy and waiver drafting.** No skill drafts a grooming service agreement, cancellation and deposit policy, matted-coat release, senior-pet or medical release, or vaccination policy with state-check flags in the way `employee-handbook-builder` does for handbooks. The one "waiver" skill found was an empty template.
4. **Grooming chart of accounts and P&L.** No skill knows what a grooming P&L should contain or benchmarks labor, supplies, rent and retail margin against grooming norms.
5. **Appointment-book capacity.** Capacity skills model project teams or ticket queues. None reads a booking calendar to compute utilization per groomer, table or van.
6. **Grooming-software data.** No connector in this category reaches MoeGo, Gingr, DaySmart Pet or Pawfinity; bookkeeping skills see payments but not appointments, no-shows or rebooking (see [Cotlet](../pet-specific/cotlet--grooming-software-browser-mcp.md) in `pet-specific` for the one unofficial route).
7. **Staff scheduling and time clocks.** No vendor-official connector was found for Homebase, When I Work or Deputy.
8. **Working-interview kit for groomers.** Hiring skills produce office-style interview guides; none includes a scored hands-on grooming test.
9. **Mobile-van costing.** Nothing tracks fuel, maintenance, generator and route time per van to give profit per stop.
10. **Tip reporting.** No skill reconciles card tips collected with tips paid out and reported.

## How a groomer makes money with this

- Start with reading, not writing: connect the POS and ledger read-only and close one month. A first clean close is where card fees, duplicate charges and miscoded owner transfers become visible.
- Fix pay accuracy next with a commission workbook; it protects the people who generate the revenue.
- Put the cancellation policy on paper and through an attorney once. Charge a no-show fee only to a client who accepted that policy in writing beforehand, and have a person check each charge.
- Use the hiring and SOP skills the day a table goes empty; capacity is the ceiling on revenue.
- Let agents prepare and people approve anything that pays, refunds, posts or submits. The time saved by removing approval is small; one wrong payroll or refund costs more than a year of it.
