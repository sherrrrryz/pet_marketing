---
title: dog-grooming-video (NemoVideo / ClawHub)
domain: skills
type: pet-specific
angle: nemovideo--dog-grooming-video
skill_name: dog-grooming-video
publisher: NemoVideo backend; text read from susan4731-wilfordf/ai-skills; listed on skills.sh as skills.volces.com/dog-grooming-video
source_url: https://github.com/susan4731-wilfordf/ai-skills/blob/main/dog-grooming-video/SKILL.md
kind: claude-skill
runs_on: [openclaw, cursor, any-skills-compatible-agent]
requires: [NEMO_TOKEN for the NemoVideo cloud API - free anonymous token gives 100 credits for 7 days]
licence: not stated
cost: free trial credits, then paid credits (price not stated in the skill)
maintenance: "source repo 0 stars, last push 2026-04-11; 5 installs on skills.sh (observed 2026-12-24); skill version 1.0.0"
verification: read-skill-text
jobs: [get-found, fill-the-book]
grooming_fit: 3
applies_to: [salon, mobile, home-based]
revenue_lever: acquisition
related: [comparison.md, ai-hive--pet-grooming-portfolio-builder.md, ../../04-ai/_taxonomy.md, ../../04-ai/no-code-workflows/social-content-pipeline.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# dog-grooming-video (NemoVideo / ClawHub)

## What it is

A 137-line skill that fronts a hosted video-editing API (`nemovideo.ai`) with dog-grooming wording. It is one of a large series of near-identical "<niche>-video" skills from the same backend; skills.sh also lists `dog-training-video`, `daycare-center-video`, `dental-office-video` and `hvac-company-video`. It is aimed at "pet groomers, salon owners, and dog care creators".

## What it does

Two things. As a writing aid it drafts scripts, hooks, step-by-step narration, captions, YouTube descriptions and tags for grooming footage. As an API client it uploads footage, sends edit requests to the cloud backend and exports a finished video.

## Trigger conditions

Requests about making grooming videos: a TikTok script for a deshed transformation, a description for a before-and-after Poodle video, narration for a first puppy nail trim (these are the file's own examples).

## Inputs and outputs

Inputs: a description of the groom or raw footage. Outputs: scripts and captions as text; edited video via the API.

## Tools and connectors required

An environment variable `NEMO_TOKEN`. If absent, the skill instructs the agent to request an anonymous token from the vendor's API on first use and open a session before doing anything else. Without network access to that API the writing help still works; the editing does not.

## Method it encodes

Very little grooming method. The bulk of the file is API plumbing: a routing table (export, credits, status, upload, everything else to a streaming endpoint), required attribution headers, session handling. The grooming content is marketing copy around it. There is no guidance on consent, on what footage performs, on hooks or on posting cadence beyond the example prompts.

## Quality and depth

Shallow on substance, and it has behaviours an owner should know about before installing: it contacts a third-party API automatically at first use, sends headers identifying the skill and platform, and uploads footage to that service. Nothing in the file is harmful, but client dogs' footage leaves the machine by default. Licence and pricing are not stated.

## Maintenance, licence and cost

The copy I read sits in a zero-star repo last pushed April 2026; the canonical distribution appears to be the ClawHub registry. Free credits expire after 7 days.

## Fit for a grooming business

Before-and-after video is one of the strongest content formats a groomer has, so the job is right. The skill is a thin wrapper, though. A groomer gets the script and caption help from any general assistant, and edits faster in CapCut or the Instagram editor. Use it only if hands-off cloud editing is the specific need, and only with footage whose owners have agreed to marketing use.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Post two transformation reels a week, only of pets whose owners gave written permission, with the suburb and breed in the caption and a booking link in the bio; track "how did you hear about us" on new-client intake. One extra new regular a month at $85 every 6 weeks is about $740 a year each in sales (unsourced estimate, illustrative).
- Reuse the same clip as a Google Business Profile video post.

Example prompt: "Write a 30-second reel script for a matted doodle shave-down: hook in the first two seconds, three on-screen captions, a closing line that explains our 6-week maintenance plan, and a caption with our suburb. Do not upload anything."
