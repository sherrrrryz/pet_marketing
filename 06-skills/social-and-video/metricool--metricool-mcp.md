---
title: Metricool MCP server (Metricool)
domain: skills
type: social-and-video
angle: metricool--metricool-mcp
skill_name: Metricool MCP
publisher: Metricool
source_url: https://metricool.com/metricool-mcp/
kind: mcp-server
runs_on: [claude-code, claude-ai, cursor, chatgpt, gemini-cli, n8n, any-mcp-client]
requires: [Metricool account with brands and networks connected, OAuth sign-in or user token and user id]
licence: not stated
cost: free on Metricool free account with limits (30 days of data, 20 scheduled posts); paid plans raise limits
maintenance: "vendor-hosted; vendor page and PyPI package page (mcp-metricool 1.1.9) read 2026-12-24; the GitHub repo named by the vendor returned not found"
verification: read-readme
jobs: [report-results, fill-the-book]
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [comparison.md, buffer--buffer-mcp.md, cluster--alirezarezvani-social-skills.md, postiz--postiz-agent.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Metricool MCP server

## What it is

Metricool's own MCP server for its social analytics and scheduling product, described on the vendor's page for using Metricool inside Claude Code and other assistants. The vendor's help centre says the server is public in a GitHub repository under the Metricool organisation and published on PyPI. That repository returned "not found" through the GitHub API on 2026-12-24, so this file rests on the vendor page and the README of the PyPI package `mcp-metricool` 1.1.9, not on the code.

## What it does

According to the vendor page: reads analytics and per-network metrics for posts, Reels, stories and videos; recommends best times to post from the account's own data; schedules, edits and lists posts across brands and networks; tracks competitors and their post metrics; and reads Meta, Google and TikTok ad campaign data. The package README names 28 tools: getters per network and per ad platform, `get_network_competitors`, `get_best_time_to_post`, `get_scheduled_posts`, and two that write, `post_schedule_post` and `update_schedule_post`. A scheduled post goes live without further approval. No tool answers comments, messages or reviews, and none is named for reading Google Business Profile posts. Networks named on the vendor page are Instagram, TikTok, YouTube, Threads, X, Twitch, Google Business Profile, Bluesky, Facebook, Pinterest and LinkedIn.

## Trigger conditions

Used when a conversation asks how social accounts are performing, when to post, how competitors are doing, or to schedule posts, and the Metricool connector is enabled. The vendor page points to a Claude directory listing as well as manual setup.

## Inputs and outputs

Inputs: a brand in the Metricool account, date ranges, post content and times. Outputs: metric tables, best-time recommendations, scheduled-post records.

## Tools and connectors required

A Metricool account with networks connected, and either browser OAuth or a user token plus user id from account settings. The vendor lists Claude Code, Claude Desktop, Cursor, ChatGPT in developer mode, Mistral's assistant, Make, n8n and Gemini CLI as clients.

## Method it encodes

None; it is a data and action connector. Its distinguishing feature against Buffer and Postiz is that analysis is the centre: best-time-to-post from real history, competitor tracking, and ads data in the same place as organic.

## Quality and depth

Could not be assessed at code level. **The vendor's two sources disagree on plans:** the web page says any plan including free, while the package README says the self-hosted version needs API access on the Advanced tier. The hosted connector is the safer assumption for a free account. The vendor page is clear about plan limits, which is useful. The competitor-tracking and best-time tools answer questions that the writing skills in this category can only guess at with generic benchmark tables.

## Maintenance, licence and cost

Vendor-run. The page says it works with any plan including the free account, which cannot reach data older than 30 days or schedule more than 20 posts. No licence is stated on PyPI. Paid plan prices were not on the page read and are not quoted here.

## Fit for a grooming business

A good second connector once a groomer posts regularly. The questions it answers are the ones owners actually have: which of last month's posts brought profile visits, what time my own followers are online, how the salon across town is doing on Instagram. Competitor tracking covers Instagram, Facebook, X, Bluesky, YouTube and Twitch, not TikTok or Google. Whether the free account includes it was not stated; check before relying on it. The free account's 20-post scheduling cap is enough for a salon posting five times a week if it schedules two to four weeks at a time on one network, but tight across four networks. Like every tool here it has no grooming knowledge, so pair it with a writing skill.

## How a groomer makes money with this

Start with read-only access where it is offered, and keep approval on for every change, send or post.

1. Connect Instagram, Facebook and Google Business Profile to a free Metricool account.
2. Add the two nearest competing salons as competitors.
3. Monthly, ask for the top five posts by reach and by saves, and the best three posting slots from your own data.
4. Ask what the competitors' best posts had in common, then make your own version with your own dogs.
5. Move posting times to the slots your own data shows; keep everything else constant for a month to see the effect.
6. Tie it to money: note which weeks had the most direct-message booking requests and which posts ran that week.

Example prompt: "Using Metricool for my salon brand: for the last 30 days, list my five best Instagram posts by reach and by saves, tell me the three best posting times from my own data, and compare my posting frequency and average engagement with the two competitor accounts I track. Then propose next month's posting schedule."
