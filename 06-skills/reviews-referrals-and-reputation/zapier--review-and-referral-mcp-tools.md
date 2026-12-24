---
title: Zapier MCP tools for Google Business Profile, NiceJob, Podium and Birdeye
domain: skills
type: reviews-referrals-and-reputation
angle: zapier--review-and-referral-mcp-tools
skill_name: Zapier MCP (google-business-profile, nicejob, podium, birdeye app pages)
publisher: Zapier
source_url: https://zapier.com/mcp/google-business-profile
kind: mcp-server
runs_on: [claude-ai, claude-code, chatgpt, cursor, any-mcp-client]
requires: [Zapier account, connected account in each app (and a paid subscription to NiceJob, Podium or Birdeye for those)]
licence: proprietary
cost: "each successful tool call normally uses 2 Zapier tasks; Free plan has 100 tasks/month, so about 50 calls. Promotion: calls free until 2027-01-05, up to 250 a day on Free and trial plans"
maintenance: vendor-hosted; pages read 2026-12-24
verification: listing-only
jobs: [reviews-and-referrals]
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [comparison.md, cluster--google-business-profile-mcp-servers.md, cluster--zapier-make-review-reply-templates.md, birdeye--mcp-server.md, ../../01-marketing/reviews-reputation/tools-and-vendors.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Zapier MCP tools for review and reputation apps

## What it is

Zapier's hosted MCP server exposes the actions of apps in its catalog as agent tools. Four app pages relevant to this category were opened: [Google Business Profile](https://zapier.com/mcp/google-business-profile), [NiceJob](https://zapier.com/mcp/nicejob), [Podium](https://zapier.com/mcp/podium) and [Birdeye](https://zapier.com/mcp/birdeye). Verification is at listing level: tool names and descriptions were read from those pages; nothing was connected or run. The official Claude Code marketplace cached on this machine also lists a `zapier` plugin.

## What it does

What each app page lists, and what that means for the two jobs in this category:

| App | Tools listed on the page | Can it post a review reply? | Can it send a review request? |
|---|---|---|---|
| Google Business Profile | `new_review`, `updated_review` (read); `create_reply`, `create_post` (write). The page counts six tools and names these four; its FAQ also mentions a raw API GET request | **Yes.** `create_reply` creates or updates the owner reply | No (Google has no request function) |
| NiceJob | 11 tools; triggers for new or updated person and review; write actions including `create_or_update_person`, `create_booking`, `create_visit`, `enroll_contact` | No | **Indirectly.** `enroll_contact` adds a contact to a campaign and defaults to NiceJob's Get Reviews campaign. The page does not say when the request is sent |
| Podium | 12 tools; triggers for new review and new review invite; write actions for invoices, data-feed events and `send_message` | No | **Only as a plain message.** `send_message` sends a text through Podium. No tool creates a review invite or a reply |
| Birdeye | 25 tools; triggers including new review, review updated, survey completed; write actions for customers, appointments, invoices, tickets | No | No dedicated tool listed |

## Trigger conditions

Tool servers act when called. The Anthropic small-business plugin's `build-connector` skill, as described in [the review-reputation skill](anthropic-small-business--review-reputation.md), routes unlisted tools through Zapier, so this is the likely path by which that plugin would reach a Google reply action.

## Inputs and outputs

Input: the fields each action requires. `create_reply` needs the review's resource name and the reply text. `enroll_contact` needs a contact email and optionally a campaign ID. Podium's `send_message` needs the body, channel identifier and type, and location ID. Output: the action's result from the app.

## Tools and connectors required

A Zapier account with each app connected. Zapier holds its own Google Business Profile integration, so the owner signs in instead of applying for Google API access (an inference from how the page presents the app; not stated there). NiceJob, Podium and Birdeye each need their own paid subscription.

## Method it encodes

None. There is no guidance on what to say, whom to ask or when to stop, and no approval step built into the tools themselves. The safety of a write depends on the MCP client's permission setting and on the skill driving it. The risks, concretely:

- An agent with `create_reply` on "always allow" can publish a reply to a public review with no human reading it.
- An agent that enrolls only selected contacts in a NiceJob review campaign is doing review gating by another route. Enroll every completed appointment, or none.
- Podium `send_message` is a text to a customer. US text rules on consent and sender registration apply to whoever sends it; see [the review request system](../../01-marketing/reviews-reputation/review-request-system.md).

## Quality and depth

Broad coverage, shallow per app. The Google page names fewer tools than it counts. No deeper public tool reference was found, so this stays at listing level. Triggers listed as tools ("new review") may behave as polling lookups inside an MCP session; that was not tested.

## Maintenance, licence and cost

Vendor-hosted and proprietary. Zapier's [usage page](https://docs.zapier.com/mcp/usage) says a successful tool call uses 2 tasks from the plan and a failed one uses none. A promotion makes calls free until 2027-01-05, capped at 250 a day on Free and trial accounts. After that the Free plan's 100 tasks cover about 50 calls a month, enough for a solo groomer's replies but not for daily polling.

## Fit for a grooming business

The Google reply action is one of the easiest routes found for a non-technical owner to let an agent post an approved reply: no Google Cloud project, no self-hosting. The NiceJob action is the only agent-callable tool found that starts a review request, and only for groomers who already pay for NiceJob (pricing in [tools and vendors](../../01-marketing/reviews-reputation/tools-and-vendors.md)). Most groomers will get review requests from their grooming software instead, which has no agent tool; see `../pet-specific/` when that category is written.

## How a groomer makes money with this

Before sharing an export, delete card details, addresses and anything the job does not need, and use a client number instead of names and phones where you can.

- Close the loop on replies: a reply skill drafts, the owner approves in chat, `create_reply` posts. Keep that tool on per-use approval.
- If you use NiceJob, have the agent enroll each day's completed appointments from an export: everyone with consent for that channel who has not opted out, never a hand-picked few. Approve the list each day. That way the ask never depends on someone remembering.
- Do not use an agent to text review links through Podium unless every recipient has agreed to texts from you.

Example prompt: "Through Zapier, show me new Google reviews since Monday with no reply. Draft replies under 60 words in my voice. For each, show the review and the draft and ask me before calling create_reply. Then take today's completed appointments from this CSV and list every client who agreed to email and has not opted out, plus who you would skip and why. Enroll them in the NiceJob Get Reviews campaign only after I say yes. If a review mentions a hurt or sick pet, flag it and do not draft."
