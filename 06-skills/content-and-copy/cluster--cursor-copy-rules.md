---
title: Cursor rules and skills for marketing copy (landing-copy.mdc, writing-copy)
domain: skills
type: content-and-copy
angle: cluster--cursor-copy-rules
skill_name: landing-copy (parweb/leverage-dev-rules), writing-copy (spencerpauly/awesome-cursor-skills)
publisher: parweb; spencerpauly
source_url: https://github.com/parweb/leverage-dev-rules/blob/main/rules/landing-copy.mdc
kind: cursor-rule
runs_on: [cursor]
requires: [none]
licence: MIT (landing-copy); CC0-1.0 (writing-copy)
cost: free
maintenance: "parweb/leverage-dev-rules 0 stars, last push 2026-07-25; spencerpauly/awesome-cursor-skills 922 stars, last push 2026-12-21 (observed 2026-12-24)"
verification: read-skill-text
jobs: [convert-leads]
grooming_fit: 2
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [coreyhaines31--copywriting.md, anthropic-design--ux-copy.md, comparison.md, ../../01-marketing/website-conversion-optimization/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Cursor rules and skills for marketing copy

## What it is

Two small artefacts for the Cursor code editor, filed together as the Cursor-native counterpart to the copy skills in this folder:

- `landing-copy.mdc` in [parweb/leverage-dev-rules](https://github.com/parweb/leverage-dev-rules), a rule file aimed at solo founders. The repository has no stars, so this is a specimen of the format, not a popular tool.
- `writing-copy` in [spencerpauly/awesome-cursor-skills](https://github.com/spencerpauly/awesome-cursor-skills/tree/main/resources/writing-copy), a short skill in a curated collection.

A search of cursor.directory and the large `PatrickJS/awesome-cursorrules` collection turned up no dedicated copywriting rule; Cursor rules are overwhelmingly about code. In practice Cursor users install the same Agent Skills packs covered elsewhere in this folder (coreyhaines31, blader and wondelai all ship Cursor support).

## What it does

`landing-copy.mdc` constrains the text an agent writes inside marketing components. `writing-copy` gives general guidance for landing pages, CTAs, interface microcopy and email.

## Trigger conditions

This is the interesting difference from a skill. A Cursor rule attaches by **file pattern**: `landing-copy.mdc` applies when the agent touches files matching patterns such as a landing or marketing folder, a hero component or `index.html`. The trigger is where the agent is working, not what the user asked. `writing-copy` is a user-invocable skill loaded by request.

## Inputs and outputs

Neither asks questions. They shape whatever copy the agent writes while building or editing a page.

## Tools and connectors required

Cursor. No connectors.

## Method it encodes

`landing-copy.mdc`:
- A banned list of fifteen hype words and phrases (the seamless, unlock, supercharge, world-class family). If they already exist in a file the agent is asked to touch, it must flag them instead of silently keeping them.
- Every hero section needs at least one specific, checkable number; vague quantity words do not count.
- Headline of nine words or fewer, subhead of twenty or fewer, no exclamation marks, active voice.
- A claim the reader cannot verify in under a minute is cut, or the proof is linked beside it.
- One before and after example.

`writing-copy`:
- Five principles (clarity, benefits, one idea per section, active voice, short sentences).
- A landing-page skeleton: hero with headline, subhead and CTA; features; proof with specific numbers; closing CTA with objection handling.
- Good and bad button labels; microcopy patterns for errors, empty states, confirmations and loading; a few email rules; a read-aloud and "so what?" test.

## Quality and depth

Shallow by design. `landing-copy.mdc` is about forty lines and `writing-copy` under 3 KB. The rule file is the more useful of the two because its constraints are mechanical and checkable, which is what an always-on guard should be. `writing-copy` restates standard advice and overlaps heavily with [anthropic-design--ux-copy.md](anthropic-design--ux-copy.md) and the basics of [coreyhaines31--copywriting.md](coreyhaines31--copywriting.md). The "one concrete number in the hero" rule has a failure mode: an agent with no real number may invent one, and the rule does not forbid that explicitly.

## Maintenance, licence and cost

MIT and CC0 respectively, free. The rule repository is a small personal project last pushed in July 2026.

## Fit for a grooming business

Low for groomers directly: almost none will edit a website in a code editor. It matters to whoever builds the site. A freelancer or the builder of a groomer-focused website product can take the pattern and write a grooming version that fires whenever page copy is edited:

- Banned phrases for the trade: "pamper", "fur baby" if off-voice, "treat your dog like family", "state-of-the-art", "best in town".
- Required in every hero: the town or service area, a real review count or years in business, and a working booking or call action.
- Never write a credential, award or health claim that is not in the business facts file.
- Prices come only from the pricing data, never from the model.

That is a cheap, always-on quality floor, complementary to a heavier skill used on request.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- If a developer maintains the site, ask them to add a copy rule so every later edit keeps the same standards; consistent, specific pages convert better than drifting ones. See [website conversion](../../01-marketing/website-conversion-optimization/_overview.md).
- Use the nine-word headline and one-real-number rules as a manual check on the homepage today.

Example prompt (in Cursor, with the rule installed): "Update the hero on index.html for our spring de-shed special. Facts: Maple Street Grooming, [town], 212 Google reviews, $85 from March 1 to April 15, booking link /book. Follow the landing-copy rule and do not add any number I did not give you."
