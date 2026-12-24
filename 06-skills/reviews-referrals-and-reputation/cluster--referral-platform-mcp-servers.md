---
title: Referral platform MCP servers (Friendbuy, ReferralCandy, Referral Rock)
domain: skills
type: reviews-referrals-and-reputation
angle: cluster--referral-platform-mcp-servers
skill_name: Friendbuy MCP; ReferralCandy MCP; Referral Rock toolkit on Composio
publisher: Friendbuy; ReferralCandy; Composio (for Referral Rock)
source_url: https://support.friendbuy.com/article/smuykyzfih-configuring-the-friendbuy-mcp-in-claude-and-chat-gpt
kind: mcp-server
runs_on: [claude-ai, chatgpt, claude-code, codex, any-mcp-client]
requires: [a paid account on the referral platform; for Referral Rock, a Composio account and a Referral Rock API key]
licence: proprietary
cost: needs paid referral-platform subscription; Composio states a free tier of 100,000 tool calls a month
maintenance: "vendor-hosted; Friendbuy article 'updated 4 months ago'; ReferralCandy post dated 2026-09-28 (read 2026-12-24)"
verification: listing-only
jobs: [reviews-and-referrals, report-results]
grooming_fit: 2
applies_to: [multi-location]
revenue_lever: referral
related: [comparison.md, coreyhaines31--referrals.md, mbfinotti--referral-incentive-design.md, ../../03-pet-marketing/referral-programs/tracking-and-tools.md, ../../03-pet-marketing/referral-programs/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Referral platform MCP servers (cluster)

## What it is

The three referral platforms named in the brief for this category, checked for an MCP server or agent skill. Each was verified on one page; none was connected.

| Platform | First-party server? | What the page read says | Read or write |
|---|---|---|---|
| Friendbuy | **Yes.** [Support article](https://support.friendbuy.com/article/smuykyzfih-configuring-the-friendbuy-mcp-in-claude-and-chat-gpt) gives a remote server at `mcp.fbot.me/mcp`, added as a custom connector in Claude or ChatGPT, sign-in with the Friendbuy retailer account | Ask about referral, loyalty and influencer program details, reward options, customer engagement, referral performance | Not stated; described only as querying |
| ReferralCandy | **Yes.** [Blog post](https://www.referralcandy.com/blog/referralcandy-mcp) dated 2026-09-28; set-up under Account, then AI agents; says it is available to all merchants | Launch tools: list campaigns, campaign performance, list referrals, send feedback | Described as viewing "without changing your referral program" |
| Referral Rock | **No first-party server found.** [Composio hosts a toolkit](https://composio.dev/toolkits/referralrock) built on Referral Rock's API | About 31 actions: list programs, members, referrals, rewards and payouts; add a member; create or update a referral; issue a reward; manage webhooks and unsubscribes | **Read and write** |

## What it does

Friendbuy and ReferralCandy let an assistant answer questions about a running program: which campaigns exist, how many referrals, what converted. The Composio toolkit for Referral Rock goes further and can change the program's data: enroll a member, record a referral, issue or remove a reward.

## Trigger conditions

Tool calls after the account is connected. None ships with a skill that says how to design or judge a program; pair with [a referral design skill](coreyhaines31--referrals.md).

## Inputs and outputs

Input: questions or action parameters (member email, referral ID, reward amount). Output: program data, or a changed record in the Referral Rock case.

## Tools and connectors required

A paid subscription to the platform in every case. Friendbuy and ReferralCandy use the vendor's own sign-in. Referral Rock through Composio means creating an API key in Referral Rock and storing it with Composio, a third company holding credentials that can issue rewards.

## Method it encodes

None; these are data and action pipes. The differences that matter:

- **Read-only reporting (Friendbuy as described, ReferralCandy)** is low risk. The worst outcome is a wrong summary.
- **Write access (Referral Rock via Composio)** lets an agent issue a reward. A reward is money or credit owed to a customer. Treat "Issue Reward to Member" and every delete action as approval-required, and never let an agent issue rewards from unverified input such as an inbound message claiming a referral.
- Neither first-party page lists tool-level permissions, so what Friendbuy's server can change was **not verified**.

## Quality and depth

Verified from one vendor page each, plus Composio's listing; Composio's read and write split was inferred from action names. Third-party listings for the same platforms on other MCP hosting sites appeared in search results and were not opened.

## Maintenance, licence and cost

Vendor-hosted and proprietary. Platform pricing was not researched here.

## Fit for a grooming business

Low. All three platforms are built for e-commerce and subscription brands: Friendbuy describes its users as retailers, ReferralCandy as merchants. A grooming salon's referral program runs on a field in the booking software, a punch of a card, or a code typed at checkout. Paying for one of these platforms to get an agent connector would cost more than the referral program returns for a single salon; referral tracking options that fit groomers are in [tracking and tools](../../03-pet-marketing/referral-programs/tracking-and-tools.md). Possible fits: a multi-location chain or franchise with online booking and an e-commerce store, or a groomer who also sells products online through a store where ReferralCandy is already installed.

Grooming software was not checked in this category (it belongs to `pet-specific/`). Until a connector for it is documented there, assume an agent can see who referred whom only from an export.

## How a groomer makes money with this

Start with read-only access where it is offered, and keep approval on for every change, send or post. Before sharing an export, delete card details, addresses and anything the job does not need, and use a client number instead of names and phones where you can.

- If you are a chain already on one of these platforms: ask monthly which campaigns produced booked first appointments and what each cost in rewards, then cut the ones that cost more than your ad-acquired clients.
- If you are an independent: skip the platform. Export "referred by" from your booking software each month and give that to an agent with a referral skill; the analysis is the same.
- Whatever the tool, tie rewards to a completed first appointment and keep referral rewards separate from review requests ([legal notes](../../03-pet-marketing/referral-programs/legal-and-compliance.md)).

Example prompt (chain on ReferralCandy): "List my active referral campaigns with referrals sent, referrals converted and rewards paid for the last 90 days. Which campaign has the lowest reward cost per new customer? Do not change anything."
