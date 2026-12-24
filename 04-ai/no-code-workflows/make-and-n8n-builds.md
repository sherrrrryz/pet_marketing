---
title: Missed-call text-back and review replies rebuilt in Make and in n8n, with a cost comparison
domain: ai
type: no-code-workflows
angle: make-and-n8n-builds
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: cost
related: [setup-and-tools.md, missed-call-text-back.md, review-request-and-reply.md, troubleshooting-and-maintenance.md, groom-notes-by-voice.md, ../tools-landscape/automation-platforms.md, ../build-vs-buy/, ../cost-and-roi/cost-inventory.md, ../ai-x-marketing/ai-review-management/response-prompts-by-scenario.md, ../ai-x-marketing/ai-review-management/negative-review-handling.md, ../risks-and-compliance/ftc-reviews-and-endorsements.md, ../../01-marketing/reviews-reputation/fundamentals.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Missed-call text-back and review replies in Make and in n8n

The other files in this folder give build steps for Zapier. This file rebuilds two of them, [missed-call text-back](missed-call-text-back.md) (Level 2, with client lookup and a log) and [AI-drafted review replies](review-request-and-reply.md) (2B), in Make and in n8n, using module and node names checked against vendor documentation on 24 Dec 2026. Read the original files first for what the workflows do, the message texts, the prompts and the test plans; none of that changes.

Names were checked on documentation and integration pages, not by running the scenarios. Where a name or behavior could not be confirmed it says so. Expect to adjust field mappings.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## Should you switch at all?

| | Zapier | Make | n8n Cloud |
|---|---|---|---|
| Entry price | Professional $29.99/mo monthly, 750 tasks ([Zapier](https://zapier.com/pricing)) | Free: 1,000 credits, 2 active scenarios, 15-minute minimum interval. Core: $11/mo as displayed for what appears to be 10,000 credits; the page shows a "save" badge, so this is probably the annual-billing rate ([Make](https://www.make.com/en/pricing)) | Starter EUR 20/mo billed annually, 2,500 executions; free trial; self-hosted Community Edition is free software ([n8n](https://n8n.io/pricing/)) |
| Quo connection | Official app | Official app, included on all Quo plans ([Quo](https://support.quo.com/core-concepts/integrations/make)) | No built-in node found. Use Quo webhooks and the Quo API. Unofficial community nodes exist on npm; not recommended for client messaging |
| Google Business Profile reviews | Trigger and reply action | **Watch Reviews** and **Create/Update a Review Reply** ([Make](https://www.make.com/en/integrations/google-my-business)) | **Google Business Profile Trigger** and node ([n8n docs](https://docs.n8n.io/integrations/builtin/trigger-nodes/n8n-nodes-base.googlebusinessprofiletrigger/)) |
| AI step without your own API key | AI by Zapier, built-in model | Make AI Toolkit with Make's AI Provider, on all plans ([Make](https://apps.make.com/ai-tools)) | Bring your own OpenAI, Anthropic or Google key (whether Cloud's included AI credits cover model calls in workflows was not verified) |
| Approval step | Human in the Loop by Zapier | No approval module was verified; use the sheet pattern below | Gmail **Send and Wait for Approval** ([n8n docs](https://docs.n8n.io/integrations/builtin/app-nodes/n8n-nodes-base.gmail/message-operations/)) |
| Skill needed | Lowest | Medium | Highest: webhooks, API headers, JSON |

Both workflows fit inside **Make's free plan** (two active scenarios) if you slow the review check down, as shown below. That is the main reason for a groomer to consider Make. n8n is worth it only with a technical helper, or when you already run it.

## Make build 1: missed-call text-back with lookup and log

**Before you start:** in Quo, turn off the business-hours missed-call auto-replies, leave the after-hours ones on, and let this scenario run in open hours only (step 4), so callers do not get two texts. Add prepaid credits in Quo; texts sent through Make cost $0.01 per segment in the US and Canada and need a credit balance ([Quo](https://support.quo.com/core-concepts/integrations/make)).

1. In Quo: **Settings > API**, generate an API key, label it `Make`. You need to be a workspace Owner or Admin.
2. In Make: **Scenarios > Create a new scenario**.
3. **Module 1 (trigger):** search **Quo**, choose **Watch new calls and recordings**. Create the connection with the API key and pick your phone number. Quo describes this trigger as firing on completed or ringing calls.
4. **Filter on the line after module 1:** click the line, **Set up a filter**. Condition 1: the call's status or event type equals completed. Condition 2: the answered-at field **Does not exist**. Condition 3: the call's hour and weekday fall in your open hours. Condition 4: the call's direction is incoming; without it, people you rang who did not pick up get the text too. Run the module once with a real missed call and look at the output bundle to find the exact field names; they were not confirmed for this file.
5. **Module 2:** **Google Sheets**, **Search Rows**. Spreadsheet `Salon Automation`, sheet `Clients`, filter `Mobile` **Equal to** the caller's number from module 1, maximum 1 result. In the module's settings, allow the scenario to continue when nothing is found (otherwise a new caller produces no bundle and the flow stops; if so, use the two-route layout in the next step with a fallback route).
6. **Router:** right-click the last module, **Add a router**. Route A filter: `Client first name` **Exists**. Add a third route that ends with no text for rows where `Text block` contains `STOP`, and exclude those rows from Route A; call them back instead. Route B: set as the **fallback route**.
7. **Route A:** **Quo**, **Send a Text Message (SMS)**. To = caller's number. Content = the known-client text from the Zapier file, mapping first name only.
8. **Route B:** **Quo**, **Send a Text Message (SMS)** with Text A (new caller).
9. **End of each route:** **Google Sheets**, **Add a Row** to `Missed calls`: date, number, known client yes/no, names.
10. Set the scenario schedule to **Immediately** (the Quo trigger is an instant, webhook-based one) and switch the scenario **on**.

Module names: Quo's per the [Quo Make page](https://support.quo.com/core-concepts/integrations/make); Google Sheets per [Make's Sheets pages](https://www.make.com/en/integrations/google-sheets) (Watch New Rows, Add a Row, Search Rows and Update a Row were confirmed across Make's listing and docs; Make's own tutorials sometimes call the trigger "Watch Rows"). The Router and filters are standard Make tools (model knowledge).

**Credits.** Make bills roughly one credit per module run, including the trigger ([setup-and-tools.md](setup-and-tools.md)). Because the trigger fires on ringing and on completed, expect about 2 credits per answered call, and about 5 per missed call (2 trigger events + search + text + row). At 160 inbound calls a month with 40 missed: 120 x 2 + 40 x 5 = about 440 credits. Filters and the Router do not consume credits (model knowledge; confirm in the scenario's history).

## Make build 2: AI-drafted review replies with approval in a sheet

Make had no approval step that could be verified for this file, so approval happens in a sheet: scenario A drafts into a row, you type `YES`, scenario B posts.

Add a tab `Review replies` with headers: `Review ID | Date | Reviewer | Stars | Review text | Draft reply | Approved | Posted on`.

**Scenario A: draft**

1. **Trigger:** **Google Business Profile**, **Watch Reviews**. Connect the Google account that manages the profile; pick the location.
2. **Schedule:** click the clock on the trigger and set **every 6 hours** (or twice a day). This matters: a polling trigger uses a credit each time it checks, found or not (model knowledge; consistent with Make's credit description). Every 15 minutes is about 2,900 checks a month, nearly three times the free allowance. Every 6 hours is about 120.
3. **Module 2:** **Make AI Toolkit**, **Simple Text Prompt**. Provider: Make's AI Provider (available on all plans; credits depend on tokens and model; the Free plan has a weekly cap of 200,000 input tokens, per [Make](https://apps.make.com/ai-tools)). Prompt: the review-reply prompt from [review-request-and-reply.md](review-request-and-reply.md), mapping reviewer name, star rating and comment. On Core or above you can connect your own OpenAI or Anthropic key instead, at 1 credit per run plus the provider's fee.
4. **Module 3:** **Google Sheets**, **Add a Row** to `Review replies` with the review ID, date, reviewer, stars, text and the AI output.
5. **Module 4 (optional):** **Gmail**, send yourself an email with the review and the draft. The Gmail app's visible module list shows **Watch emails** and **Create a draft email**; a send module is expected but its exact name was not visible on [Make's Gmail page](https://www.make.com/en/integrations/google-email).
6. Switch **on**.

**Your part:** open the sheet (or the email), edit the draft in the cell if needed, type `YES` in `Approved`. For 1-3 star reviews do not approve; phone the client first ([negative review handling](../ai-x-marketing/ai-review-management/negative-review-handling.md)).

**Scenario B: post approved replies**

1. **Trigger:** **Google Sheets**, **Search Rows** on `Review replies` with filter `Approved` **Equal to** `YES` and `Posted on` **Does not exist**, run on a schedule of **every 6 hours**. (A scheduled scenario can start with a search module.)
2. **Module 2:** **Google Business Profile**, **Create/Update a Review Reply**: location, review ID from the row, reply text from `Draft reply`. Make describes this module as creating a reply or updating an existing one.
3. **Module 3:** **Google Sheets**, **Update a Row**: write the current date in `Posted on`.
4. Switch **on**.

**Credits.** Scenario A: about 120 checks + 15 reviews x (AI, variable, plus row plus email, about 3-5) = about 180-200. Scenario B: about 120 checks + 15 x 2 = 150. Together with build 1 that is three scenarios, one more than the Free plan's two active scenarios. Either pay for Core, or on Free run build 1 as Quo's native auto-reply (Level 1 in the original file, no automation platform) and keep scenarios A and B.

## n8n build 1: missed-call text-back with lookup and log

n8n has no built-in Quo node in its documentation. The build uses a Quo webhook in and the Quo API out.

1. **Webhook node** ([docs](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.webhook/)): add a **Webhook** trigger, **HTTP Method** `POST`. Copy the **Production URL**.
2. In Quo: **Settings > Webhooks > Create webhook**. Paste the URL, select the call-completed event (`call.completed` in the API's event list), choose your phone number, add a label, save. Open the webhook and use **Send test request**, then check its **Events log** ([Quo webhooks guide](https://support.quo.com/core-concepts/integrations/webhooks); event names per the [Quo API reference](https://www.quo.com/docs/2026-03-30/webhooks-event-payloads)).
3. **If node:** continue only when the call was inbound, the answered-at value is empty, and the time is inside your open hours. Use **Listen for Test Event** on the Webhook node, make a real missed call, and read the payload to find the exact field paths; they were not confirmed for this file.
4. **Google Sheets node**, resource **Sheet Within Document**, operation **Get Row(s)**: document `Salon Automation`, sheet `Clients`, filter column `Mobile` = the caller's number. In the node's settings turn on **Always Output Data** so a new caller still continues (setting name from model knowledge).
5. **If node:** stop if `Text block` contains `STOP` (call them back instead). Then a second **If node:** `Client first name` is not empty.
6. **HTTP Request node** on each branch (one with the known-client text, one with Text A):
   - Method `POST`, URL `https://api.quo.com/messages`
   - Headers: `Authorization` = your Quo API key with no "Bearer" prefix; `Quo-Api-Version` = `2026-03-30`; `Content-Type` = `application/json`
   - JSON body: `content` (the text), `from` (your Quo phone number ID, which starts with `PN`), `to` (an array with the caller's number in `+1XXXXXXXXXX` form)
   - Per the [Quo API reference](https://www.quo.com/docs/2026-03-30/messages/send-a-message). The same page says sending needs an approved carrier registration and prepaid credits; a 402 response means no credits.
7. **Google Sheets node**, operation **Append Row**, sheet `Missed calls`.
8. Save and **publish** (activate) the workflow so the production URL is live.

Store the API key in an n8n credential (Header Auth), not typed into the node. Google Sheets operation names per the [n8n docs](https://docs.n8n.io/integrations/builtin/app-nodes/n8n-nodes-base.googlesheets/).

**Executions.** One per webhook call, answered or not: about 160 a month in the example, well inside Starter's 2,500.

## n8n build 2: AI-drafted review replies with email approval

1. **Google Business Profile Trigger**, event **Review Added**. Connect Google credentials; pick account and location.
2. **If node:** route 1-3 star reviews to a plain **Gmail > Message > Send** to yourself and stop. Google's API returns the rating as a word (`ONE` to `FIVE`) in many tools (model knowledge); look at a test item and write the condition to match what you see.
3. **Basic LLM Chain** ([docs](https://docs.n8n.io/integrations/builtin/cluster-nodes/root-nodes/n8n-nodes-langchain.chainllm/)) with a chat-model sub-node attached (for example **OpenAI Chat Model** or **Anthropic Chat Model**, using your own API key; sub-node names from model knowledge). Prompt: the review-reply prompt from the Zapier file with the reviewer name, rating and comment mapped in.
4. **Gmail node**, resource **Message**, operation **Send and Wait for Approval**. To: yourself. Message: the review and the draft. **Type of Approval**: **Approve and Disapprove**. The workflow pauses until you press a button in the email.
5. **If node:** approved is true.
6. **Google Business Profile node**, resource **Review**, operation **Reply**: the review from step 1, reply text from step 3 ([docs](https://docs.n8n.io/integrations/builtin/app-nodes/n8n-nodes-base.googlebusinessprofile/)).
7. Publish.

Limits to know: this approval is approve-or-decline; you cannot edit the draft in the email. To change the wording, decline and reply by hand in Google Business Profile. n8n's forum has reports of the approve button not resuming a workflow in some set-ups ([community thread](https://community.n8n.io/t/gmail-send-and-wait-for-response-node-fails-to-wait-for-response/276522)), so test it ten times before relying on it.

## Cost comparison at grooming volume

Solo or small salon: 160 inbound calls a month, 40 missed, 15 new Google reviews. Unit counts are estimates from the rules above.

| | Zapier | Make | n8n Cloud | n8n self-hosted |
|---|---|---|---|---|
| Missed-call workflow | 40 x 3 = 120 tasks | about 440 credits | about 160 executions | same |
| Review-reply workflow | 15 x 2-4 = 30-60 tasks | about 330-350 credits | 15 executions (assuming empty polls are not counted; not verified) | same |
| Platform plan needed | Professional, 750 tasks | Free covers the credits but allows 2 active scenarios; Core for all three | Starter | Free software |
| Platform cost per month | $29.99 | $0, or about $11 | EUR 20 (annual billing) | $0 plus a server, about $5-$10 (unsourced estimate) and your helper's time |
| AI cost | Included in tasks at the standard tier | Make AI Provider credits, small at 15 reviews | Your API key: cents a month at this volume (unsourced estimate) | same |
| Quo texts | 1 cent per segment | 1 cent per segment | 1 cent per segment via API ([Quo pricing](https://www.quo.com/pricing)) | same |
| Set-up time for a first-timer (unsourced estimate) | 1.5 hours | 3 hours | 5+ hours | a weekend |

At these volumes the difference is $20-$30 a month. Zapier's set-up is about 1.5 hours shorter; that is worth paying for only if you would groom a dog in that time. Make starts to win clearly when a workflow has many steps per run and high volume, such as the [groom-notes workflow](groom-notes-by-voice.md) at 400 dogs a month (about 1,600 Zapier tasks against about 2,000 Make credits, which is still inside a $11 plan), or when you want all of this folder's workflows running on one $11 to $16 plan.

## What changes for the other workflows

| Zapier piece | Make | n8n |
|---|---|---|
| New Spreadsheet Row trigger | **Watch New Rows** (stops at a blank row, per Make's docs summary) | Google Sheets Trigger, or **Schedule Trigger** + **Get Row(s)** |
| Lookup Spreadsheet Row | **Search Rows** | **Get Row(s)** with a filter |
| Update Spreadsheet Row | **Update a Row** (needs the row number from the search) | **Update Row** or **Append or Update Row** |
| Schedule by Zapier | The scenario's own schedule | **Schedule Trigger** (Seconds to Months, or Custom Cron; uses the workflow's timezone, per [n8n docs](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.scheduletrigger/)) |
| Looping by Zapier | Not needed: a search that returns many rows runs the following modules once per row | Not needed: nodes run once per item |
| Paths | **Router** | **If** / **Switch** |
| Delay (up to a month) | No long delay; use a scheduled scenario that checks dates in the sheet | **Wait** node (model knowledge) |
| AI by Zapier | **Make AI Toolkit > Simple Text Prompt**, also Categorize text, Extract information from text | **Basic LLM Chain** + chat model |
| Gmail Create Draft Reply | **Create a draft email** | Gmail **Draft > Create** |

## Failure points specific to these platforms

| What goes wrong | Why | Fix |
|---|---|---|
| Make credits gone by mid-month | Polling trigger left at 15 minutes | Set review checks to every 6 hours |
| Make scenario switched itself off | Repeated errors deactivate a scenario (model knowledge) | Turn on email notifications for errors; check weekly |
| New callers get no text in Make | Search returned no bundle, flow stopped | Use the fallback route or the continue-on-empty setting |
| n8n webhook works in test, not live | Test URL registered with Quo, or workflow not published | Give Quo the Production URL; publish |
| n8n texts fail with 400 or 402 | Carrier registration not approved, or no Quo credits | Check Quo **Settings > Trust** and credit balance |
| n8n texts fail with 403 or 429 | Daily 10DLC cap or new-conversation limit reached ([Quo API](https://www.quo.com/docs/2026-03-30/messages/send-a-message)) | Smaller batches |
| Review reply posted with a typo | Approved without reading | Same rule on every platform: read every word before `YES` |
| Self-hosted n8n down for a week unnoticed | Nobody watching the server | Do not self-host client-facing automations without someone responsible for it |

## How a groomer makes money with this

- If you have not started, stay with Zapier or with Quo's native auto-reply. The money is in the recovered calls and answered reviews, not in the platform.
- If the $30 a month matters, build the two review scenarios on Make's free plan and use Quo's built-in missed-call auto-reply. Total platform cost: $0.
- Slow every polling trigger down to what the job needs. Reviews do not need a check every 15 minutes; twice a day is enough to reply within 24 hours, as long as Google's own new-review emails reach your phone, because a review about a hurt pet needs a call at once.
- Choose n8n only when someone technical will own it, typically a multi-location group that wants per-execution pricing and its data on its own server ([build vs buy](../build-vs-buy/)).
- Whatever the platform, keep the two rules from the original files: no promotion in the missed-call text, and no review reply posted without a person reading it. The reply must not offer anything in exchange for changing a review ([FTC rules](../risks-and-compliance/ftc-reviews-and-endorsements.md)).
