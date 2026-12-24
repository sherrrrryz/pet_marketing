---
title: brand-voice plugin (Tribe AI, in Anthropic knowledge-work-plugins)
domain: skills
type: content-and-copy
angle: tribe-ai--brand-voice
skill_name: brand-voice (discover-brand, guideline-generation, brand-voice-enforcement)
publisher: Tribe AI (partner-built, hosted by Anthropic)
source_url: https://github.com/anthropics/knowledge-work-plugins/tree/main/partner-built/brand-voice
kind: claude-plugin
runs_on: [cowork, claude-code]
requires: [Notion / Google Drive / Confluence / Box / SharePoint connector for discovery (optional for the other two skills)]
licence: MIT
cost: free (needs a paid Claude plan)
maintenance: "plugin v1.1.0; folder last commit 2026-06-02; host repo 38.6k stars (observed 2026-12-24)"
verification: read-skill-text-partial
unread: "no record of reading its six reference files"
jobs: [fill-the-book]
grooming_fit: 3
applies_to: [salon, multi-location]
revenue_lever: other
related: [anthropic-marketing--brand-review.md, arnabbagxd--brand-voice.md, comparison.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# brand-voice plugin (Tribe AI)

## What it is

A three-skill plugin built by the consultancy Tribe AI as a Cowork launch partner and published in the `partner-built/` folder of [anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins/tree/main/partner-built/brand-voice). It finds a company's scattered brand material, distils it into a guideline file an AI can follow, and then writes against that file.

## What it does

- `discover-brand`: searches connected document and conversation platforms for style guides, decks, templates and transcripts, ranks the sources and reports conflicts and open questions.
- `guideline-generation`: turns a discovery report, uploaded documents, call transcripts or plain description into structured voice guidelines with confidence scores.
- `brand-voice-enforcement`: loads the guidelines and applies them to any content request, then explains the brand choices it made.

## Trigger conditions

Slash commands (`/brand-voice:discover-brand`, `:generate-guidelines`, `:enforce-voice`) or phrases such as "find our style guide", "create a style guide", "write in our voice", "this doesn't sound on-brand". The enforcement skill's description also claims ordinary writing requests (an email, a proposal, a LinkedIn post), so once installed it tends to sit in front of all drafting.

## Inputs and outputs

Discovery needs at least one connected document store and stops outright if none is connected. Generation accepts PDFs, decks, Word files, markdown, transcripts or direct answers. The output is a guideline file saved to `.claude/brand-voice-guidelines.md` only after the user approves it; enforcement reads that file, the current session, or pasted guidelines, in that order.

## Tools and connectors required

The bundled `.mcp.json` lists Notion, Atlassian, Box, Figma, Gong and Granola. Only discovery depends on them. A business with no such tools can skip discovery and feed generation a handful of documents or a description.

## Method it encodes

- **"We Are / We Are Not" table** as the anchor of the voice, each row backed by evidence from sources.
- **Voice constants versus tone flexes**: personality and values stay fixed; formality, energy and technical depth vary by context, set out in a tone-by-context matrix.
- **Confidence scoring**: high needs three or more corroborating sources, low means a single source or an inference.
- **Open questions** instead of silent guesses when documents conflict or stated voice differs from practised voice, each with a recommended answer to confirm or override.
- Enforcement settings include a strictness level (strict, balanced, flexible) and whether to always explain choices.
- Heavy parsing is delegated to bundled sub-agents (document analysis, conversation analysis, content generation, quality assurance).

## Quality and depth

Deep and well engineered for its audience: three skills of 5 to 7 KB each, seven reference files, five agents, a settings template. The orientation step, the hard stop when no document store is connected and the approval-before-save rule show care. The examples are enterprise sales (cold email to a VP, enterprise proposal).

## Maintenance, licence and cost

MIT, copyright Tribe AI. Last changed in June 2026, so slower-moving than the Anthropic-authored plugins beside it. Free.

## Fit for a grooming business

Mixed. The discovery skill assumes a company with Confluence pages and recorded sales calls; a salon has neither, and should skip it. The other two transfer well: a groomer can paste their best five Google review replies, a welcome text and the About page into `guideline-generation` and get a "we are / we are not" table grounded in how they already write, then let enforcement apply it. This suits a multi-location operator or a salon with front-desk staff writing on the owner's behalf more than a solo groomer, for whom [anthropic-marketing--brand-review.md](anthropic-marketing--brand-review.md) or [arnabbagxd--brand-voice.md](arnabbagxd--brand-voice.md) is lighter. The sales-outreach framing is baggage.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Remove client names, pet names and phone numbers from every sample before you paste it.
- Capture the owner's voice from real writing once, so every location's pages, policies and replies read as one business; consistency supports premium pricing across sites.
- Use the open-questions list to settle tone decisions (how firm to be on no-shows, whether to use emoji) once instead of in every message.

Example prompt: "/brand-voice:generate-guidelines from these: my About page, ten review replies I wrote, and my new-client welcome text. We are a two-location grooming salon. Keep it to one page and flag anything where my writing is inconsistent."
