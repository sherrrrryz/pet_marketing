---
title: social (coreyhaines31/marketingskills)
domain: skills
type: social-and-video
angle: coreyhaines31--social
skill_name: social
publisher: Corey Haines (coreyhaines31)
source_url: https://github.com/coreyhaines31/marketingskills/blob/main/skills/social/SKILL.md
kind: skill-pack
runs_on: [claude-code, claude-ai, cowork, codex, cursor, gemini-cli]
requires: [none; optional scheduler MCP such as Buffer or Postiz to publish]
licence: MIT
cost: free
maintenance: "68.2k stars, last push 2026-12-22, skill version 2.7.1"
verification: read-skill-text
jobs: [fill-the-book, get-found]
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [comparison.md, buffer--buffer-mcp.md, postiz--postiz-agent.md, cluster--alirezarezvani-social-skills.md, coreyhaines31--video.md, ../../03-pet-marketing/_taxonomy.md, ../../01-marketing/_taxonomy.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# social (coreyhaines31/marketingskills)

## What it is

The organic-social skill in Corey Haines' `marketingskills` pack, the most-starred marketing skill pack on GitHub (68.2k stars on 2026-12-24). It is a 479-line `SKILL.md` plus eleven reference files, all read in full; its test cases were not. It runs in Claude Code, Cowork, Codex, Cursor and others via `npx skills add coreyhaines31/marketingskills`.

## What it does

Writes posts, threads, carousels and short-video scripts; builds content pillars and a weekly calendar; turns one long piece into many posts; drafts comments; reviews performance. Publishing is left to a connected scheduler if one exists.

## Trigger conditions

Loads when the user wants organic content for LinkedIn, X, Instagram, TikTok or Facebook, or asks what to post or in which format. Paid ads go to `ad-creative`, long-form planning to `content-strategy`, press to `public-relations`.

## Inputs and outputs

Reads `.agents/product-marketing.md` (business context) and a brand file if present, then asks for what is missing: goal, audience, voice, time, whether video is possible. Outputs are markdown: post drafts, a pillar table, a day-by-platform calendar, timestamped video scripts.

## Tools and connectors required

None. With a scheduler connected (Buffer and others; it discloses that one named tool is the maintainer's) it creates drafts first and schedules only after the user approves.

## Method it encodes

- Story first; platform mechanics only amplify it.
- Three to five content pillars, promotion kept small (5% in its example).
- Hook formulas, each filled with a real fact or number, and a ban list for machine-sounding writing and engagement bait.
- Repurposing: pull five to ten self-contained moments from one source and spread them over one to two weeks.
- Short video: a visual, a spoken and an on-screen hook in the first second; captions of two lines at most.
- Volume is earned: one post a day while finding a format, more only once posts regularly pass a view floor, then three a week to one a day.
- Weekly review of the top and bottom three posts, by saves and genuine replies rather than likes.

## Which references help a groomer

- **Useful:** `carousel-frameworks` (five slide-by-slide structures; the problem-to-proof one suits a matted-coat rescue, the walkthrough one suits a first puppy visit), `short-form-video`, `platform-limits` (hashtag and caption limits), and the Instagram, TikTok and Facebook parts of `platforms`.
- **Partly useful:** `post-templates`; in `listening`, the way to spot a post that beat your own usual numbers. Its ready-made searches cover Reddit, Hacker News and Bluesky, and it says there is no good way to monitor Instagram or TikTok. Town Facebook groups are not covered.
- **Skip:** `chinese-platforms`, `x-algorithm`, `ship-post` (posts from software commits), `listening-sources-template`.

## Advice to override

- `reverse-engineering` suggests scraping 500 or more posts with third-party tools. Look at 20 local groomers by hand instead. It also models the one-line-per-sentence style and tag-a-friend prompts that the main file bans; follow the main file.
- It recommends trending sounds. Popular songs are generally licensed for personal use, not business posts; see [copyright and image rights](../../01-marketing/legal-compliance/copyright-and-image-rights.md).
- Nothing covers client permission for photos of pets, homes or people. Get it in writing at intake.
- The suggested pace (one or two Instagram posts plus three to ten Stories a day, one or two Facebook posts a day) is too much for a working groomer. Three good posts a week is a sensible start.

## Quality and depth

Deep and actively revised (version 2.7.1). The writing rules are the most specific of any social skill reviewed. Examples are software founders, and nothing covers Nextdoor, Google Business Profile posts or location tags. It does name Facebook as suited to local businesses and suggests process reveals and client transformations for services.

## Maintenance, licence and cost

MIT, free. 68.2k stars, pushed 2026-12-22 (observed 2026-12-24).

## Fit for a grooming business

Strong with light adaptation. Supply a one-page business context, set the platforms to Instagram, Facebook and TikTok, and set a pace you can keep. The skill assumes a blog or podcast as source material; yours is one groom: before photo, after photo, process clip, owner's reaction, care tip.

## How a groomer makes money with this

Before installing, have someone read the instructions and any scripts, and keep that exact version. Use only photos and clips whose owners gave written permission to post them.

1. Write the context file once: services, service area, typical client, three things you are known for, booking link.
2. Ask for pillars rebuilt for grooming: transformations, coat care, behind the chair, client pets, offers at 10% or less.
3. After each standout groom, dictate two sentences and get five posts from it.
4. Batch one hour a week and queue drafts in Buffer or Postiz (see [buffer--buffer-mcp.md](buffer--buffer-mcp.md)).
5. End every post with one booking action, and ask new clients how they found you.

Example prompt: "Use the social skill. Today I groomed a matted goldendoodle named Biscuit, 3 hours, owner cried happy tears, photo consent given. Give me an Instagram before/after carousel using the problem-proof structure, a 20-second Reel script with original audio, and a Facebook post for our town group. Each ends with 'Book at the link in bio'."
