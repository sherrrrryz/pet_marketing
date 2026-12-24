---
title: Tools and vendors for client prediction (as of Dec 2026)
domain: ai
type: predictive-analytics-and-churn
angle: tools-and-vendors
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [_overview.md, spreadsheet-and-llm-methods.md, when-data-is-too-small.md, prompts-and-templates.md, ../../tools-landscape/general-assistants.md, ../../tools-landscape/grooming-software.md, ../../ai-x-pet-grooming/grooming-software-ai-features/vendor-by-vendor-feature-matrix.md, ../ai-crm-and-marketing-automation/all-in-one-smb-crms.md, ../../build-vs-buy/, ../../ai-x-pet-marketing/ai-rebooking-and-winback/tools-and-vendors.md, ../../../02-pet-grooming/software-booking-systems/, ../../../01-marketing/marketing-automation-crm/, ../../../03-pet-marketing/reminders-email-sms-winback/tools-and-vendors.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Tools and vendors for client prediction

This file covers only what each tool does for prediction: lapse flags, value estimates, forecasts. Grooming-software feature truth is in [grooming-software-ai-features](../../ai-x-pet-grooming/grooming-software-ai-features/vendor-by-vendor-feature-matrix.md); all other prices and plans in [tools-landscape](../../tools-landscape/_overview.md). Everything here is as of Dec 2026 from search results; where I could not confirm something it says so.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## The honest ranking for a single shop

| Rank | Option | Monthly cost | What you get | What you do not get |
|---|---|---|---|---|
| 1 | The overdue / lapsed list already in your grooming software | $0 extra | A daily list, in MoeGo keyed to each client's grooming frequency | Dollar ranking, backtest, forecast |
| 2 | A spreadsheet ([the workbook](spreadsheet-and-llm-methods.md)) | $0 | Everything in this folder | Automation |
| 3 | A general AI assistant to build and refresh the workbook | about $20 | Speed; cleaning; drafts; a second opinion | It does not run by itself |
| 4 | Spreadsheet-embedded AI | included in some plans | Formula writing in place, row-by-row text classification | — |
| 5 | CRM or marketing platform with "predictive" features | $50-500+ | Automated journeys triggered by a score | Usually needs more data than you have; rarely aware of grooming cycles |
| 6 | Enterprise retention AI | quote | Fitted models, reasons, suggested actions | Not built for grooming; justified at multi-location scale only |

For a business under about 1,000 clients, options 1-3 capture nearly all the value (unsourced estimate; reasoning in [when-data-is-too-small.md](when-data-is-too-small.md)).

## 1. Grooming and booking software

| Product | Prediction-relevant feature found in search | Notes |
|---|---|---|
| MoeGo | A "Lapsed clients" view under Rebook reminders. A client becomes lapsed once they pass their grooming frequency without booking; the expected date comes from the client's grooming frequency (one setting per client, not per pet, 4 weeks by default) and last completed appointment. An "upcoming" view lists clients due to rebook in the next 30 days. The help center says automatic rebook reminders are not sent to clients already in the lapsed list; you resend manually ([MoeGo help](https://help.moego.pet/en/articles/11403266-communication-rebook-reminders); [MoeGo wiki](https://wiki.moego.pet/rebook-reminder)) | This is close to the own-cycle clock from this folder, built in. It depends on the grooming-frequency field being set for every client; for a household with two coat types, use the shorter cycle. I found no evidence of dollar ranking or a churn probability |
| Square (Appointments + Customer Directory) | Default smart groups including Regulars and Lapsed, updating automatically; Regulars defaults to three visits in the last six months; rules are editable ([Square help](https://squareup.com/help/us/en/article/6245-manage-customer-groups-and-filters)) | A single fixed rule for all clients, not a per-pet cycle. I could not confirm the default Lapsed definition; check Actions > Edit Group in your account |
| Square (Squaremates assistant) | Answers questions about your customers; Square says it can find lapsed customers and draft a win-back campaign for you to approve ([details](../../ai-x-pet-grooming/grooming-software-ai-features/general-booking-platforms.md)) | Included for US sellers since Nov 2026. A list, not a tested prediction |
| Teddy | "Ask Teddy" finds lapsed clients (vendor claim; [feature matrix](../../ai-x-pet-grooming/grooming-software-ai-features/vendor-by-vendor-feature-matrix.md)) | Ask whether it uses each pet's own cycle |
| Gingr (now also owns PetExec), DaySmart Pet, Pawfinity, others | I did not find a documented at-risk or churn-score feature in search results | Most have a "last visit" or custom report you can export. Ask the vendor (unverified — check vendor site) |

What to do with the built-in list: fill in grooming frequency for every active client (the feature is only as good as that field), turn on rebook reminders only for clients who agreed to marketing texts and have not opted out (business name, STOP line, 10am-7pm Mon-Sat, no legal holidays; leave them off if the software cannot limit this), and use the software's list for daily work. Export monthly into the workbook for ranking and backtesting.

## 2. General AI assistants

| Assistant | Price found | Relevant capability |
|---|---|---|
| ChatGPT Plus | $20/month ([our price table, from vendor pages](../../tools-landscape/general-assistants.md); also [Notebookcheck](https://www.notebookcheck.net/What-AI-subscriptions-cost-in-2026-and-which-one-is-worth-it.1341432.0.html)) | File upload with data analysis. OpenAI's help center lists a spreadsheet limit of about 50 MB and tighter upload allowances on the free tier ([OpenAI help](https://help.openai.com/en/articles/8555545-file-uploads-faq)) |
| Claude Pro | $20/month, less on annual billing, per the same roundups | File analysis with code execution; Claude for Excel add-in available on Pro, Max, Team and Enterprise ([Anthropic help](https://support.claude.com/en/articles/12650343-use-claude-in-excel); [product page](https://claude.com/claude-for-excel)). Not supported in Excel on iPad or Android or in Excel 2016/2019 per the search summary of the docs |
| Google AI Pro (Gemini) | $19.99/month per the same roundups | Gemini in Sheets and the `=AI()` function |

These match the prices read on the vendors' own pages in [general-assistants](../../tools-landscape/general-assistants.md). Any one of the three is enough; pick the one that matches your spreadsheet (Google Sheets → Gemini; Excel → Claude or Copilot). Comparison and privacy settings: [general-assistants](../../tools-landscape/general-assistants.md).

## 3. Spreadsheet-embedded AI

| Tool | Availability found | Use here |
|---|---|---|
| Google Sheets `=AI()` / `=Gemini()` | Business Standard and Plus, Enterprise Standard and Plus, and Google AI Pro and Ultra, per a Sept 2025 Workspace update ([Google Workspace Updates](https://workspaceupdates.googleblog.com/2025/09/ai-function-google-sheets-new-languages.html)). It cannot read the whole sheet, only the cells you pass, and has generation limits ([Google help](https://support.google.com/docs/answer/15877199?hl=en)) | Classify groomer notes into a `trouble_flag`; map breed to coat group; draft a message per row |
| Excel `FORECAST.ETS` | Excel desktop; not in Excel for the web, iOS or Android ([Microsoft support](https://support.microsoft.com/en-us/excel/forecast-ets-function)) | Seasonal weekly forecast: [demand-forecasting.md](demand-forecasting.md) |
| ForecastSheets add-on for Google Sheets | Listed in the Workspace Marketplace as a Holt-Winters forecasting add-on ([listing](https://workspace.google.com/marketplace/app/forecastsheets/917435902005)) | Seasonal forecast in Sheets. Price, permissions and data handling unverified; an add-on gets access to your sheet, so read the permission screen |
| Microsoft Copilot in Excel | Copilot Business add-on $18/user a month paid yearly (promo until Dec 31, 2026, list $21), or bundled with Microsoft 365 ([price table](../../tools-landscape/general-assistants.md)) | Same jobs as Claude for Excel |

Use row-by-row AI functions for text, never for math. `=AI("sum these")` is the wrong tool when `=SUM()` exists.

## 4. CRM and marketing platforms with predictive features

| Platform | What it predicts | Fit for a groomer |
|---|---|---|
| Klaviyo | Predicted CLV, churn risk, expected next order date. Requires 500+ customers with orders, 180+ days of history, orders in the last 30 days, and some customers with 3+ orders ([Klaviyo help](https://help.klaviyo.com/hc/en-us/articles/360020919731)) | Built for e-commerce order events. Usable only if appointments are synced in as orders, which is custom work. A 620-client salon clears the bar; a solo groomer does not |
| All-in-one SMB CRMs (GoHighLevel, HubSpot, Keap, Podium, Birdeye) | Mostly lead scoring and rule-based triggers; I did not verify any churn-probability feature for appointment businesses | Covered in [all-in-one-smb-crms](../ai-crm-and-marketing-automation/all-in-one-smb-crms.md). A "days since last appointment > X" trigger is a rule; fine, but you can set X per pet yourself |

## 5. Enterprise retention AI (for context)

Zenoti, a salon, spa and medspa platform, markets an "AI Retention Manager". According to the vendor it scores each guest against their own booking pattern, watching signals such as lengthening gaps, spend decline, service downgrades and reschedules, gives a reason and a suggested action for each flag, and activates without manual configuration in 24-48 hours ([Zenoti blog](https://www.zenoti.com/blog/ai-retention-manager-win-back-lapsed-salon-clients); [product page](https://zenoti.com/ai-workforce/ai-retention-manager)). The same vendor cites research that targeted reactivation brings back 15-30% of lapsed salon clients. These are vendor claims with no independent review that I found, and Zenoti is not a grooming system.

Why mention it: it shows where grooming software is likely to go, and its signal list is a good checklist for your own score. Every signal on it can be computed from the `Visits` tab.

## Build versus buy in one table

| Situation | Choice |
|---|---|
| Under 400 clients | Software's overdue list + monthly eyeball. Maybe the workbook |
| 400-1,500 clients, one location | Workbook + $20 assistant. Buy nothing else for prediction |
| Multi-location, 1,500+ clients | Workbook per location first; then ask your software vendor for per-location retention reporting; consider a BI tool or a part-time analyst before any "AI" product |
| A vendor pitches predictive churn | Send the questions from prompt 8 in [prompts-and-templates.md](prompts-and-templates.md) and require a backtest on your export |

Wider framework: [build-vs-buy](../../build-vs-buy/).

## Demo questions

1. What is the minimum number of clients and months of history for the prediction to switch on?
2. Is the lapse rule per pet (own cycle) or one threshold for everyone?
3. Can I export the score and the fields behind it?
4. Can I see last year's scores against who actually came back?
5. Does the list rank by client value or only by days overdue?
6. Do automated messages stop when a client is flagged lapsed, and can I change that?
7. What does it cost at my message volume, including SMS fees?

## How a groomer makes money with this

1. Today: find the overdue or lapsed view in the software you already pay for and set the grooming frequency for every active client. That is the cheapest prediction upgrade available.
2. Spend at most about $20 a month on prediction (one assistant) until you pass roughly 1,000 clients.
3. Use embedded AI functions to turn free-text notes into flags (names, phones and addresses removed first), which improves the score with data you already have.
4. Treat any predictive feature that cannot show a backtest as an overdue report and pay accordingly.
5. At multi-location scale, standardize the export and the workbook across locations before shopping for a platform; the comparison between locations is where the money is ([revenue-impact.md](revenue-impact.md)).
