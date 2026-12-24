---
title: social-content, social-media-manager, social-media-analyzer (alirezarezvani/claude-skills)
domain: skills
type: social-and-video
angle: cluster--alirezarezvani-social-skills
skill_name: social-content / social-media-manager / social-media-analyzer
publisher: Alireza Rezvani (alirezarezvani)
source_url: https://github.com/alirezarezvani/claude-skills/tree/main/marketing-skill/skills
kind: skill-pack
runs_on: [claude-code, codex, gemini-cli, cursor]
requires: [none; Python 3 for the bundled calendar and metrics scripts]
licence: MIT
cost: free
maintenance: "31.6k stars, last push 2026-12-05; social-content and social-media-manager frontmatter dated 2026-03-06"
verification: read-skill-text-partial
unread: "no record of reading its five reference files or three scripts"
jobs: [fill-the-book, report-results]
grooming_fit: 3
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [comparison.md, coreyhaines31--social.md, metricool--metricool-mcp.md, ../../03-pet-marketing/_taxonomy.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# alirezarezvani/claude-skills: three social skills

## What it is

Three related skills in the `marketing-skill` folder of Alireza Rezvani's large multi-domain pack (31.6k stars): `social-content` (323 lines, writes posts), `social-media-manager` (205 lines, plans strategy and calendar) and `social-media-analyzer` (310 lines, scores performance). The same repo also holds `x-twitter-growth`, `youtube-full`, a `video-content-strategist` and six LinkedIn skills, which were listed but not read for this catalog.

## What it does

- `social-content`: single posts and threads per platform, with hooks, pillars and repurposing.
- `social-media-manager`: platform selection, pillar mix, a four-week calendar, an engagement response framework and an audit checklist. Three modes: build from scratch, audit, systematize.
- `social-media-analyzer`: engagement rate, click-through, reach rate and return on spend from post data the user supplies, compared with benchmark tables.

## Trigger conditions

`social-content` loads for a post or thread or one idea across platforms; `social-media-manager` for what to post and when or how to grow followers; `social-media-analyzer` when the user shares metrics or asks which platform performs best.

## Inputs and outputs

All read `.claude/product-marketing-context.md` if present. The manager asks for current platforms, follower counts, goals and weekly hours, and returns a strategy, calendar or audit. The analyzer needs a JSON file of posts (likes, comments, reach, optional saves, clicks, spend) and returns per-post and campaign metrics, a ranking and recommendations. The manager tags findings by confidence (verified, medium, assumed).

## Tools and connectors required

None. The manager bundles `social_calendar_generator.py`; the analyzer bundles `calculate_metrics.py` and `analyze_performance.py` with sample input and expected output. No platform connection exists, so numbers must be exported or typed in by hand.

## Method it encodes

- Manager: do one or two platforms well before adding a third. Five pillar types with a set mix (educational 40%, behind the scenes 20%, social proof 15%, engagement 15%, promotional 10%). Spend as much time engaging as posting. A response framework by comment type (questions within two hours; complaints acknowledged publicly and resolved privately). Proactive warnings when posting drops under three a week or the feed turns fully promotional.
- Analyzer: a fixed workflow of validate, calculate, aggregate, benchmark, rank, recommend, with rating bands (under 1% poor, over 6% excellent) and platform averages. It also assigns dollar values to actions (a like at $0.50, a share at $5.00) to compute a return figure.
- `social-content`: near-identical in structure and wording to an earlier version of [coreyhaines31--social.md](coreyhaines31--social.md): the same context questions, platform table, SaaS-founder pillar example and hook families, with three reference files instead of eleven and no anti-AI-writing rules.

## Quality and depth

Medium. The manager is the most usable of the three: compact, opinionated, with a real audit checklist. The analyzer is the only skill in this category with runnable scripts and test fixtures, but its benchmark tables carry no sources or dates, and the per-action dollar values are invented conventions that would mislead a local business. `social-content` is redundant if the coreyhaines31 skill is installed.

## Maintenance, licence and cost

MIT, free. Repo pushed 2026-12-05; the two skills that carry an `updated` field show 2026-03-06, so the social content itself has been static for most of the year.

## Fit for a grooming business

The manager's pillar mix and response framework transfer almost unchanged; a salon can rename "social proof" to "transformations and reviews". The two-platform rule is right for a solo operator. The analyzer is useful only as a calculator: a groomer should ignore its dollar-per-like values and benchmark bands and track bookings and direct messages instead. Nothing here is local: no Nextdoor, no Google Business Profile posts, no geotags.

## How a groomer makes money with this

Before installing, have someone read the instructions and any scripts, and keep that exact version. Use only photos and clips whose owners gave written permission to post them.

1. Run the manager in "build from scratch" mode limited to Instagram and Facebook.
2. Generate a four-week calendar with the script, then replace generic topics with this week's actual grooms.
3. Adopt the response framework: answer every booking question in comments or messages within two hours during opening times.
4. Monthly, export Instagram insights and use the analyzer only to rank posts; repeat the format of the top three.

Example prompt: "Use social-media-manager. I am a home-based groomer with 4 hours a week for marketing and an Instagram account with 380 followers. Build a strategy for Instagram and one other platform at most, with five pillars adapted to grooming, a 4-week calendar of 4 posts a week, and a response plan for comments asking about price and availability."
