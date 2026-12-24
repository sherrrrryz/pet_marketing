---
title: Mailchimp MCP server and connector (Intuit Mailchimp, official)
domain: skills
type: email-and-sms
angle: mailchimp--mcp-server
skill_name: Mailchimp MCP server
publisher: Intuit Mailchimp
source_url: https://mailchimp.com/developer/mcp/guides/connect/
kind: mcp-server
runs_on: [claude-ai, claude-code, chatgpt, gemini, perplexity, cursor, vscode, any-mcp-client]
requires: [Mailchimp account, OAuth sign-in with Read / Write / Send permission groups]
licence: proprietary
cost: needs a Mailchimp account; plan tier not stated on the pages read
maintenance: "official; hosted at mcp.mailchimp.com (observed 2026-12-24)"
verification: read-readme
jobs: [fill-the-book, rebook-and-retain, report-results]
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [comparison.md, klaviyo--mcp-server.md, coreyhaines31--emails.md, anthropic-marketing--email-sequence.md, ../../01-marketing/email-sms-marketing/email-newsletter.md, ../../01-marketing/email-sms-marketing/segmentation.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Mailchimp MCP server and connector (Intuit Mailchimp, official)

## What it is

Verified as **official**: Mailchimp's developer site documents one hosted MCP server at `https://mcp.mailchimp.com/mcp` ([connect guide](https://mailchimp.com/developer/mcp/guides/connect/), [core catalog](https://mailchimp.com/developer/mcp/available-tools/core-catalog/)). For Claude, ChatGPT, Gemini and Perplexity the guide says to install the Mailchimp connector from those apps' directories instead of adding the URL by hand. Several unofficial servers also exist on PyPI and in directories (`mailchimp-mcp`, `mcp-mailchimp`, hosted wrappers from integration vendors); they were seen in search results only and are not catalogued here.

## What it does

Lets an agent look up audiences and contacts, read campaign performance, build segments, create and edit campaign drafts, send a test, and schedule a campaign.

## Trigger conditions

None of its own; used when a skill or the user needs Mailchimp. Anthropic's marketing plugin names Mailchimp as an alternative for its `~~email marketing` placeholder.

## Inputs and outputs

OAuth sign-in with the user's Mailchimp login. At sign-in the user chooses permission groups: **Read** (on by default), **Write** and **Send** (both off until enabled). The agent can never exceed the user's Mailchimp role. Every write shows a preview and runs only after confirmation.

## Tools and connectors required

Streamable HTTP only (no SSE or stdio). Works in Claude Code (`claude mcp add --transport http`), Cursor, VS Code 1.102+ and other remote-MCP clients. Limitations the guide states: some Mailchimp features are not available through AI tools yet; some clients force a new sign-in roughly hourly and do not carry over permission choices; permissions change only by disconnecting and reconnecting.

## Method it encodes

No marketing method. The useful facts are in the tool catalog, read on 2026-12-24:

- **Core catalog, 33 tools.** Read (24): campaign search and reports, click and open details, domain performance, list growth and activity, segments, member search, tags, templates, a campaign send-checklist, and two commerce tools. Write (6): create and update segments, create a campaign, update it, set its content. Send (3): send a test to named addresses, schedule a campaign, unschedule it.
- **No immediate "send now to the whole audience" tool** appears in the core catalog; delivery to the list goes through scheduling.
- **No SMS tools and no automation or customer-journey tools** in the core catalog.
- A larger **full catalog** exists and is reached through two meta-tools (search the catalog, then call a tool, with the same permission requirement). I read [that page](https://mailchimp.com/developer/mcp/available-tools/full-catalog.md) too: it adds audiences, reports, templates, landing pages, surveys, e-commerce, files, webhooks and pausing or resuming RSS campaigns. **It lists no automation or customer-journey tool, no SMS tool, and no tool to add or edit a contact or tag one.**

## Quality and depth

A conservative, well-gated connector. The three-level permission model is the clearest of any ESP verified here, and the default is read-only, which suits a nervous owner. The price of that caution: an agent cannot build the automated journeys (welcome series, win-back) that produce most retention revenue, even with the full catalog; it can only create one-off campaigns to segments.

## Maintenance, licence and cost

First-party hosted service. Beta status not stated on the pages read. A secondary source says the Claude directory listing dates from March 2026; that date was not confirmed on Mailchimp's own pages.

## Fit for a grooming business

High relative to the rest of this folder, simply because Mailchimp is the email tool many small local businesses already have. A solo or salon groomer with a few hundred to a few thousand contacts can have an agent pull last month's results, build a "has not opened in 6 months" or tag-based segment (using tags that already exist), draft the monthly email and schedule it, with a test to their own inbox first. It will not send texts, and appointment-driven triggers still depend on getting visit dates into Mailchimp as tags or fields, by import or another integration, because this connector cannot write them.

## How a groomer makes money with this

- Grant Read only at first and ask what the last six campaigns actually produced in clicks to the booking page.
- Add Write and have the agent create a segment of clients tagged with a breed or service due this season, then draft the campaign with copy from a drafting skill.
- Add Send only when comfortable; send a test, then schedule for a weekday morning.

Example prompt: "With Mailchimp connected: find subscribed contacts tagged 'doodle', leaving out open complaints and pets that have died, who have not clicked in 90 days, create a segment, draft a 'matting season' email offering our maintenance package, send a test to me and stop there."
