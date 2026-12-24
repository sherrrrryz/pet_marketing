---
title: doc-coauthoring (anthropics/skills)
domain: skills
type: content-and-copy
angle: anthropic-skills--doc-coauthoring
skill_name: doc-coauthoring
publisher: Anthropic
source_url: https://github.com/anthropics/skills/tree/main/skills/doc-coauthoring
kind: claude-skill
runs_on: [claude-ai, claude-code, claude-api]
requires: [none]
licence: not stated (no licence file in the skill folder; repo README says many skills are Apache-2.0)
cost: free (example skills are available on paid Claude plans)
maintenance: "repo 211k stars, last push 2026-12-22 (observed 2026-12-24)"
verification: read-skill-text
jobs: [raise-prices-and-upsell]
grooming_fit: 3
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: pricing
related: [anthropic-skills--internal-comms.md, coreyhaines31--copy-editing.md, comparison.md, ../../03-pet-marketing/price-increases-and-communication/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# doc-coauthoring (anthropics/skills)

## What it is

A workflow skill in [anthropics/skills](https://github.com/anthropics/skills/tree/main/skills/doc-coauthoring) that walks a person through writing a substantial document with the agent in three stages. It was written for specs, proposals and decision documents, but the process is content-neutral.

## What it does

Guides context gathering, builds the document section by section through brainstorm, curate, draft and refine loops, then tests the finished text on a reader with no context to find what is unclear.

## Trigger conditions

The user says they want to write a doc, proposal, spec or decision document, or is plainly starting a large writing task. The skill offers the workflow and lets the user decline and work freeform.

## Inputs and outputs

Input is a brain-dump: the user answers five framing questions (document type, audience, desired effect on the reader, template, constraints) and then unloads everything they know in any order. Output is the finished document as an artifact or a markdown file, edited in place with targeted replacements instead of reprints.

## Tools and connectors required

None. Connectors for chat and document storage are used if present. Sub-agents, where available, run the reader test automatically; in a plain chat window the skill tells the user to open a fresh conversation and run the test by hand.

## Method it encodes

- **Stage 1, context.** Ask the framing questions, invite an unstructured dump, then ask five to ten numbered clarifying questions the user can answer in shorthand. Move on only when the agent can discuss trade-offs without needing basics explained.
- **Stage 2, structure and refinement.** Agree the sections, create a scaffold with placeholders, and start with the section that has the most unknowns. For each: clarifying questions, five to twenty candidate points, the user says keep, remove or combine, a gap check, a draft, then surgical edits. After three rounds with no real change, ask what can be cut. Near the end, re-read the whole thing for contradictions, redundancy and filler.
- **Stage 3, reader testing.** Predict five to ten questions a real reader would ask, give the document and each question to a fresh instance, and see whether it answers correctly. Also ask it what is ambiguous and what knowledge the document assumes. Fix and repeat until the fresh reader stops surfacing gaps.
- The user is asked to describe changes instead of editing directly, so the agent learns their preferences for later sections.
- Closing advice: the author owns the document and should verify facts and links.

## Quality and depth

Medium to deep (about 15 KB, single file). It is all process and no domain content, which is its strength: the reader test is the most transferable idea in this whole category and no marketing copy skill has an equivalent. It is slow by design and says so.

## Maintenance, licence and cost

The skill folder has no licence file, unlike its neighbours, so treat reuse terms as unstated. Free to use inside Claude.

## Fit for a grooming business

Useful for the handful of documents a groomer writes rarely and must get right: a service agreement and matted-coat release, a cancellation and deposit policy, a new-client welcome packet, an employee handbook, a price-increase letter. These fail in practice because the owner knows what they mean and the client does not; the reader test attacks exactly that. It is overkill for a blog post or a web page. Nothing in it is legal advice, and release or liability wording should be checked by a local attorney; requirements vary by state.

## How a groomer makes money with this

- Run a price-increase letter through the reader test with questions a client would ask ("when does it start?", "how much for my dog?", "why?"). A letter that answers them produces fewer front-desk arguments and fewer quiet cancellations. See [price-increase communication](../../03-pet-marketing/price-increases-and-communication/_overview.md).
- Test the no-show policy the same way. Charge the fee only to clients who accepted the policy in writing before booking, and have a person check each case first.

Example prompt: "Use the doc co-authoring workflow. I need a one-page cancellation and late-arrival policy for my mobile grooming business. Readers are existing clients. I want to ask them to accept, in writing, a $40 fee for cancellations inside 24 hours on future bookings, without feeling accused. I'll dump my notes, then test it against the questions an annoyed client would ask."
