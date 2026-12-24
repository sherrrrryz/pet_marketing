---
title: EZ Texting MCP servers (EZ Texting, official)
domain: skills
type: email-and-sms
angle: eztexting--mcp-server
skill_name: EZ Texting MCP server
publisher: EZ Texting
source_url: https://mcp.eztexting.com
kind: mcp-server
runs_on: [claude-ai, claude-code, chatgpt, cursor, vscode, windsurf, cline, any-mcp-client]
requires: [EZ Texting account with message credits, OAuth sign-in]
licence: proprietary
cost: "no extra charge beyond a plan: Launch $25/month (500 credits), Boost $75, Scale $125, less on annual billing; plus telecom and carrier fees (vendor pricing page, 2026-12-24)"
maintenance: "official; announced 2026-08-04 (observed 2026-12-24)"
verification: read-readme
jobs: [fill-the-book, rebook-and-retain]
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [comparison.md, coreyhaines31--sms.md, brevo--mcp-server.md, twilio--twilio-developer-kit.md, ../../01-marketing/email-sms-marketing/sms-strategy.md, ../../01-marketing/legal-compliance/_overview.md, ../../03-pet-marketing/reminders-email-sms-winback/rebook-nudge-templates.md]
sourcing: mixed
last_updated: 2026-12-24
---

# EZ Texting MCP servers (EZ Texting, official)

## What it is

EZ Texting is a US small-business text-marketing service. On 2026-08-04 it [announced MCP servers](https://www.eztexting.com/press/press-releases/ez-texting-launches-ai-assistants-sms-marketing-send-texts-run-campaigns-using) that let customers run their texting from an AI assistant, with developer details at [mcp.eztexting.com](https://mcp.eztexting.com). Of the SMB texting vendors checked (Textmagic, SimpleTexting, EZ Texting, Postscript, Attentive), this was the only one whose first-party MCP server could be opened and read. It is the closest thing in this category to "an agent that can actually text a groomer's client list".

## What it does

Per the vendor's pages: send SMS and MMS to one person, a list or a group, immediately or scheduled; send broadcasts and read delivery and engagement numbers; add, update and organize contacts and groups; build SMS workflows from templates and publish them on eligible plans; create webhooks; read keywords, numbers, credits, plan and usage. Keywords are read only. Nothing here reads or writes appointments.

## Trigger conditions

None of its own; the agent calls it when asked to text customers or check results.

## Inputs and outputs

OAuth sign-in in a browser on first connection (authorization code with PKCE, no API keys). Tool results come back as data the agent summarizes.

## Tools and connectors required

Remote endpoint `https://mcp.eztexting.com/mcp` (unified), with narrower sub-servers at `/mcp/messaging`, `/mcp/contacts`, `/mcp/workflows`, `/mcp/admin` and a flat `/mcp/all`. A local bridge exists (`npx -y @eztexting/mcp-server`). The developer page counts 49 tools: 23 messaging, 11 contacts, 9 workflows, 9 admin (that sums to 52 against a stated total of 49, and a second table gives slightly different counts). The unified endpoint shows 30: ten common ones, seventeen write tools and three meta-tools, which reach only the remaining read-only tools. Key write tools: `message_send`, `message_schedule_create_recurring`, `contact_upsert`, `contact_delete`, `workflow_upsert` and `workflow_status_update`. Named clients include Claude, ChatGPT (developer mode), Claude Code, Cursor, VS Code Copilot agent mode, Windsurf and Cline. Paid Claude or ChatGPT plans are required for custom connectors. Publishing workflows depends on the EZ Texting plan.

## Method it encodes

None; it is a pair of hands. What to know:

- **It sends for real and spends credits.** Unlike the Mailchimp and ActiveCampaign connectors there is no stated draft-only mode or permission tiers on the pages read. Tools that send or delete are labelled destructive so that a client can ask first; the asking is left to the client.
- **Compliance is inherited, not checked.** The press release says actions run through the existing platform so existing permissions, credits and compliance rules apply. The developer page mentions opt-out counts in reports and keyword auto-responders. Neither page describes a consent check, quiet-hours check or content check at the MCP layer, and neither mentions TCPA by name.
- **Narrow endpoints are the safety lever.** Connecting only `/mcp/contacts` or a reporting subset limits what a mistaken instruction can do.
- Workflows are built from templates, which suggests drip sequences can be assembled without the web dashboard; how much of a custom rebooking flow this covers was not verified.

## Quality and depth

A complete, modern connector (OAuth, sub-servers, meta-tools to keep the tool list small). Documentation of safeguards is thin. No consent or quiet-hours check is described anywhere in the tool list. No independent usage or maintenance signals were found beyond the vendor's statement that it is listed in the official MCP registry and several directories; those listings were not opened.

## Maintenance, licence and cost

First-party, launched four and a half months before observation. Proprietary service. The connector adds no charge. On the [pricing page](https://www.eztexting.com/pricing), Launch is $25 a month ($20 on annual billing) with 500 credits, plus a $5 telecom fee; one text is 1 credit and a picture message 3; extra credits cost 3 to 4 cents. A list of 400 clients texted once uses most of a Launch month.

## Fit for a grooming business

High for the texting job specifically. EZ Texting is the type of tool a salon or mobile groomer uses when their booking software's texting is too limited: keyword opt-in, contact groups, broadcasts. With the connector an owner can say what they want in plain words and have the agent pick the group, write the text and schedule it. Two cautions: the client list and visit dates live in the grooming software, so groups such as "overdue 8+ weeks" must be exported or synced first; and because nothing here checks consent or timing, it should be paired with a skill that does (`coreyhaines31--sms.md`) and with knowledge in `../../01-marketing/legal-compliance/`.

## How a groomer makes money with this

Before sharing an export, delete card details, addresses and anything the job does not need, and use a client number instead of names and phones where you can.

Text only people with a recorded written opt-in to marketing texts. Remove anyone who replied STOP, has an open complaint or whose pet has died, put "Reply STOP to opt out" in the message, and set your AI app to ask before every send or delete.

- Fill tomorrow's cancellation: "draft a text to the 'short-notice, opted in' group that we have a 2pm opening, with an opt-out line", check it, approve, done in a minute instead of logging into a dashboard between dogs.
- After a monthly export of overdue clients, load only the opted-in ones into a group and, once you have approved the list and text, schedule a two-step rebook nudge.
- Ask weekly which broadcast produced the most opt-outs and stop sending that kind.

Example prompt: "In EZ Texting, how many contacts are in the group 'Promo opt-in'? Draft a 150-character text from 'Happy Tails Grooming' about 3 openings this Friday with my booking link and 'Reply STOP to opt out'. Leave out anyone with an open complaint or whose pet has died. Show me the count, the text and the credit cost, and schedule it for 10am tomorrow only after I say yes."
