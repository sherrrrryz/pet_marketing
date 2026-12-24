---
title: heygen-avatar, heygen-video, heygen-translate (HeyGen Skills and MCP server)
domain: skills
type: social-and-video
angle: heygen--heygen-skills
skill_name: heygen-avatar / heygen-video / heygen-translate
publisher: HeyGen
source_url: https://github.com/heygen-com/skills
kind: skill-pack
runs_on: [claude-code, codex, cursor, gemini-cli, any-mcp-client]
requires: [HeyGen account; HeyGen MCP server (OAuth) or HeyGen CLI with HEYGEN_API_KEY]
licence: MIT
cost: needs HeyGen plan credits (free tier is limited and watermarked per third-party summary)
maintenance: "623 stars, last push 2026-12-08, skill version 3.2.0"
verification: read-skill-text-partial
unread: "parts of two skills, all of heygen-translate, and the reference files"
jobs: [fill-the-book, rebook-and-retain]
grooming_fit: 2
applies_to: [salon, multi-location]
revenue_lever: acquisition
related: [comparison.md, heygen--hyperframes.md, coreyhaines31--video.md, ../../04-ai/risks-and-compliance/ai-disclosure-laws-by-state.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# HeyGen Skills (heygen-avatar, heygen-video, heygen-translate)

## What it is

HeyGen's official skill pack for AI presenter video: `heygen-avatar` creates a reusable face-and-voice identity, `heygen-video` (683 lines) produces presenter videos through HeyGen's video agent pipeline, and `heygen-translate` dubs existing videos. The repository bundles an MCP configuration for the official hosted server at `https://mcp.heygen.com/mcp/v1/` (OAuth, billed against the user's HeyGen plan). The `heygen-video` skill was read in part (frontmatter, operating rules, section structure) and `heygen-avatar` in part; `heygen-translate` by listing only.

## What it does

Turns a topic or script into a talking-head video with a stock presenter, a designed character, or a digital twin of the user, and returns a share link. It handles avatar selection, voice selection, script writing, prompt construction, aspect-ratio correction and polling until the video is ready.

## Trigger conditions

`heygen-video` loads for any HeyGen video generation and for requests like a video of me saying something, a video message to leads, an update for a team, or a talking-head explainer. It is not for footage without a presenter. `heygen-avatar` loads to set up an identity first; when a request asks for both, the avatar skill runs first, then the video skill.

## Inputs and outputs

Inputs: topic or script, optional avatar identifier, optional reference photo for a real-person twin, supporting files to upload as background material. Outputs: a video share link, a session link for iteration, saved avatar identity files in the workspace and a local log line per video.

## Tools and connectors required

The HeyGen MCP server, HeyGen's command-line tool with an API key, or a plugin for another agent platform. The skill forbids calling HeyGen's older HTTP endpoints directly because that skips its checks.

## Method it encodes

- Act as a producer in conversation, not a form: read workspace files before asking, ask one or two things at a time, do not narrate internals, wait silently and deliver the link with a one-line summary.
- A fixed internal pipeline: discovery, style selection, avatar resolution, script by video type, prompt construction, a framing check that corrects mismatched aspect ratios, a pre-submit gate, generation, delivery, and a self-evaluation log.
- Avatars are prompt-created by default. A photo-based twin is opt-in and only when the user explicitly says it is their own face or photo.
- The default identity is the agent's own, which reflects the pack's original use: giving an AI agent a face.

## Quality and depth

Deep and heavily engineered around one vendor's pipeline, with references for prompt styles, motion vocabulary, models and troubleshooting. It is strong at getting a clean avatar video on the first try. It has no social strategy and no view on when an avatar is the wrong choice.

## Maintenance, licence and cost

MIT skills, pushed 2026-12-08. Use is metered by HeyGen credits. Current plan prices were not read from HeyGen's own pricing page for this file; a third-party skill's summary (checked by its author on 2026-11-19) describes a free tier of three watermarked one-minute videos a month and paid plans metered in credits.

## Fit for a grooming business

Limited. Grooming content works because the dogs and the people are real; a stock avatar announcing holiday hours adds little and can read as fake to local clients. Two uses stand up. A consented digital twin of the owner can deliver routine, repeatable messages (new-client welcome, how to prepare a puppy for a first groom, policy explainers) without the owner filming each time. And `heygen-translate` can turn the owner's real videos into Spanish or another language spoken in the service area. Never use an avatar to present results. Several US states have AI-disclosure rules for synthetic media; see [../../04-ai/risks-and-compliance/ai-disclosure-laws-by-state.md](../../04-ai/risks-and-compliance/ai-disclosure-laws-by-state.md), and use the platforms' AI-content labels.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

1. Record the consent and reference footage once; create a twin of the owner.
2. Produce five evergreen explainers (first puppy visit, matting policy, what a de-shed includes, how often to book, cancellation policy) and pin them, send them to new clients, and link them from booking confirmations.
3. Translate the three most-watched real videos into the second language of your area.
4. Label them as AI-generated where required and keep transformation content real.
5. The gain is fewer repeated phone explanations and better-prepared first-time clients, not reach.

Example prompt: "Use heygen-avatar then heygen-video. Create a digital twin of me from the photo I will upload (it is my own face and I consent). Then make a 40-second vertical video where I explain how to prepare a puppy for its first groom: short walk first, bring vaccination record, expect 60–90 minutes. Friendly tone. Ask me before generating."
