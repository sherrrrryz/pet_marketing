---
title: Analytics and reporting skills — comparison
domain: skills
type: analytics-and-reporting
angle: comparison
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [_overview.md, ../_taxonomy.md, ../../01-marketing/customer-lifetime-value-unit-economics/_overview.md, ../../01-marketing/customer-lifetime-value-unit-economics/cac-and-payback.md, ../../03-pet-marketing/rebooking-and-retention/_overview.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Analytics and reporting skills: comparison

All maintenance and price observations are dated 2026-12-24. "Local fit" is the `grooming_fit` score from each file. KPI definitions are in [_overview.md](_overview.md).

## Side by side

| Skill | Publisher | Kind | Runs on | Scope | Depth | Opinionatedness | Required tools | Output | Local fit | Cost |
|---|---|---|---|---|---|---|---|---|---|---|
| [xlsx](anthropic--xlsx.md) | Anthropic | Claude skill (built-in) | Claude apps, Cowork, Claude Code | Build, clean and edit spreadsheets | Deep | High on correctness, none on metrics | Code sandbox | Spreadsheet file | 5 | Free with plan |
| [report-builder](anthropic-small-business--report-builder.md) | Anthropic (small-business) | Claude skill | Cowork, Claude Code, Claude chat | Define a recurring report once, rerun it | Medium-deep | High on definitions and checks, none on which metrics | None (CSV or XLSX) | Chat summary, XLSX with raw data, HTML page, saved definition | 5 | Free |
| [growth-pulse](anthropic-small-business--growth-pulse.md) | Anthropic (small-business) | Claude skill | Cowork, Claude Code, Claude chat | Is marketing and sales working? | Medium-deep | High (default thresholds, ranked actions) | None; optional CRM, payments, ads, mail | Chat pulse, HTML page | 4 | Free |
| [business-pulse](anthropic-small-business--business-pulse.md) | Anthropic (small-business) | Claude skill | Cowork, Claude Code, Claude chat | Cash, sales, commitments, watch list (single failed payments flagged only above $200 by default) | Medium-deep | High (one priority, never estimate) | None; optional ledger, payments, calendar | Chat pulse, HTML page | 4 | Free |
| [monday-brief, report-pack](cluster--anthropic-small-business-briefs-and-reports.md) | Anthropic (small-business) | Claude skills (chains) | Cowork, Claude Code, Claude chat | Merge the pulse with saved reports | Shallow (orchestration) | High on merging and unattended runs | None | One merged page, XLSX | 4 | Free |
| [performance-report](anthropic-marketing--performance-report.md) | Anthropic | Claude skill | Cowork, Claude Code | Marketing report writing | Medium | Medium (fixed skeleton) | None; optional Supermetrics | Markdown report | 4 | Free |
| [analyze](anthropic-data--analyze.md) | Anthropic | Claude skill | Cowork, Claude Code | Answer a data question | Shallow (router) | Low | None for files | Answer, tables, charts | 4 | Free |
| [explore-data](anthropic-data--explore-data.md) | Anthropic | Claude skill | Cowork, Claude Code | Profile a dataset | Medium-deep | Medium (thresholds) | None for files | Data profile | 4 | Free |
| [validate-data](anthropic-data--validate-data.md) | Anthropic | Claude skill | Cowork, Claude Code | QA an analysis | Medium-deep | High (sceptical) | None | Verdict and caveats | 4 | Free |
| [build-dashboard](anthropic-data--build-dashboard.md) | Anthropic | Claude skill | Cowork, Claude Code | HTML dashboard | Deep (code) | High on layout | None | One HTML file | 4 | Free |
| [create-viz, data-visualization, statistical-analysis](cluster--anthropic-data-viz-and-stats.md) | Anthropic | Claude skills | Cowork, Claude Code | Charts and statistics | Medium | Medium | Python sandbox | PNG, written reading | 3 | Free |
| [sql-queries, write-query, data-context-extractor](cluster--anthropic-data-sql-and-context.md) | Anthropic | Claude skills | Cowork, Claude Code | SQL and warehouse context | Medium | Medium | A database | SQL, a generated skill | 2 | Free |
| [metrics-review](anthropic-product-management--metrics-review.md) | Anthropic | Claude skill | Cowork, Claude Code | Business-health scorecard | Medium-deep | Medium (hierarchy) | None | Markdown review | 3 | Free |
| [attribution](coreyhaines31--attribution.md) | Corey Haines | Skill pack | Claude Code, Codex, Cursor, Gemini CLI | Which marketing caused revenue | Deep | Very high | None to interpret | Attribution readout | 4 | Free |
| [analytics](coreyhaines31--analytics.md) | Corey Haines | Skill pack | Same | Tracking plans, UTMs, metric correctness | Deep | Very high | None to plan; GA4/GTM to implement | Tracking plan, audit | 3 | Free |
| [campaign-analytics](alirezarezvani--campaign-analytics.md) | Alireza Rezvani | Skill pack with scripts | Claude Code and other agents with Python | ROI, funnel, rule-based attribution | Medium | Low-medium | Python; JSON input | Text or JSON tables | 3 | Free |
| [Digital Marketing Pro reporting](cluster--digital-marketing-pro-reporting.md) | Indranil Banerjee | Claude plugin | Claude Code, Cowork | Reports, KPI trees, client reports | Deep | High | Brand profile; Python | Structured report | 3 | Free (AGPL-3.0) |
| [google-analytics, looker-studio, utm-attribution-strategy](cluster--dgtldept-ga4-and-looker-studio.md) | Rebecca Rae Barton | Skill pack | Claude Code, Cursor | GA4 analysis, dashboard guidance, UTMs | Medium | Medium | Service-account key for GA4 | Analysis, instructions, URLs | 3 | Free |
| [Windsor.ai plugin](windsor-ai--claude-plugin.md) | Windsor.ai | Plugin plus hosted MCP | Claude Code, Cowork, MCP clients | Read (and change) ads, GBP, GA4, social, finance data; Square (read-only) | Deep on data handling | Medium | Windsor.ai account | Chat reports | 4 | Free tier; from $23/mo |
| [Google Analytics MCP](google--analytics-mcp.md) | Google | MCP server | Gemini CLI, Claude Code, MCP clients | GA4 reports | Pipe only | None | Cloud project, credentials, Python | Report rows | 3 | Free |
| [CallRail MCP](callrail--mcp.md) | CallRail; pghdma | MCP server | Claude, ChatGPT, MCP clients | Call tracking data; can also place calls and send texts | Pipe only | None | CallRail subscription | Call lists and counts | 4 | CallRail from $50/mo |
| [Clarity MCP](microsoft--clarity-mcp.md) | Microsoft | MCP server | Claude Desktop, VS Code, MCP clients | Website behaviour data | Pipe only | None | Clarity on site; Node | Metrics, recordings | 3 | Free |
| [Supermetrics, Dataslayer, Funnel, Coupler.io](cluster--marketing-data-pipes-mcp.md) | Vendors | Hosted MCP servers | Claude, ChatGPT, MCP clients | Multi-platform marketing data | Unassessed (listing only) | None | Paid vendor plan | Data rows | 2 | From EUR 17/mo to enterprise |
| [PostHog, Amplitude, Fullstory, Looker](cluster--product-analytics-plugins.md) | Vendors | Plugins plus MCP | Claude Code, Cursor, Codex, others | Product usage analytics | Deep for software teams | Varies | Vendor account and installed tracking | Numbers, charts, links | 2 | Plugin free; product paid |
| [product-tracking-skills](accoil--product-tracking-skills.md) | Accoil | Plugin | Claude Code, Codex | SaaS instrumentation | Deep | Very high | A codebase | Tracking plan files, code | 1 | Free |
| [n8n template 20271](n8n--monthly-multichannel-report-template.md) | Rahul Joshi | Agent template | n8n | Scheduled monthly PDF report | Unassessed (listing only) | Fixed pipeline | Seven credentials | PDF by email | 2 | Template free; services paid |

## How they actually differ

**Three layers, and most products sit in only one.** *Pipes* bring data in and encode no method: the Google Analytics, Clarity and CallRail servers, the four aggregators, and largely the product-analytics plugins. *Method skills* tell the agent how to think and assume data arrives somehow: performance-report, metrics-review, both Corey Haines skills, validate-data. *Owner reports* (the four small-business entries) combine method and output: they pull whatever is connected or uploaded, compute, and hand back a finished page. *Builders* produce an artifact: xlsx (a workbook), build-dashboard (an HTML file), create-viz (a chart), campaign-analytics (script output). Windsor.ai is the only third-party entry that is a pipe with real method attached; Digital Marketing Pro tries to be all three and pays for it in weight.

**Data assumption is the dividing line for groomers.** Anthropic's skills all contain an explicit "if nothing is connected, ask for a file or pasted numbers" branch. The connectors and product-analytics plugins have no such branch: no account, no output. Campaign-analytics accepts only its own JSON shapes. A groomer's data is exports, so the Anthropic file-accepting skills are the foundation whether or not anything else is added.

**Opinionatedness.** The Corey Haines skills are the most opinionated about honesty: never sum platform conversions, divide only matching closed windows, call a cause a hypothesis. Validate-data holds the same views in a neutral checklist voice. Performance-report and metrics-review are opinionated about format and silent about arithmetic. Report-builder sits between: it chooses no metrics, but it asks what a ratio's denominator is, checks for partial periods, double-counted sales and missing zero rows, and ships the raw data. The connectors hold opinions only about safety (Google's read-only default, Windsor's confirm-before-write, Dataslayer's stated read-only design).

**Remembering versus starting over.** Report-builder is the only entry whose main output is a saved report definition, so next month's numbers are computed the same way. Its schedule is only a stored preference: the plugin has no scheduler, so a run happens only if the host app's scheduled tasks trigger it.

**Overlap and near-duplicates.**

- *business-pulse* and *growth-pulse* are the finance and marketing halves of one idea; *monday-brief* and *report-pack* compute nothing and only merge them with a saved report.
- *performance-report* (Anthropic), *performance-report* (Digital Marketing Pro) and *metrics-review* produce nearly the same scorecard-plus-actions page. Anthropic's is the lightest; DMP's adds brand context and anomaly alerts; metrics-review swaps channel metrics for a North Star hierarchy. Pick one.
- *analytics* (Corey Haines) and *analytics-tracking* (Alireza Rezvani) cover the same GA4 and Tag Manager ground with the same naming rule and the same context-file convention; the Haines version carries the stronger calculation principles, the Rezvani version a generator script.
- *attribution* (Haines), the attribution analyzer inside *campaign-analytics*, the attribution primer inside Anthropic's *performance-report*, and DMP's attribution skills all list the same five or six rule-based models. Only the Haines skill goes on to the part a groomer needs: reconciling claims against a source of truth and using self-reported source.
- *create-viz* and *data-visualization* are one skill in two files. *write-query* and *sql-queries* likewise.
- *build-dashboard* and the *looker-studio* skill answer the same wish differently: a snapshot file an agent builds in minutes versus a live dashboard a person builds by hand from instructions.
- Windsor.ai, Supermetrics, Dataslayer, Funnel and Coupler.io are substitutes. Windsor is the only one whose skills, free tier and Google Business Profile coverage were verified in this research.
- The Google Analytics MCP server and the *google-analytics* script skill reach the same API by different plumbing.

**Generic versus local.** Not one item was written for an appointment-based service business. The small-business entries are written for owner-operators and use sales-by-location examples, but their views are cash, pipeline and products, not bookings. Examples are signups, demos, MQLs, carts and feature adoption. The closest to local relevance are Windsor's Google Business Profile skill and CallRail's server, because calls and profile actions are how local demand arrives. Everything else needs the grooming KPI definitions supplied in the prompt or a reference file.

## Which to choose for which job

| Grooming job | Best pick | Runner-up | Why |
|---|---|---|---|
| Monthly or weekly KPI report for a non-technical owner | **[report-builder](anthropic-small-business--report-builder.md)** (add validate-data on the first run) | xlsx + performance-report | Saves the definitions, works from an export, checks its own totals and returns a workbook and a page; the runner-up needs the definitions repeated but writes a fuller wins-and-misses narrative |
| "Is my marketing working, and what do I do next?" | [growth-pulse](anthropic-small-business--growth-pulse.md) | attribution (Corey Haines) | Connects spend, leads, sales and reviews and ends in ranked actions; use attribution before moving a channel's budget |
| Cash, sales and the week ahead on one page | [business-pulse](anthropic-small-business--business-pulse.md), or monday-brief with a saved bookings report | metrics-review | Reads payments, ledger and calendar and names one priority |
| "Is my export even usable?" | explore-data | xlsx (cleaning) | Finds duplicate clients, messy source names and incomplete months before they corrupt a KPI |
| Ad hoc question ("which source brings clients who return?") | analyze | xlsx | Plain question over a file, with sanity checks |
| Cost per booked new client; "is this channel working?" | attribution (Corey Haines) | campaign-analytics ROI calculator | Uses the booking system as source of truth and the intake answer as tiebreaker |
| Check a number or an agency report before acting | validate-data | analytics (principles section) | Catalogue of the exact mistakes small data produces |
| Business-health scorecard with one North Star | metrics-review | Digital Marketing Pro KPI tree | Forces a hierarchy; leading versus lagging indicators |
| Google Business Profile calls, clicks, reviews in an agent | Windsor.ai plugin | Manual insights download into xlsx | Verified connector with GBP performance and reviews; free tier covers one source |
| Phone attribution and missed-call recovery | CallRail official MCP | Phone-system call log into analyze | Source per call and the missed-call list |
| Website behaviour: where visitors give up | Clarity MCP | Google Analytics MCP funnel report | Free; shows what happened on the page, not just counts |
| UTM links and a minimal tracking plan | utm-attribution-strategy (dgtldept) | analytics (Corey Haines) | Short and directly usable; Haines is fuller but SaaS-shaped |
| A dashboard to look at | build-dashboard (snapshot) | looker-studio skill (live, hand-built) | Minutes versus an hour; choose live only if you will open it weekly |
| Multi-location monthly pack | [report-pack](cluster--anthropic-small-business-briefs-and-reports.md) on a report grouped by location | Digital Marketing Pro performance-report with a profile per location; Windsor.ai for ad and profile data | Same saved definitions for every salon, far lighter than an agency plugin |
| A report that arrives without asking | A scheduled task in the Claude app running [monday-brief or report-pack](cluster--anthropic-small-business-briefs-and-reports.md) | n8n template pattern | The chains have rules for unattended runs: ask nothing, ship with gaps named. The host app must do the scheduling |

### The combination for a non-technical owner's monthly one-pager

**Anthropic small-business `report-builder`, with `data:validate-data` as a check on the first run, and optionally the Windsor.ai free plan for Google Business Profile numbers.** Nothing to install beyond Anthropic's own plugins, no API keys, no developer. Without the small-business plugin, built-in `xlsx` plus `marketing:performance-report` does the same job with the definitions kept in a note.

Before any upload, delete phone numbers, emails, addresses, card details and vet notes from the export. Connect Windsor.ai with view-only access, since it can also change ads.

1. *Once:* have the agent run `explore-data` on the appointment export and agree the KPI definitions; describe the report to `report-builder`, answer its period and denominator questions, and let it save the definition.
2. *Monthly, about 15 minutes:* upload the appointment export, the sales report and the month's ad spend. Also upload the `report-definitions.md` it saved. Say "same report as last time": `report-builder` returns the seven KPIs against last month and target, the workbook and the raw data.
3. Ask for three actions. For a fuller written page, pass the workbook to `performance-report`: headline, scorecard with status, what worked, what did not.
4. On the first run, and whenever a definition changes, `validate-data` checks windows, denominators and totals and adds caveats.
5. *Optional:* Windsor.ai supplies profile calls, direction requests, website clicks, new reviews and rating, so the only manual download left is the grooming-software export.

Add `attribution` in any month when a channel's budget is about to change. It and the other community packs here should be read by someone, scripts included, and pinned to that version before installing.

## What is missing

1. **No official connector to grooming software.** Apart from [Cotlet](../pet-specific/cotlet--grooming-software-browser-mcp.md), an unofficial tool that drives your browser session, nothing found reads MoeGo, Gingr, DaySmart Pet, PetExec, Pawfinity or similar. Every retention and ticket KPI depends on a manual export. This is the largest gap in the category.
2. **No skill knows grooming KPIs.** No skill defines rebook rate, pre-book rate at checkout, no-show rate, add-on attach rate, revenue per groomer-hour or lapsed-client count, or carries benchmarks for them. Report-builder partly fills this: the owner still writes the definitions, but only once.
3. **No local-service attribution playbook.** The best attribution skill has playbooks for B2B SaaS, e-commerce and product-led companies only. Missing: one source of truth (the appointment book), Google Business Profile calls and direction requests, Local Services Ads leads, phone calls, the intake question, and word of mouth as the usual largest channel.
4. **No official Google Business Profile insights connector.** Profile performance reaches an agent only through a paid third-party aggregator or a manual download.
5. **No export normalizer.** Each grooming system exports different columns and status words. No skill maps them to a common schema (client, pet, date, service, price, status, groomer, source) so that one KPI workbook works for any vendor.
6. **No capacity or utilization reporting skill.** Revenue per groomer-hour needs schedule hours joined to revenue; nothing does this.
7. **No small-sample guardrail aimed at owners.** The statistical-analysis skill has the rule; no report skill read applies it by default, so a solo groomer's month-to-month noise gets written up as a trend.
8. **Scheduled, owner-facing delivery is only half there.** `monday-brief` and `report-pack` define good unattended behaviour, but they rely on the host app's scheduler and can post only to Slack or Teams. Nothing delivers a one-page grooming report by text on the first of the month.
9. **No review-metrics tracker over time** (count, rating, response rate, review velocity against nearby competitors) as a reporting skill; the review-handling skills live in `reviews-referrals-and-reputation/`.
10. **Privacy handling is left to the user.** No skill tells the agent to strip client names and phone numbers from an export before embedding data in a dashboard or sending it to a connector.

## How a groomer makes money with this

Before sharing an export, delete card details, addresses and anything the job does not need, and use a client number instead of names and phones where you can.

- **Start with the free combination above.** The first report usually exposes one of three leaks: clients leaving without a next appointment, a no-show rate concentrated in a few slots, or an ad channel whose clients never return.
- **Price the leak before fixing it.** Example: 40 new clients a month, $600 of ads, intake answers show 12 came from ads. Cost per booked new client is $50, not the $15 the ad platform implies when it counts 40 "conversions". If first-year value of a new client is $500 and half of ad-sourced clients return, each $50 buys about $250 of first-year sales. That is not profit: if you keep half after groomer pay and supplies, it is about $125 against $50 of ads. Keep the channel while that gap holds, set a monthly limit, and work on the return rate (illustrative figures; method in [CAC and payback](../../01-marketing/customer-lifetime-value-unit-economics/cac-and-payback.md)).
- **Fund retention before acquisition** when rebook rate is below target; the comparison of the two levers is in [customer lifetime value and unit economics](../../01-marketing/customer-lifetime-value-unit-economics/_overview.md) and the tactics in [rebooking and retention](../../03-pet-marketing/rebooking-and-retention/_overview.md).
- **Do not buy analytics software to get analytics.** For a single location, every paid item in this folder except call tracking can be replaced by an export and fifteen minutes a month.
- **Multi-location owners** should add one connector (Windsor.ai or call tracking) only after the spreadsheet report has shown which numbers they actually use.

Example prompt for the monthly one-pager:

> Attached: this month's appointment export with contact details, card details and vet notes removed, the sales report, and my ad spend (Google $420, Meta $180). Run my saved monthly report with the same definitions as last time, then add a one-page owner summary: headline, a table of the seven KPIs with last month and target, what worked, what did not, and three actions ranked by impact and effort. Before you finish, check that every rate uses a closed period and matching numerator and denominator, and tell me which numbers are too small to trust this month.
