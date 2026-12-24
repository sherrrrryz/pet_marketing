---
title: video (coreyhaines31/marketingskills)
domain: skills
type: social-and-video
angle: coreyhaines31--video
skill_name: video
publisher: Corey Haines (coreyhaines31)
source_url: https://github.com/coreyhaines31/marketingskills/blob/main/skills/video/SKILL.md
kind: skill-pack
runs_on: [claude-code, claude-ai, cowork, codex, cursor, gemini-cli]
requires: [none to plan; API keys or MCP for HeyGen, Runway, Veo etc. to generate; Node.js for Remotion or HyperFrames]
licence: MIT
cost: free skill; generation tools are metered
maintenance: "68.2k stars, last push 2026-12-22, skill version 2.4.9"
verification: read-skill-text-partial
unread: "no record of reading its four reference files"
jobs: [fill-the-book]
grooming_fit: 3
applies_to: [salon, mobile, multi-location]
revenue_lever: acquisition
related: [comparison.md, coreyhaines31--social.md, heygen--hyperframes.md, remotion--remotion-best-practices.md, heygen--heygen-skills.md, runway--runway-api.md, ../../01-marketing/_taxonomy.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# video (coreyhaines31/marketingskills)

## What it is

The video-production skill in Corey Haines' `marketingskills` pack: a 371-line `SKILL.md` with four references (AI video prompting, code-rendered product films, edit anatomy, product-demo recording). It is a decision guide and tool map, not a renderer. It runs in any Agent Skills client.

## What it does

Helps the agent choose a production route and then execute it: programmatic video (Remotion or HyperFrames), AI-generated footage (Veo, Runway, Kling, Seedance and others), AI avatars (HeyGen, Synthesia), or editing and repurposing (Descript, Opus Clip, CapCut). It writes prompts for video models and scaffolds code for templated video.

## Trigger conditions

Loads when the user wants to create video with AI tools or code, asks which approach to use (screen recording, avatar, generated, templated), or wants a repeatable way to make videos. What to post goes to `social`; video ads go to `ad-creative`.

## Inputs and outputs

Asks for video type, platform, length, whether a presenter is needed, existing footage and assets, one-off versus template, tech stack, API keys and budget. Outputs: a recommended approach with reasons, model prompts in a subject + action + camera + style + mood pattern, shot lists, and starter code for Remotion or HyperFrames.

## Tools and connectors required

None for planning. To produce anything it needs the chosen tool: the HeyGen MCP server for avatars, a model API for generated footage, Node.js for code-rendered video. Without them it returns a plan and prompts.

## Method it encodes

- A four-way choice table keyed to the job, not the tool: templated and repeatable goes to code; footage you cannot film goes to a model; a presenter without filming goes to an avatar; long recordings go to clipping tools.
- A dated model table (checked 2026-11-19 by the author) with clip lengths and access routes, and an explicit warning that it goes stale within months.
- Plan a 30-second video as several short shots; do not ask models for readable on-screen text.
- AI generation versus stock: generation for an exact imagined scene and consistent style; never for recognisable real places or specific products.
- Avatars suit recurring updates, multilingual versions and personalised outreach; the skill says authentic founder content should be filmed by the person.

## Quality and depth

Medium-deep and honest about uncertainty. Strong on tool selection; thin on the thing a groomer actually needs, which is editing real phone footage of a real dog. Editing gets one table row and tool names. Examples are product demos and changelog films.

## Maintenance, licence and cost

MIT, free, same repo signals as the rest of the pack (68.2k stars, pushed 2026-12-22). Downstream tools are paid: the skill's own table lists HeyGen's free tier at 3 watermarked videos a month.

## Fit for a grooming business

Useful as a router, mostly for what not to do. Grooming video sells because the dog and the transformation are real, so AI-generated footage and stock avatars are the wrong default, and the skill itself says so for founder content. What transfers: the templated route (a branded before/after reveal with the salon's colours, built once in HyperFrames and re-rendered with new photos), a consent-recorded owner avatar for routine announcements, and the short-shot planning discipline. Solo and home-based groomers without a laptop workflow will get more from a phone editor than from anything here.

## How a groomer makes money with this

Before installing, have someone read the instructions and any scripts, and keep that exact version. Use only photos and clips whose owners gave written permission to post them.

1. Ask the skill which route fits "two phone photos and a 15-second clip from every groom, posted daily". Expect: film real, template the wrapper.
2. Have the agent build one 9:16 before/after template (logo sting, split reveal, pet name, "Book: link in bio" end card) using [heygen--hyperframes.md](heygen--hyperframes.md).
3. Re-render it each day with new photos instead of editing from scratch.
4. Use generated footage only for non-pet filler (seasonal title cards), and label it where platforms require.

Example prompt: "Use the video skill. I am a mobile groomer with an iPhone and no editing skills. I take a before photo, an after photo and a 10-second clip per dog. Recommend the cheapest repeatable way to turn those into one Reel a day, list the tools, and tell me what I should never generate with AI."
