---
title: remotion-best-practices (Remotion Agent Skills)
domain: skills
type: social-and-video
angle: remotion--remotion-best-practices
skill_name: remotion-best-practices
publisher: Remotion (remotion-dev)
source_url: https://github.com/remotion-dev/skills
kind: skill-pack
runs_on: [claude-code, codex, cursor, any-agent-skills-client]
requires: [Node.js, a Remotion project, React and TypeScript]
licence: not stated for the skills repo; Remotion itself has a custom licence (free for individuals and organisations of up to 3 people, company licence above that)
cost: free for a business of 3 people or fewer; paid company licence otherwise
maintenance: "remotion-dev/skills 10.1k stars, last push 2026-12-21, skill version 4.0.551; remotion-dev/remotion 81.2k stars, last push 2026-12-24"
verification: read-skill-text-partial
unread: "no record of reading its 83 reference files or four scripts"
jobs: [fill-the-book]
grooming_fit: 2
applies_to: [multi-location]
revenue_lever: acquisition
related: [comparison.md, heygen--hyperframes.md, coreyhaines31--video.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# remotion-best-practices (Remotion Agent Skills)

## What it is

The official Agent Skills for Remotion, the framework for making video with React components. One router skill, `remotion-best-practices`, points to sub-references that load on demand: creating a video or project, markup rules, captions (display, import subtitle files, transcribe), maps, multimedia operations, interactivity, timeline markers, Studio, rendering, building video applications, documentation lookup, element libraries and licensing. Installed with `npx remotion skills add`, `npx skills add remotion-dev/skills` or the GitHub CLI.

## What it does

Guides an agent to write correct Remotion code, open the Studio preview for the user, add captions and render an MP4. It also covers building products on Remotion (embedded player, server rendering) and helps a user buy a licence.

## Trigger conditions

The router is described simply as the entry point for all Remotion skills. Each sub-reference names its trigger: creating a new video, writing markup, working with captions, maps, launching Studio, rendering, licensing questions.

## Inputs and outputs

Inputs: a request and the user's assets inside a Remotion project. Outputs: React and TypeScript source files, a running Studio preview, and a rendered video when asked.

## Tools and connectors required

Node.js and a Remotion project. The licence reference mentions a Remotion MCP server at `remotion.dev/mcp` used for purchasing a licence, and says the Studio exposes tools to browsers that support in-page MCP. Without a development environment the skill does nothing.

## Method it encodes

- Preserve user changes: only touch what was requested, explain dependency or configuration changes first, and assume surprising edits made outside the conversation were intentional.
- Open the Studio preview once the project runs so the user can steer.
- Render only when the user is explicit about wanting the file; prefer the preview's own render interface.
- Route by task to a narrow reference so the agent loads little at a time.
- Licensing is treated as part of the job: the skill states the free threshold, links the terms, requires showing licence terms and getting agreement before any purchase call, and hands the user a checkout link.

## Quality and depth

A lean router with deep references, version-locked to the framework release (4.0.551), which keeps it current. It is entirely about using the framework correctly. It holds no marketing guidance and no social-format presets in the router text that was read.

## Maintenance, licence and cost

Very active: the skills repo was pushed three days before observation and the framework on the day. The skills repository shows no licence file through the GitHub API. Remotion's own licence, as summarised in the skill, is free for individuals and organisations with a headcount of up to three and requires a paid company licence beyond that; company pricing was not read and is not quoted.

## Fit for a grooming business

Low for owners. Remotion expects someone comfortable with React and TypeScript, which no groomer should have to be. An agent can write the code, but debugging a React video project is harder than adjusting an HTML file, so [heygen--hyperframes.md](heygen--hyperframes.md) is the easier code-rendered route for the same before/after template, and it has no headcount licence. Remotion earns a place only where volume and data are real: a chain or a grooming-software vendor generating a personalised "your dog's year in grooms" video for thousands of clients, or automatic report-card clips from appointment data. Note the licence: a solo groomer or a three-person salon is free; a ten-person salon is not.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

1. Solo and small salons: skip; use a phone editor or HyperFrames.
2. Chains with a developer: build one data-driven composition that takes pet name, before and after photos and location, and render per appointment as a shareable clip for the owner to post. Owner-posted clips are free reach to their local friends.
3. Software builders: use the application reference to embed a player in the client portal and render on demand.
4. Confirm headcount against the licence before commercial use.

Example prompt: "Use the Remotion skills. Create a 1080x1920 composition 'GroomReveal' that takes props petName, breed, beforeImage, afterImage and salonName, shows a 3-second before, a wipe, a 4-second after and an end card. Open Studio so I can preview. Do not render until I say so, and tell me whether my 6-person company needs a licence."
