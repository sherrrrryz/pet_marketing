---
title: email-sequence (alirezarezvani/claude-skills)
domain: skills
type: email-and-sms
angle: alirezarezvani--email-sequence
skill_name: email-sequence
publisher: Alireza Rezvani (alirezarezvani/claude-skills, marketing-skill folder)
source_url: https://github.com/alirezarezvani/claude-skills/tree/main/marketing-skill/skills/email-sequence
kind: skill-pack
runs_on: [claude-code, codex, gemini-cli, cursor]
requires: [none; python3 for the optional analyzer script]
licence: MIT
cost: free
maintenance: "31.6k stars, last push 2026-12-05; skill metadata version 1.0.0, updated 2026-03-06 (observed 2026-12-24)"
verification: read-skill-text-partial
unread: "no record of reading its one reference file or one script"
jobs: [rebook-and-retain, fill-the-book]
grooming_fit: 3
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [comparison.md, coreyhaines31--emails.md, anthropic-marketing--email-sequence.md, ../../01-marketing/email-sms-marketing/core-automated-flows.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# email-sequence (alirezarezvani/claude-skills)

## What it is

The email skill in the marketing folder of `alirezarezvani/claude-skills`, a very large multi-domain pack (the repo describes itself as 410+ skills) that also mirrors each skill into `.codex/`, `.gemini/` and other agent folders. The skill is a 5.8 KB `SKILL.md`, one reference file (`email-sequence-playbook.md`, 4.8 KB) and a Python script (`sequence_analyzer.py`, 13.7 KB). Source: [marketing-skill/skills/email-sequence](https://github.com/alirezarezvani/claude-skills/tree/main/marketing-skill/skills/email-sequence).

## What it does

Plans and drafts opted-in email sequences (welcome, nurture, onboarding, re-engagement, post-purchase, event, educational, sales) and then scores the assembled sequence with a local script.

## Trigger conditions

Any drip, nurture, onboarding, welcome or re-engagement sequence to opted-in users, before writing emails. Cold outbound is routed to the pack's separate `cold-email` skill.

## Inputs and outputs

Reads `.claude/product-marketing-context.md` if present, then asks about sequence type, audience and trigger, and goals. Output: sequence header (name, trigger, goal, length, timing, exit conditions), a block per email, a metrics plan, and a 0–100 quality score from the analyzer.

## Tools and connectors required

None for drafting. The analyzer needs Python 3 and a JSON export of the sequence (subject, body, delay in days per email); it also has a demo mode. A small tool table lists Customer.io, Mailchimp, Resend, SendGrid and Kit with an MCP column, but the skill does not call any of them.

## Method it encodes

The assessment questions, sequence-type list, output template and task questions match the `emails` skill in coreyhaines31/marketingskills almost line for line (compared side by side on 2026-12-24); it appears to derive from an earlier version of that skill, with the principles moved into a reference file. Neither repo states the relationship in the files read. What it adds:

- A scoring step. The script checks pacing, subject-line variety, CTA consistency and exit-condition coverage, and scans for a list of spam-trigger words. The instruction is to fix anything scoring under 70 and attach the final score to the metrics plan.
- "Proactive triggers": if the user mentions low trial-to-paid conversion, ask about a trial-expiry sequence; if opens are high but clicks low, look at body copy and CTA before subject lines.
- Explicit when-to-use / when-not-to-use notes for related skills.

What it lacks relative to the current upstream: the anti-fabrication rule for testimonials, the "no AI tells" list, the repair mode and the price-change sequence.

## Quality and depth

Medium. The script is the differentiator: a deterministic check the agent can run instead of self-assessing. Its spam-word list includes ordinary words such as "free" and "guarantee", so a groomer's legitimate "free nail trim with your next groom" would be flagged; treat the score as a lint pass, not a deliverability verdict. No SMS, no compliance content, no evals for this skill.

## Maintenance, licence and cost

MIT, free. The repo is active (pushed 2026-12-05) but this skill's own metadata says it was last updated 2026-03-06, so it trails the upstream it was derived from.

## Fit for a grooming business

Useful but SaaS-framed (trials, onboarding, product marketing context). The scoring loop is the part worth borrowing: pacing and exit-condition checks apply equally to a rebooking sequence. If a groomer's agent already has the coreyhaines31 `emails` skill, this one adds little beyond the script. Running a Python script is realistic in Claude Code or Cowork, not in a phone chat app.

## How a groomer makes money with this

This pack ships code we have no record of reading. Before installing it or running the analyzer, have someone who reads code check the instructions and the script, then keep that exact version. Send only to clients who agreed to marketing email, with your mailing address and an unsubscribe link in every message.

- Draft a welcome or win-back sequence, run the analyzer, and fix gaps it reports (for example emails with no exit condition), so clients who rebook stop receiving nudges.
- Use the pacing check to avoid stacking three emails in four days on a small local list where every unsubscribe is a lost household.

Example prompt: "Use the email-sequence skill to write a 4-email new-client welcome series for my grooming salon, trigger is first completed appointment, goal is a second booking within 6 weeks. Only clients who agreed to marketing email; skip anyone with an open complaint or whose pet has died; include my mailing address and an unsubscribe line. Export it as JSON, run the sequence analyzer and fix anything under 70."
