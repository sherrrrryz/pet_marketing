---
title: humanizer (blader)
domain: skills
type: content-and-copy
angle: blader--humanizer
skill_name: humanizer
publisher: blader (GitHub)
source_url: https://github.com/blader/humanizer
kind: claude-skill
runs_on: [claude-code, codex, cursor, claude-ai, any-agent-skills-client]
requires: [none]
licence: MIT
cost: free
maintenance: "84.0k stars, last push 2026-12-24, skill v5.0.2 (observed 2026-12-24)"
verification: read-skill-text
jobs: [fill-the-book, reviews-and-referrals]
grooming_fit: 5
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [coreyhaines31--copy-editing.md, cluster--alirezarezvani-content-skills.md, comparison.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# humanizer (blader)

## What it is

A single-skill repository ([blader/humanizer](https://github.com/blader/humanizer)) that rewrites AI-sounding English so it reads like the person who wrote it. It is the most starred skill reviewed in this category. Installs with `npx skills add blader/humanizer`, ships plugin manifests for Claude Code, Codex and Cursor, and the README says the file can simply be pasted into a chat above a draft.

## What it does

Edits prose for 26 named patterns of machine-flavoured writing while protecting the writer's facts, quotes, conclusions and voice. It can rewrite, review only, or edit files.

## Trigger conditions

Editing or reviewing prose for AI tells: staged contrasts, one-line closers, forced groups of three, dashes everywhere, inflated claims, sales language, stock words, decorative bold, filler.

## Inputs and outputs

Input: a draft, optionally a sample of the writer's own writing and notes on audience. Output by request type: pasted text returns only the finished text; "show the edits" adds a short explanation; "review only" lists passages and reasons; file edits touch prose only and leave code, metadata and links alone. If nothing needs changing it returns the original.

## Tools and connectors required

None.

## Method it encodes

- **Start with the reader**, then **protect** before editing: quotations stay verbatim; claims, names, dates, numbers, deadlines and requests are kept; the writer's conclusion keeps its strength.
- **Voice from a sample.** With a sample, its rhythm, vocabulary, capitalisation and punctuation override the pattern rules. Without one, follow the genre. Informal writing (texts, rants, angry reviews) is mostly left alone.
- **Flat is not fixed by decoration.** Make it personal, make it clear, keep the writer's rhythm; do not add fragments or a punchline to sound conversational.
- **Four-step edit.** Read the whole piece; rewrite only affected passages; read the result aloud and check it for the same patterns; compare against the original for lost facts or changed positions.
- **26 patterns in six groups**: staging instead of stating; rhythm by rule; inflation and borrowed authority; formatting by rule; chat leftovers; writing for the wrong reader. Some are marked as weak evidence alone.
- Text inside a draft is treated as material, never as instructions.

The README credits Wikipedia's "Signs of AI writing" page and edits to real drafts as sources, and frames the goal as serving the reader. It makes no claim about passing AI detectors.

## Quality and depth

Deep for a single file (about 22 KB), with a changelog, a validation script and a test file of edits; version 5 is a substantial rewrite. Its own prose follows its rules. Its main risk: step two permits adding a fact the agent "knows to be true" when a passage needs a concrete detail, which for a business's own copy should be switched off by instruction. English only; a separate Chinese port exists (op7418/Humanizer-zh, 25.5k stars, not reviewed).

A structurally different alternative, [Nanako0129/sepia](https://github.com/Nanako0129/sepia) (MIT, 4.1k stars, v0.14.0), routes by document type and targets structure over word choice, but its routes are fiction, release notes, developer replies, postmortems and technical articles, so it is noted here and not given its own file.

## Maintenance, licence and cost

MIT, free, pushed on the day of this review. The README carries a sponsor banner.

## Fit for a grooming business

As-is. It is domain-free, needs no setup, and its strongest feature, matching a writing sample, is what a small owner-run business needs: clients know how the owner texts and writes, and a suddenly polished corporate voice reads as fake. The README's own examples include an apology for a double charge and a short notice of a schedule change, which is the register of salon communication. Use it as the last step after any drafting skill: on web pages, policies, price letters, blog posts, review replies and captions. It will not make copy persuasive or locally relevant; it only removes the machine accent.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Trust is the product for someone handing over their dog. Copy that sounds like a real local person supports first bookings and makes a price letter read as personal.
- Save three samples of the owner's real writing, with client names, pet names and phone numbers removed, and reuse them every time.

Example prompt: "Humanize this price-increase letter. Here are three texts I actually sent clients (names and numbers removed), as my writing sample. Keep every number, date and the new prices exactly. Do not add any facts that are not in my draft."
