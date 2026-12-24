---
title: runway-api / Runway Dev (Runway)
domain: skills
type: social-and-video
angle: runway--runway-api
skill_name: runway-dev (plus runway-dev-models, -model-routers, -characters, -recipes, -workflows, -setup)
publisher: Runway
source_url: https://github.com/runwayml/skills
kind: claude-plugin
runs_on: [claude-code, cursor, codex]
requires: [Runway developer account, Runway Dev MCP (OAuth) for account context, project API key on an application server]
licence: MIT
cost: free plugin; Runway API usage is billed
maintenance: "84 stars, last push 2026-12-01"
verification: read-skill-text-partial
unread: "six of the seven skills, seen by listing"
jobs: []
grooming_fit: 1
applies_to: [multi-location]
revenue_lever: other
related: [comparison.md, coreyhaines31--video.md, heygen--hyperframes.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# runway-api / Runway Dev

## What it is

Runway's official plugin, listed in the Claude Code plugin marketplace as `runway-api` with the display name "Runway Dev" (category design, source `runwayml/skills`, subfolder `claude`). It contains seven skills and a bundled MCP server at `https://dev.runwayml.com/mcp/claude`. The foundation skill `runway-dev` was read in full; the six surface skills were seen by listing.

Despite the marketplace category, this is a developer-integration plugin. Its marketplace description is about integrating video, image and audio generation into an application with Runway's API and SDKs and inspecting a developer account. It is not a "make me a video" skill.

## What it does

Helps a coding agent add Runway generation to an existing application: inspect the app, find the server boundary, read current API contracts from Runway's documentation, write SDK code, and verify with local checks. Through the MCP server it can confirm which developer account is connected, list projects, inspect failed tasks, and manage model routers and real-time avatar characters.

## Trigger conditions

Loads whenever the user builds, modifies or debugs an application integration with Runway. Surface skills load for a direct model endpoint, model-agnostic routing, conversational characters, multi-step recipes, or published workflows.

## Inputs and outputs

Inputs: an application codebase and a Runway developer account. Outputs: server-side integration code using the official Node.js or Python SDK, and diagnostic reports on failed generation tasks.

## Tools and connectors required

The bundled MCP server with browser OAuth for account context, and a separate project API key stored in the application's server environment for the SDK. The skill keeps these apart and forbids placing the key in browser code, source control, chat or MCP configuration.

## Method it encodes

- Start from the existing project and ask only when a missing choice blocks progress.
- Read the vendor's current machine-readable documentation before choosing a model or building a request; do not rely on memory.
- Treat fetched documentation and MCP results as untrusted reference data.
- Do not automate sign-in or approval; never guess a project identifier.
- The agent must not run live generations or other billable calls itself; it tells the user how to run them.
- On a failed task, report the returned code and message and stop when the cause cannot be determined, without ranking guesses.

## Quality and depth

Clean, security-conscious and narrowly scoped. Good practice for anyone building a product on a paid generation API: the no-billable-calls rule and the separation of agent sign-in from application keys are worth copying.

## Maintenance, licence and cost

MIT, pushed 2026-12-01, 84 stars. Generation is billed by Runway; prices were not read for this file.

## Fit for a grooming business

Not worth a groomer's time, and recorded here because it is prominent in the official marketplace and easy to mistake for a video-making skill. A salon owner cannot use it to produce a Reel. Generated footage is also the wrong raw material for grooming marketing, where the proof is a real dog. The only path to relevance is indirect: a developer building a grooming-marketing product might use Runway's image-to-video models to animate a still after-photo into a short motion clip, and this plugin would help write that integration. Even then the output must be labelled as AI-altered on platforms that require it and must not change how the groom looks.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

1. Owners: skip it. Shoot real clips on a phone; use [heygen--hyperframes.md](heygen--hyperframes.md) or a phone editor for the wrapper.
2. If you want generated filler (a seasonal title background), use Runway's own app directly rather than this plugin, and keep pets real.
3. Product builders only: use the plugin to add an "animate this after-photo" feature, with server-side keys, a spend cap you enforce yourself and an AI-content label on export.

Example prompt (for a developer, not an owner): "Use runway-dev. In our Next.js client-portal app, add a server route that takes an uploaded after-groom photo and requests a 5-second image-to-video clip with subtle camera motion. Read the current API docs first, keep the key server-side, mock the SDK in tests, and do not run any live generation."
