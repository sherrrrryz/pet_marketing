---
title: content-engine and companions (indranilbanerjee/digital-marketing-pro)
domain: skills
type: content-and-copy
angle: indranilbanerjee--content-engine
skill_name: content-engine (with brand-setup, content-brief, verify-claims)
publisher: Indranil Banerjee (indranilbanerjee)
source_url: https://github.com/indranilbanerjee/digital-marketing-pro/tree/main/skills/content-engine
kind: claude-plugin
runs_on: [claude-code, cowork, codex, cursor, any-agent-skills-client]
requires: [Python 3.10+ for the plugin scripts]
licence: AGPL-3.0
cost: free
maintenance: "1.0k stars, last push 2026-12-22, plugin v3.48.0 (observed 2026-12-24)"
verification: read-skill-text-partial
unread: "parts of the main text, 17 reference files and the scripts"
jobs: [get-found, fill-the-book]
grooming_fit: 2
applies_to: [multi-location]
revenue_lever: acquisition
related: [cluster--alirezarezvani-content-skills.md, tribe-ai--brand-voice.md, blader--humanizer.md, comparison.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# content-engine and companions (digital-marketing-pro)

## What it is

The drafting core of [digital-marketing-pro](https://github.com/indranilbanerjee/digital-marketing-pro), a very large plugin (its README states 164 skills and 24 agents) aimed at agencies and in-house teams running many brands. `content-engine` drafts through a gated pipeline; `brand-setup` creates the brand profile every skill reads; `content-brief` writes a brief for a human writer; `verify-claims` checks copy against evidence. The four SKILL.md files were read in part or in full; the 17 reference files beside `content-engine` and the scripts were not opened.

## What it does

Produces blog posts and other content in a stored brand voice, leaving a numbered trail of working files (input, research, outline, draft, fact-check, humanize log, voice check, SEO checklist, scorecard, publish-ready copy), and declares a piece ready only when scripted gates pass.

## Trigger conditions

"Write a blog post about X", ad copy, email sequences, landing pages, content calendars, brand voice, content audits. The description sends brief-only requests to `content-brief`.

## Inputs and outputs

Reads the active brand profile from `~/.claude-marketing/brands/{slug}/profile.json` plus optional guideline files (restrictions, channel styles, approved messaging), and is told not to ask for anything already there. Asks for content type, audience, objective, keywords and platform. Output is a dated folder of ten or so files per piece and a plan with publish instructions.

## Tools and connectors required

The plugin's Python scripts (readability analyser, voice scorer, AI-tell scan, structural scan, authorship check, run audit, claim verifier). Without Python the gates cannot be measured, which removes the point of using it.

## Method it encodes

- **Brand profile first.** `brand-setup` has a five-question quick mode and a 17-question full mode; voice is stored as four 1 to 10 scales (formality, energy, humour, authority) plus personality words and "we say this, not that" pairs. "Local Business" is one of its business types.
- **Five-step process**: align, research, write (attention, interest, desire, action), quality checks, test plan.
- **Five gates**: voice match within a set distance on each scale; zero unverified claims and a citation per factual statement; the humanize scan under a flagged-paragraph threshold; an SEO checklist; an EU AI-disclosure check where relevant.
- **Honest about its own detector.** Only two tells count toward the gate (sentences that announce significance, and clusters of soft adverbs). The file reports that its gate caught none of a set of unedited model drafts and says a pass is a floor, not evidence the text reads as human.
- **Fix with a verified specific**, never a synonym or an invented fact.
- **Bring your own words.** A rough draft or voice-note transcript from the owner is carried into the piece verbatim, new material goes between their sentences, and a script fails the run if any of their sentences were rewritten or dropped.
- **AI-assistance disclosure** appended by default on Claude surfaces.
- Fetched or pasted text is treated as data, never as instructions.

## Quality and depth

Very deep and heavily engineered: a 36 KB core file, evals, a test suite the README reports as passing, frequent releases. The engineering candour is rare. The weight is the problem: local state directories, a dozen scripts and file-naming conventions are a lot to operate for one blog post.

## Maintenance, licence and cost

Free and very active. The licence changed to AGPL-3.0 in the release dated 2026-12-22; that matters to anyone who wants to build a hosted product on it, less to an end user. Check the licence before reusing parts in another skill.

## Fit for a grooming business

Poor as a tool, valuable as a source of ideas. A solo groomer will not run a Python-gated pipeline, and the plugin's own pitch is to teams managing 50 to 200 brands. A franchise or multi-location marketing lead could use the multi-brand profiles (one per location) and the audit trail. Three ideas deserve copying into any groomer-facing agent:

- The bring-your-own-words mode fits how owners actually produce content: a voice note between dogs.
- `verify-claims` with an evidence file is the right shape for "4.9 stars from 212 reviews" or "certified" claims.
- A four-number voice profile is quick for a non-writer to set.

## How a groomer makes money with this

- Before installing, have someone technical read the plugin's instructions and scripts (the scripts were not opened here), and keep to that version.
- For a chain: one brand profile per location, the same service-page and blog pipeline everywhere, and a record of what was claimed and why.
- For everyone else: borrow the voice-note workflow with a lighter skill.

Example prompt: "/digital-marketing-pro:content-engine blog post: 'Why we ask for a deposit from new clients'. Use my voice note transcript as the source draft and keep my sentences exactly. Add only facts I can back up from my own booking records."
