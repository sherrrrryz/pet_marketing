---
title: n8n templates that draft or post Google review replies and send review requests
domain: skills
type: reviews-referrals-and-reputation
angle: cluster--n8n-google-review-automation-templates
skill_name: n8n workflow templates 19885, 20580, 18425
publisher: n8n community creators (Rahul Joshi; AI Automation Playbook; Daniel Shashko)
source_url: https://n8n.io/workflows/20580
kind: agent-template
runs_on: [n8n]
requires: [n8n instance, Google Business Profile credential, OpenAI API key, Google Sheets; plus Slack, Gmail, Twilio or Bright Data depending on the template]
licence: not stated
cost: templates free; n8n hosting, OpenAI usage, Twilio SMS and Bright Data billed separately
maintenance: "template pages showed 'last updated' 2 to 4 months before 2026-12-24"
verification: read-skill-text
jobs: [reviews-and-referrals]
grooming_fit: 3
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [comparison.md, cluster--zapier-make-review-reply-templates.md, cluster--google-business-profile-mcp-servers.md, ../../01-marketing/reviews-reputation/review-request-system.md, ../../03-pet-marketing/reviews-and-reputation/review-request-system.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# n8n review automation templates (cluster)

## What it is

Three free workflow templates from n8n's public library, the nearest non-Claude equivalent to a review skill plus a connector. Each was checked by reading the full workflow definition from n8n's public template API; none was imported or run. A paid template (20037) and a digest-only template (14896) appeared in search results and were not opened.

| Template | Reads reviews | Drafts | Posts replies | Sends review requests | Human approval |
|---|---|---|---|---|---|
| [19885: reply to Google reviews and weekly insights](https://n8n.io/workflows/19885-reply-to-google-reviews-and-send-weekly-insights-with-openai-and-slack/) (Rahul Joshi) | Hourly | OpenAI | **Yes** | No | Reviews with 4 or 5 stars and no tagged complaint post automatically; all others wait in Slack |
| [20580: request and reply to Google reviews](https://n8n.io/workflows/20580) (AI Automation Playbook) | Every 6 hours | OpenAI, 2 to 3 sentences | **Not as shipped**: the posting step points at a placeholder address | **Yes**, Twilio SMS | Every reply; owner marks a sheet row Approved |
| [18425: draft replies with competitor benchmark](https://n8n.io/workflows/18425) (Daniel Shashko) | Daily at 09:00 | OpenAI, with theme and escalation flag | Only if `auto_reply` is turned on; ships off | No | Default: everything held |

## What it does

- **19885** polls for new reviews, skips answered ones, has OpenAI draft a reply and tag sentiment, root cause and any staff name, logs to Google Sheets, posts positive replies itself, sends the rest to Slack for approve or decline, and emails a Monday summary of "stars lost" by fixable cause.
- **20580** is designed to cover **both halves**: text the Google review link after completed jobs with one reminder on day five, and draft replies that post once the owner approves a sheet row. **The workflow itself is unfinished:**
  - The posting step has a placeholder URL, no authentication and the wrong request type for Google's reply call.
  - No review ID is stored with the draft, and an approved row is never marked done, so it would be sent again every day.
  - The 90-day "already asked" check relies on a column nothing writes to.
  - It reads the whole Jobs sheet, with no visible filter for today or for completed work.
  - "Review received" is never set, so every customer gets the reminder.
- **18425** adds a competitor benchmark: when unanswered reviews exist it pulls local competitor listings through Bright Data and gives the model that context, then posts a Slack digest and logs drafts to a sheet.

## Trigger conditions

Schedules (hourly, six-hourly, daily), not conversation.

## Inputs and outputs

Inputs: credentials, a business name and review link, a Jobs sheet (20580), prompt placeholders for business name and contact. Outputs: posted replies, Slack or email approval messages, a sheet log, a weekly insight email (19885).

## Tools and connectors required

n8n's Google Business Profile credential is the write path to Google. For 20580 the reply step has to be replaced, ideally with n8n's own Google Business Profile node. A self-hosted credential implies the owner's own Google Cloud project and Google's API approval (see [the GBP server cluster](cluster--google-business-profile-mcp-servers.md) for that gate). Twilio needs a registered number for US business texting.

## Method it encodes

The method is whatever is in each template's prompt, which the pages summarize in a line. What can be judged is the control design:

- 20580 asks every customer with a mobile number, which is right, but its text is worded for people who had a great experience, a soft form of review gating; reword it. It has no consent check and no opt-out line.
- 19885 uses n8n's native Google reply step, and anything the model cannot classify is held. Its auto-post rule still relies on a model correctly tagging "no complaint". A five-star review that says "great cut, though she came home with a small nick" would be a bad one to answer automatically.
- 18425 also uses the native reply step, with automatic replies off. It holds any low-star review, any draft that is missing or too long, and anything the model flags for escalation.

No template mentions Google's review policies or the FTC rule.

## Quality and depth

Uneven. 19885 and 18425 are usable scaffolding; 20580 is a sketch that needs rebuilding. Views are low (121, 15 and 56). Expect to rewrite the prompts. Sheets as an approval queue is crude but transparent.

## Maintenance, licence and cost

Free to import. Running costs: n8n cloud or a self-hosted instance, OpenAI tokens, Twilio per-message fees, Bright Data for 18425.

## Fit for a grooming business

Medium: high in concept, but the one template that asks for reviews does not work as shipped. "Completed job today, text the review link, one reminder" is exactly the post-pickup ask. But most grooming software already sends a post-appointment review text, with less set-up and with consent handling. Check whether that feature routes by star rating before relying on it, since threshold routing is review gating ([vendor notes](../../01-marketing/reviews-reputation/tools-and-vendors.md)). The n8n route suits an owner with some technical comfort, software that lacks the feature, or a wish to control wording and timing exactly.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version. Before sharing an export, delete card details, addresses and anything the job does not need, and use a client number instead of names and phones where you can.

- Use 20580 as a specification, not a download: export the day's completed appointments to the Jobs sheet, text every client who agreed to texts the review link two hours after pickup, with an opt-out line, one reminder on day 5. Record STOP replies, and pause automatic texts while an injury is being handled. A salon doing 200 grooms a month that converts even 5% of asks gains about 10 reviews a month (illustrative rate, to be measured).
- Keep reply posting on approval for all star ratings; turn off 19885's auto-post branch.
- Rewrite the reply prompt with your voice, your phone number, and a rule that any mention of injury, bleeding, a vet or a shave-down is held for you.

Example instruction to an agent helping set this up: "Build a review-request workflow in n8n for a grooming salon, using template 20580 only as a guide. Read only today's completed rows and write back the date each client was asked. The Jobs sheet has pet name, owner first name, mobile, groomer, checkout time and a texting-consent column. Only text rows with consent and no STOP on record. End with "Reply STOP to opt out". Message: thanks for bringing [pet] in to see [groomer], with my Google review link, no mention of stars. One reminder after 5 days. Hold every reply draft for my approval."
