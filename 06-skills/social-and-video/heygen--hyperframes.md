---
title: hyperframes (HeyGen HyperFrames plugin)
domain: skills
type: social-and-video
angle: heygen--hyperframes
skill_name: hyperframes (with hyperframes-cli, media-use, slideshow and others)
publisher: HeyGen
source_url: https://github.com/heygen-com/hyperframes
kind: claude-plugin
runs_on: [claude-code, codex, cursor, any-agent-skills-client]
requires: [Node.js, FFmpeg for rendering, optional free HeyGen sign-in for music and asset catalog, HeyGen credits for generated media]
licence: Apache-2.0
cost: free and open source; generated voice, avatar and video use HeyGen credits
maintenance: "113.1k stars, last push 2026-12-24, plugin version 0.10.68"
verification: read-skill-text-partial
unread: "every skill except the core, media-use and slideshow, plus reference files"
jobs: [fill-the-book]
grooming_fit: 3
applies_to: [salon, multi-location]
revenue_lever: acquisition
related: [comparison.md, remotion--remotion-best-practices.md, coreyhaines31--video.md, heygen--heygen-skills.md, ../../01-marketing/_taxonomy.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# hyperframes (HeyGen HyperFrames)

## What it is

HyperFrames is HeyGen's open-source framework for making video from HTML: the agent writes HTML, CSS and a paused animation timeline, and the tool renders it frame by frame to MP4. It is listed in the official Claude Code plugin marketplace as `hyperframes` (category design). The plugin's `skills/` folder holds the core `hyperframes` skill (83 lines, read first), `hyperframes-cli`, `hyperframes-registry`, `media-use`, `slideshow`, `style-sampling`, `reverse-any-video`, `remotion-to-hyperframes`, `figma` and a community skill. The core, `media-use` and `slideshow` skills were read for this file.

## What it does

Produces finished video files: title cards, captions and overlays on real footage, vertical clips, explainers, charts, launch films. `media-use` finds or generates music, sound effects, images, voiceover, transcripts, background removal and colour grades. A Studio preview lets a person adjust the same files the agent wrote.

## Trigger conditions

The core skill says to read it first for any request to make, edit, animate or render a video with HyperFrames. `media-use` loads for any media need, including footage that looks dark, flat or dull. `slideshow` loads when the person wants a live deck instead of a rendered file.

## Inputs and outputs

Inputs: a brief, plus the user's own footage, photos, logo and fonts placed in `assets/`. Outputs: an editable project (`index.html` and scene files) and, after approval, an MP4. Default canvas is 1920x1080 at 30 frames per second; vertical must be asked for.

## Tools and connectors required

Node.js to run the CLI and FFmpeg to render. Without a HeyGen sign-in, local tools still cover text-to-speech, transcription and background removal. The skill tells the agent to inform the user once that it sends a usage note to HyperFrames and to skip it if the user says no.

## Method it encodes

- A twelve-rule render contract so every render is identical: every timed element declares start and duration, one paused timeline per composition, no clocks, random values or network calls, no direct media playback control.
- Keep it editable: one scene per file, copy and brand colours as variables, content inside a 90% safe area and captions inside 80%.
- A work loop: read the user's stored preferences, check the environment, propose three different storylines in words for longer films, write a numeric spec, run an automated check, take review snapshots, and render only when the person approves the preview or asks for the file.
- Build what was asked: no voiceover, captions or new aspect ratio unless requested.
- Media: offer fixes once (for example text with no voiceover) and never add silently; logos are fetched, never redrawn; colour treatment goes through the tool, not CSS filters.

## Quality and depth

Deep and exacting, written as a contract with a linter behind it. For a developer or an agent it is the most rigorous video skill reviewed. It is a production system, not a marketing skill: it has no view on what makes a grooming Reel work.

## Maintenance, licence and cost

Apache-2.0, extremely active (pushed on the day of observation, 113.1k stars as reported by GitHub). Free to use; HeyGen-generated voice, avatars and video draw on credits, with a small free allowance described in `media-use` (3 minutes a month of one voice model).

## Fit for a grooming business

A fit for the template job, not the daily-shoot job. A groomer's raw material is phone photos and clips; HyperFrames can wrap them in a consistent branded frame (logo sting, before/after wipe, pet name, captions, booking end card) that is built once and re-rendered with new media variables. That needs a computer with Node.js and an agent that can run commands, so it suits a salon with a desktop and Claude Code or Cowork, or a chain's marketer, more than a mobile groomer working from a van. It cannot run from a phone. Apache licensing means no fee at any headcount, unlike Remotion.

## How a groomer makes money with this

Use only photos and clips whose owners gave written permission to post them. Check what the plugin may run and send out before you allow it.

1. Have the agent build one 9:16 project: before photo, wipe to after photo, 8-second clip, pet name and breed as variables, captions inside the safe area, end card with booking link.
2. Each day, drop three files in `assets/` and ask for a re-render with the new names.
3. Add captions from the tool's transcription when you talk over the clip.
4. Batch a week of renders on Sunday and queue them with [buffer--buffer-mcp.md](buffer--buffer-mcp.md).
5. Reuse the same template for a monthly "ten transformations" compilation.

Example prompt: "Use hyperframes. Build a reusable vertical 1080x1920, 15-second before/after template: 2s logo sting in teal, before photo for 3s, wipe to after photo for 4s, then my 5-second clip, pet name and breed as text variables, end card 'Book online — link in bio'. No voiceover. Show me the Studio preview before rendering."
