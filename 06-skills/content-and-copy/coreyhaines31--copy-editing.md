---
title: copy-editing (coreyhaines31/marketingskills)
domain: skills
type: content-and-copy
angle: coreyhaines31--copy-editing
skill_name: copy-editing
publisher: Corey Haines (coreyhaines31)
source_url: https://github.com/coreyhaines31/marketingskills/tree/main/skills/copy-editing
kind: skill-pack
runs_on: [claude-code, codex, cursor, windsurf, any-agent-skills-client]
requires: [none]
licence: MIT
cost: free
maintenance: "68.2k stars, last push 2026-12-22, skill v2.2.5 (observed 2026-12-24)"
verification: read-skill-text
jobs: [convert-leads, raise-prices-and-upsell]
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [coreyhaines31--copywriting.md, blader--humanizer.md, anthropic-marketing--brand-review.md, comparison.md, ../../01-marketing/legal-compliance/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# copy-editing (coreyhaines31/marketingskills)

## What it is

The editing companion to `copywriting` in the [marketingskills](https://github.com/coreyhaines31/marketingskills/tree/main/skills/copy-editing) pack. It improves copy that already exists instead of writing from nothing.

## What it does

Edits, tightens, proofreads or refreshes existing marketing copy in ordered passes, removes AI-sounding patterns, and for important pages runs a scored review by simulated experts. Also covers refreshing old pages that have gone stale.

## Trigger conditions

Requests to edit, tighten, proofread or refresh copy, or to decide whether to keep, cut or change a line. A request about one line gets a one-line edit.

## Inputs and outputs

Input: the copy, plus goal, desired action, known concerns and available proof. Output: findings and recommended edits per pass, with reasons; for a point edit, only the changed lines.

## Tools and connectors required

None. It reads the pack's shared product-marketing context file if present.

## Method it encodes

- **Mode first.** Same three-way diagnosis as `copywriting`; a point edit skips everything below.
- **Seven Sweeps**, in order, looping back to re-check earlier passes after each: Clarity; Voice and Tone; So What (every claim answers "why should I care?"); Prove It (every claim has evidence nearby); Specificity; Heightened Emotion; Zero Risk (remove hesitation near the call to action).
- **Never invent the number.** The specificity pass replaces vague wording only with verified figures, and otherwise inserts `[NEED: ...]`; it cites the FTC's advertising-substantiation policy as the reason.
- **Expert panel scoring** for high-stakes copy: three to five personas (a conversion writer, a UX writer, the target customer, a sceptical buyer) each score 1 to 10 and critique; revise until every score is 7 or more and the average 8 or more. Recommended for launch and pricing pages, skipped for minor edits.
- **Quick checks.** Cut intensifiers and filler; replace buzzwords with the fact they stand for, since a synonym swap only makes a new tell; one idea per sentence, usually under 25 words; short paragraphs.
- **AI-tell check on every edit**, with a table of patterns and fixes and an explicit list of things to leave alone (FAQ questions, a single "no card required", a real list of three).
- **Collaborative loop.** Present findings, recommend edits, let the author decide, re-check.
- **Content refresh** (reference file). Compare the old page with five that rank now, mark each section keep, revise or new, and wait for approval before rewriting. Keep the same web address, change the "last updated" date only after a real edit, and promise no ranking. Pricing pages are checked quarterly or when prices change; lasting articles yearly.

## Quality and depth

Deep: about 18 KB plus three reference files (checklist, plain-English word swaps, content refresh), all read. The sweep order is a real method, and leaving decisions with the author is unusual. The word-swap list is generic.

Two passes need an owner's limit. Zero Risk suggests money-back guarantees, and the emotion sweep lists fear of missing out. Offer only a promise the salon will honour every time, and never invent scarcity.

## Maintenance, licence and cost

MIT, free, current.

## Fit for a grooming business

Strong. Most groomers already have a website written years ago by themselves or a web designer, so editing is the more common job than writing. The So What and Prove It passes fit grooming copy well ("gentle handling" becomes what the groomer actually does with an anxious dog; "experienced" becomes the number of years). Zero Risk maps to clear pricing, what happens at drop-off and how a bad cut is put right, in place of software lines such as "cancel anytime".

Policies are a good target too: a deposit or matting policy edited for clarity and tone is read as fair instead of hostile.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Run the seven sweeps on the homepage and top three service pages once a year; record every `[NEED]` and go and get the proof.
- Check the pricing page every quarter and at each price change, so the value is stated and the numbers match what the front desk charges.
- Use the content-refresh reference on old blog posts that have lost search traffic instead of writing new ones.

Example prompt: "Edit my grooming salon homepage (pasted below) with the seven sweeps. Keep my voice. Then score it with a panel: a conversion copywriter, a first-time puppy owner, and a sceptical owner whose last groomer shaved their dog without asking. Mark anything that needs proof I haven't given you."
