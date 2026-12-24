---
title: No-code automation basics, the shared client sheet, and what the tools cost (Dec 2026)
domain: ai
type: no-code-workflows
angle: setup-and-tools
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: cost
related: [_overview.md, missed-call-text-back.md, grooming-software-integration-access.md, troubleshooting-and-maintenance.md, ../tools-landscape/, ../cost-and-roi/, ../data-and-integrations/, ../risks-and-compliance/, ../foundations/]
sourcing: web-researched
last_updated: 2026-12-24
---

# No-code automation basics, the shared client sheet, and what the tools cost

Read this once before building any workflow in this folder. It covers the four ideas every automation uses, the one Google Sheet the workflows share, which platform to pick, and dated prices.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## The four ideas

| Idea | Plain meaning | Grooming example |
|---|---|---|
| Trigger | The event that starts the automation | A call goes unanswered; a row is added to a sheet; it is Monday 7:00 |
| Action | What the automation does next | Send a text; draft an email; add a row |
| Filter | A yes/no gate that stops the run | Only continue if the "OK to text" column says YES |
| AI step | An action that sends text (or a photo) to a language model and gets text back | Turn "Bella, doodle, full groom, dematted" into a caption |

In Zapier an automation is called a **Zap**, in Make a **scenario**, in n8n a **workflow**. The build steps in this folder use Zapier's names because it has the most ready-made connections to the apps a groomer already uses. Each workflow file notes what changes in Make or n8n.

## Which platform

| | Zapier | Make | n8n Cloud |
|---|---|---|---|
| Free tier | 100 tasks/mo, two-step Zaps only, checks for new data every 15 min | 1,000 credits/mo, 2 active scenarios, 15-min minimum interval | Free trial only |
| First paid tier | Professional: $29.99/mo billed monthly, $19.99/mo billed annually, 750 tasks | Core: $11/mo shown on the pricing page for 10,000 credits (probably the annual rate; about $16 month to month, my calculation) | Starter: EUR 20/mo billed annually, 2,500 workflow executions |
| What the unit means | 1 task = 1 successful action step. Triggers, Filter, Paths, Formatter, Delay, Looping and Digest steps do not use tasks | 1 credit = roughly 1 module run, including the trigger check | 1 execution = one whole run, any number of steps |
| Best for | Owners who want the fewest decisions | Owners comfortable with a visual canvas who want lower cost per run | Someone with a technical helper |

Sources, all checked 24 Dec 2026: [Zapier pricing](https://zapier.com/pricing), [Zapier: what is a task](https://zapier.com/blog/what-is-a-task-in-zapier/), [Make pricing](https://www.make.com/en/pricing), [n8n pricing](https://n8n.io/pricing/).

Points that change what you can build:

- **Zapier Free cannot run most of these workflows.** Multi-step Zaps, Filters, Paths, Formatter, webhooks, premium apps and AI by Zapier steps start on Professional ([Zapier pricing](https://zapier.com/pricing)). Delay steps are also paid-only and hold a run for at most 30 days ([Zapier help](https://help.zapier.com/hc/en-us/articles/8496288754829-Add-delays-to-Classic-Zaps)). Use the 14-day Professional trial (no card required, per the pricing page) to build and test everything before paying.
- **AI steps can cost more than one task.** Zapier's own explainer says an AI by Zapier step uses 1, 3 or 5 tasks depending on the model tier (Standard, Advanced, Premium) ([Zapier](https://zapier.com/blog/what-is-a-task-in-zapier/), updated 1 Dec 2026). Pick the Standard tier for captions and short texts.
- **AI by Zapier works without a separate AI account.** Its action is called **Analyze and Return Data**; the integration page says a built-in model is included and you can instead connect your own OpenAI, Anthropic or Google AI Studio account ([Zapier AI page](https://zapier.com/apps/ai/integrations), Dec 2026). A ChatGPT Plus or Claude Pro subscription is not the same thing as an API account; the **Anthropic (Claude)** Zapier app needs an API key ([Zapier](https://zapier.com/apps/anthropic-claude/integrations)).
- **Make's 2 active scenarios on Free** is enough to run exactly two of the workflows here at no cost, checking every 15 minutes.

**Recommendation:** start on Zapier Professional at 750 tasks. A one-groomer shop running the seven core workflows (the build-order table below) uses roughly 450-700 tasks a month at steady state, more in the first month while every existing client is asked for a review once (unsourced estimate; see the per-workflow math). If you outgrow 750, the 1,500-task tier is $58.50/mo billed monthly on the same pricing page. Move to Make only if the Zapier bill passes about $50/mo.

## Other tools the workflows use

| Tool | Used for | Price as of Dec 2026 | Source |
|---|---|---|---|
| Quo (formerly OpenPhone) | Business phone line, missed-call auto-reply, texting from Zaps | Starter $19/user/mo monthly or $15 annual. Auto-replies, Zapier, Make, webhooks and API on every plan. Automated SMS via API/Zapier/Make: 1 cent per segment. | [Quo pricing](https://www.quo.com/pricing) |
| Quo US carrier registration | Required before texting US numbers | $19.50 one-time plus $1.50/mo; approval 2-5 business days | [Quo support](https://support.quo.com/getting-started/carrier-registration/carrier-registration) |
| Twilio | Texting if you do not use Quo | $0.0083 per SMS segment plus carrier fee of $0.0035-$0.005; local number $1.15/mo; A2P 10DLC registration fees extra | [Twilio US SMS pricing](https://www.twilio.com/en-us/sms/pricing/us) (page dated Nov 2026) |
| Google Sheets, Forms, Gmail | Client sheet, intake forms, email | Free with a personal Google account. Google Workspace Business Starter $8.40/user/mo monthly ($7 annual); Business Standard $16.80 ($14 annual) | [Google Workspace admin help](https://support.google.com/a/answer/15400543) |
| ChatGPT Plus / Claude Pro / Google AI Pro | Manual versions and one-off drafting | About $20 / $20 / $19.99 per month | [Price table, from vendor pages](../tools-landscape/general-assistants.md) |
| Canva | Before/after templates | Free plan exists; Pro $18/mo or $144/year. The Canva Zapier app needs Canva Pro or higher | [Zapier Canva page](https://zapier.com/apps/canva/integrations), [Canva pricing](https://www.canva.com/pricing/) |
| Meta Business Suite | Scheduling Facebook and Instagram posts | Free | [Buffer guide](https://buffer.com/resources/how-to-use-meta-business-suite/) |
| Google Business Profile | Review link, review replies | Free | [Google help](https://support.google.com/business/answer/16816815?hl=en) |

Twilio's registration fees are listed separately: $4 one-time brand fee for a small sender ($44 standard), $15 campaign vetting and $1.50-10 a month ([Twilio](https://www.twilio.com/en-us/phone-numbers/a2p-10dlc)). Confirm in the Twilio Console before budgeting.

## Check your grooming software first

Reminders, review requests and rebooking nudges are often already inside your booking software at no extra cost. Building a Zap that duplicates a switch you have not turned on wastes a weekend. Before each workflow, open your software's messaging or automation settings and look for the same feature. Then read [grooming-software-integration-access.md](grooming-software-integration-access.md) to see whether your software can send data out at all, because that decides which trigger you will use.

## Build the shared sheet (20 minutes)

The workflows read from or write to one Google Sheet. Create it once.

1. Go to sheets.google.com, click **Blank spreadsheet**, name it `Salon Automation`.
2. Rename the first tab `Clients`. Put these headers in row 1, one per column:
   `Client first name | Client last name | Mobile | Email | Pet name | Breed | Coat type | Last visit date | Last service | Ticket $ | Cadence weeks | Next due date | OK to text | OK to email | Photo OK | Source | Notes`
3. In `Next due date` (column L), row 2, enter `=IF(OR(H2="",K2=""),"",H2+K2*7)` and drag down.
4. A new sheet stops at column Z and later workflows go further. Right-click the column Z header, choose **Insert 1 column right**, and repeat until the last column is `AP`. Put `Status` in `AA1`, `OK appt texts` in `AO1` and `Text block` in `AP1`. `Status` is blank or `Active` for a normal client. Any other word (`Inactive`, `Moved`, `Deceased`, or `Hold` while a complaint or injury is open) stops the marketing lists. `Text block` stays empty until you build the STOP catcher in [troubleshooting-and-maintenance.md](troubleshooting-and-maintenance.md).
5. Add two more tabs with the **+** button at bottom left: `Send queue` and `Reviews`. Each workflow file gives the headers. Do not add `Leads` or `Weekly numbers` by hand: their Google Forms create those tabs.
6. Format the `Mobile` column: select it, **Format > Number > Plain text**, so leading plus signs are kept. Store numbers as `+15551234567`.
7. Click **Share**, keep it **Restricted**, and add only people who need it. This sheet holds client data; see [../risks-and-compliance/](../risks-and-compliance/) for privacy basics.

### Fill it from an export

Most grooming software can export clients and appointments to CSV even when it has no Zapier connection. In Sheets: **File > Import > Upload**, choose the CSV, pick **Insert new sheet(s)**, then copy the columns you need into `Clients`.

If the export has one row per appointment, cut it to one row per pet inside Sheets. Do not upload it to an AI assistant: it holds names, mobiles and emails, and Sheets does the job.

1. On the imported tab, delete rows that are cancelled, no-show or in the future.
2. Click any cell, then **Data > Sort range > Advanced range sorting options**. Tick the header-row box and sort by date, **Z to A**, so the newest visit is on top.
3. **Data > Data cleanup > Remove duplicates**. Tick only the mobile and pet name columns. Sheets keeps the first row it meets, which is now the latest visit.
4. Copy the columns into `Clients`. Leave `Cadence weeks` for the formula in [rebooking-reminder.md](rebooking-reminder.md).

Spot-check ten rows against the software, including one home with two pets.

**Whenever a Zap watches a tab, do not type into it cell by cell.** The Zap can fire on a half-finished row. Build the row elsewhere, then paste it in complete.

### The two consent columns

`OK to text` and `OK to email` take only `YES` or blank. `OK to text` means the client agreed to **offers and rebooking texts**, with a separate, optional box or a written YES. Agreeing to your booking terms is not enough. Agreement to appointment texts only goes in `OK appt texts`. Wording and proof: [sms-consent-capture.md](sms-consent-capture.md). Every workflow that starts a conversation filters on one of these columns; the missed-call reply answers someone who just called you. Marketing texts in particular need prior consent under the TCPA and must honor opt-outs within 10 business days under the FCC rules as rewritten on 25 November 2026, which list seven reply words that must work (rule text and current status: [../risks-and-compliance/](../risks-and-compliance/) and [../../01-marketing/legal-compliance/rule-status-tracker.md](../../01-marketing/legal-compliance/rule-status-tracker.md)). This is not legal advice; state rules such as Florida's and Oklahoma's telemarketing laws add limits, so check locally.

## Build order for week one

| Day | Build | Time | Why first |
|---|---|---|---|
| 1 | Shared sheet + [missed-call-text-back.md](missed-call-text-back.md) | 1 hr | No Zapier needed; recovers bookings immediately |
| 2 | [review-request-and-reply.md](review-request-and-reply.md) | 1.5 hr | Compounding effect on search visibility |
| 3 | [lead-form-to-booking.md](lead-form-to-booking.md) | 1.5 hr | Speed of reply decides who gets the new client |
| 4 | [rebooking-reminder.md](rebooking-reminder.md) | 2 hr | Largest dollar value from existing clients |
| 5 | [new-client-welcome-sequence.md](new-client-welcome-sequence.md) | 1 hr | Reuses pieces from days 2-4 |
| Later | [weekly-report.md](weekly-report.md), [social-content-pipeline.md](social-content-pipeline.md) | 1-2 hr each | Useful, less urgent |

## Monthly cost of the whole stack

Solo groomer, one phone line, the seven core workflows, billed monthly:

| Item | Monthly |
|---|---|
| Zapier Professional, 750 tasks | $29.99 |
| Quo Starter, 1 user | $19.00 |
| Quo carrier registration (after $19.50 one-time) | $1.50 |
| About 300 automated text segments at 1 cent | $3.00 |
| Google account, Meta Business Suite, Google Business Profile | $0 |
| **Total** | **about $53.50** |

At a $75 average ticket (assumption), the stack pays for itself with one extra appointment a month if you groom alone, two if you pay commission.

## How a groomer makes money with this

- Build the `Salon Automation` sheet today and import a client export. Every later workflow reads from it.
- Start the Zapier 14-day Professional trial on the day you have two free hours, not before, so the trial covers building and testing.
- Fill `Cadence weeks` and `OK to text` for your top 50 clients first. Type `YES` only where you hold a written marketing opt-in; leave the rest blank and ask at the next visit. Those two columns drive the rebooking workflow, which is where most of the money is.
- Use what your grooming software already offers before paying for a second tool to do the same job. Rebooking and win-back texts go only to opted-in clients, 10am-7pm Monday to Saturday, not on legal holidays; review requests must send every client the same public link whatever they rate.
- Cap spending: leave Zapier's pay-per-task overage option off so a runaway Zap pauses instead of billing, and keep to one paid automation platform.
