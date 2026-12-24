---
title: OpenGMB - Google Business Profile manager with enforced approvals and an MCP server
domain: skills
type: reviews-referrals-and-reputation
angle: synectus--opengmb
skill_name: OpenGMB
publisher: Synectus
source_url: https://github.com/synectus/OpenGMB
kind: mcp-server
runs_on: [claude-ai, claude-code, chatgpt, cursor, any-mcp-client]
requires: [Google Business Profile owner or manager access, "a hosted OpenGMB account, or Docker plus your own Google API approval"]
licence: MIT (community edition)
cost: self-hosted free; hosted $10 a month per account, returned as usage credit, with a 14-day trial
maintenance: "48 stars, created 2026-10-24, last push 2026-12-22 (observed 2026-12-24)"
verification: read-readme
jobs: [reviews-and-referrals, get-found, report-results]
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [comparison.md, cluster--google-business-profile-mcp-servers.md, ../seo-and-local-seo/neatlisting--google-business-profile-mcp.md, ../seo-and-local-seo/local-falcon--mcp.md, ../../03-pet-marketing/reviews-and-reputation/platform-rules-google-yelp-nextdoor-facebook.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# OpenGMB: approvals first, agent second

## What it is

A web app for managing Google Business Profiles in which every action is also an agent tool. Synectus, an SEO agency, built it for its own clients. It comes as a free self-hosted edition or a hosted service. It is not a Google product.

## What it does

- One inbox for Google reviews, with replies drafted by you, a template or AI.
- Posts on a calendar; edits to hours, categories and services; alerts when someone else changes the profile.
- Review requests with tracked links and QR codes, stated to be without review gating.
- Calls, clicks and direction requests, and a map grid showing where you rank.

## Trigger conditions

These are tools. The agent uses them when asked about reviews, posts, hours or performance.

## Inputs and outputs

In: a plain request. Out: a draft or change in an approval queue, or a report.

## Tools and connectors required

Hosted: Google sign-in and a connector address pasted into Claude or ChatGPT. Self-hosted: Docker, a public web address for Google sign-in, and your own Google API approval.

## Method it encodes

**Approval is enforced by the server, not requested in a prompt.** Per the README, posts, profile edits and replies to one- to three-star reviews always need a person. Replies to four- and five-star reviews do too, unless the owner turns on auto-approval. A restricted agent key can draft and submit but cannot approve. Before anything reaches Google, rules check for phone numbers, links, offers, wrong hours and banned words. All actions go into an audit log.

This is the design our own [send gate spec](../_gaps-and-opportunities.md) asks for, applied to Google instead of texting.

## Quality and depth

The most careful write safety found in this category together with waseemnasir2k26's token system. The README and pricing page were read in full; the code and the tool reference were not, and nothing was run. No grooming, or even pet, content.

## Maintenance, licence and cost

Two months old and active, with more stars than any other Business Profile server listed here. The hosted plan's $10 fee comes back as credit for AI drafts and rank checks, and the vendor estimates well under a cent per drafted reply. Self-hosting is not realistic for most salons.

## Fit for a grooming business

Good for an owner who wants staff or an agent to draft while they approve, and for multi-location groups, since price does not rise with locations. A solo groomer with a few reviews a month can still answer in Google's own app for nothing. How a review request is delivered (text, email or link only) was not clear from the README; if it texts, consent rules apply.

## How a groomer makes money with this

- Clear every unanswered review weekly: the agent drafts each Monday, you approve in one sitting.
- Put the QR code at the pickup counter and offer it to every client, happy or not.
- Leave auto-approval off, even for five-star reviews. A cheerful automatic reply to "great cut, but she came home limping" is costly.

Example prompt: "Draft replies to every unanswered review from the last 14 days and submit them for approval. Do not mention any health detail, do not admit fault, and flag any review that mentions an injury instead of drafting."
