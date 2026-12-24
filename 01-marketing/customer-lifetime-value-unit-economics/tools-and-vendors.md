---
title: Tools and Data Sources for Unit Economics
domain: marketing
type: customer-lifetime-value-unit-economics
angle: tools-and-vendors
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [playbook.md, cohort-analysis.md, scripts-and-templates.md, ../marketing-automation-crm/booking-software-as-crm.md, ../marketing-analytics-attribution/tracking-stack-setup.md, ../marketing-analytics-attribution/kpi-dashboard.md, ../../02-pet-grooming/, ../../04-ai/]
sourcing: mixed
last_updated: 2026-12-24
---

# Tools and data sources

You need three kinds of data (visits, costs, lead sources) and one place to combine them. A spreadsheet is enough for any business up to several locations. Only prices that were checked against a vendor page are quoted; for everything else, check the vendor's current pricing page.

## 1. The calculator: a spreadsheet

**Google Sheets** (free with a Google account) or **Microsoft Excel**. Every formula in this folder (MINIFS, COUNTIFS, SUMIFS, EDATE, ROUNDUP) works in both. Sheets is easier to share with a manager or bookkeeper.

Set up one workbook with five tabs: `Inputs+Model` (paste it from [model-spreadsheet.csv.md](model-spreadsheet.csv.md)), `Visits`, `Clients`, `Cohorts` ([cohort-analysis.md](cohort-analysis.md)), `Channels` ([scripts-and-templates.md](scripts-and-templates.md)).

## 2. Visit and client data: booking software

The booking system is your source of truth for visits, clients, first-visit dates and no-shows. What matters for unit economics is not the feature list but whether you can get the data out.

Check any system for these six things:

| Need | Why |
|---|---|
| Export of appointments or sales to CSV with client ID, date, amount, staff | Cohorts, CLV, per-groomer analysis |
| Client list export with first visit, last visit, visit count | Retention, second-visit rate |
| A required, fixed-choice "source" field on new clients | CAC by channel |
| Appointment status (completed, no-show, cancelled) | Utilization and no-show cost |
| Service duration recorded | Contribution per hour |
| Per-location and per-staff filters | Chains and multi-groomer shops |

Named options groomers use (model knowledge unless a source is given; verify features and pricing yourself):

- **MoeGo:** grooming-specific. Mobile plans are listed at $49, $99 per van and $159 per van per month; "business insights" reporting appears on the $159 tier and enterprise analytics on custom plans ([MoeGo pricing](https://www.moego.pet/pricing), checked Dec 2026).
- **Square Appointments:** general booking plus payments; processing from 2.6% + 15¢ in person on the free plan ([Square](https://squareup.com/us/en/payments/our-fees)). Strong sales exports.
- **Gingr, DaySmart Pet, Pawfinity, PetLinx, Groomer.io and similar:** pet-specific systems. Ask each for a sample export before committing.

Vendor comparison for the trade belongs in [`../../02-pet-grooming/`](../../02-pet-grooming/); CRM use of these systems in [../marketing-automation-crm/booking-software-as-crm.md](../marketing-automation-crm/booking-software-as-crm.md).

Built-in "retention" or "client value" dashboards are useful but check the definition. Many report revenue per client (not contribution) and count a client as retained on any return visit. Recreate the number once from the raw export so you know what it means.

## 3. Cost data: accounting and payments

- **Accounting software** (QuickBooks Online, Xero, Wave) or a bookkeeper's monthly profit and loss statement. Ask for the chart of accounts to be split so that commission wages, payroll tax on them, grooming supplies and card fees are separate lines. That one change makes contribution margin a two-minute job.
- **Payroll reports** for commission paid per groomer and per pay period.
- **Payment processor statements** for the effective card rate: total fees ÷ total card volume. Card-on-file and keyed transactions cost more than tapped ones (3.5% + 15¢ vs 2.6% + 15¢ at Square), so a deposit-by-link habit raises the effective rate slightly; it is still far cheaper than a no-show.
- **Mileage log app or the van's odometer** for cost per stop. Multiply miles by the IRS rate (76¢ from July 1, 2026, [IRS](https://www.irs.gov/tax-professionals/standard-mileage-rates); 72.5¢ before that, [IRS](https://www.irs.gov/newsroom/irs-sets-2026-business-standard-mileage-rate-at-725-cents-per-mile-up-25-cents)).

## 4. Lead and channel data

| Source | Gives you |
|---|---|
| Google Ads and Local Services Ads dashboards | Spend, leads, cost per lead |
| Meta Ads Manager | Spend, leads or messages |
| Google Business Profile performance | Calls, direction requests, website clicks (free) |
| Call tracking (CallRail and similar) | Which channel made the phone ring; missed calls |
| The source field in your booking system | Which channel the *client* came from |

Setup detail: [../marketing-analytics-attribution/tracking-stack-setup.md](../marketing-analytics-attribution/tracking-stack-setup.md). Ad platforms count leads; only your booking system counts clients. CAC needs the second.

## 5. Optional: dashboards

- **Data Studio** (free, Google; called Looker Studio until April 2026, see [analytics tools](../marketing-analytics-attribution/tools-and-vendors.md)) can chart a Google Sheet. Worth it for a chain that wants a location scorecard; unnecessary for a solo groomer.
- Dashboards do not replace the monthly 45-minute review in [playbook.md](playbook.md). A chart nobody acts on earns nothing.

## 6. AI assistance

A general AI assistant can categorize an expense export into variable and fixed, write or debug the spreadsheet formulas, and summarize a cohort table. Remove client names and phone numbers before pasting data into any tool, and check its arithmetic against the sheet. Workflows and risks: [`../../04-ai/`](../../04-ai/).

## What to buy, by business type

| Type | Minimum stack |
|---|---|
| Home-based solo | Booking app with export + spreadsheet + bank statement |
| Mobile | Mobile-focused booking app with routing + mileage log + spreadsheet |
| Salon | Booking/POS with staff-level reports + accounting software with split labor lines + spreadsheet |
| Multi-location | One booking platform across all sites with location filters + consolidated accounting by location + shared scorecard sheet or Data Studio |

## Buying checklist: questions for a software sales rep

1. Can I export every completed appointment with client ID, date, service, amount and staff to CSV, for any date range, on my plan?
2. Can I make "how did you hear about us" a required field with fixed choices?
3. Does your retention report define an active client, and can I change the window?
4. Do reports separate service revenue from tips, tax and retail?
5. Is no-show and late-cancel status reported per client and per week?
6. For multiple locations or vans: can I filter every report by location and by groomer?

## How a groomer makes money with this

- Before adding any tool, run the six-point export check on the software you already pay for. Most owners already have the data and have never exported it.
- Ask your bookkeeper this week to split commission wages, payroll tax, supplies and card fees into their own lines.
- Make the source field required today; it is free and it is the one piece of data you cannot recreate later.
- Spend on software only where it removes a real blocker (no export, no staff-level reporting). A $100-a-month upgrade pays for itself if it recovers three empty salon slots a month at $33.89 each or one or two van slots at $91.
