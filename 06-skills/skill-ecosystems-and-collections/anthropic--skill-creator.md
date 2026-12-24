---
title: skill-creator (Anthropic)
domain: skills
type: skill-ecosystems-and-collections
angle: anthropic--skill-creator
skill_name: skill-creator
publisher: Anthropic
source_url: https://github.com/anthropics/claude-plugins-official/tree/main/plugins/skill-creator
kind: builder-tool
runs_on: [claude-ai, claude-desktop, cowork, claude-code]
requires: [code execution; sub-agents and the claude CLI for the full evaluation loop]
licence: per-skill LICENSE.txt (Apache-2.0 family per the anthropics/skills README)
cost: free; evaluation runs consume model usage
maintenance: "built into Claude (listed as anthropic-skills:skill-creator in this session); also in anthropics/skills and claude-plugins-official, both pushed December 2026"
verification: read-skill-text-partial
unread: "no record of reading its four reference files or ten scripts"
jobs: []
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [anthropic--claude-skills-format.md, anthropic--cowork-plugin-management.md, anthropic--plugin-dev.md, anthropic--small-business-plugin.md, comparison.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# skill-creator (Anthropic)

## What it is

Anthropic's skill for writing, testing and improving other skills. It ships three ways: built into Claude, in the [anthropics/skills](https://github.com/anthropics/skills) examples, and as a plugin in the official Claude Code marketplace. The copy read for this file is the cached marketplace version (a 33 KB `SKILL.md` with `agents/`, `scripts/`, `references/`, `assets/` and an `eval-viewer/`).

## What it does

Takes a workflow from a description or a worked example to a packaged skill, then measures whether the skill actually improves results and whether its description triggers reliably.

## Trigger conditions

Requests to create a skill from scratch, edit or optimize an existing one, run evals, benchmark performance, or tune a description for triggering accuracy.

## Inputs and outputs

Input: what the skill should do, when it should fire, and a few realistic test prompts. Output: a skill folder, a packaged `.skill` file, a benchmark with pass rates and timing, and an HTML review page where the human scores outputs.

## Tools and connectors required

Full mode needs sub-agents (Cowork or Claude Code) and Python. The skill has explicit fallbacks: in claude.ai there are no sub-agents, so tests run one at a time with no baseline and no quantitative benchmark, and description optimization is skipped because it needs the `claude` command-line tool. In Cowork the viewer is written as a static HTML file.

## Method it encodes

1. **Capture intent, then interview.** Establish what the skill enables, when it should trigger, the expected output format, and whether test cases make sense.
2. **Write with progressive disclosure.** Keep `SKILL.md` under about 500 lines; move variants into `references/` (one file per domain) and repeatable work into `scripts/`; add a table of contents to long reference files. A "lack of surprise" principle says a skill must not contain anything that would surprise the user if described, and that misleading or malicious skills must be refused.
3. **Test against a baseline.** For each test prompt, launch a with-skill run and a without-skill run in the same turn, draft assertions while they run, capture timing, then grade.
4. **Put a human in the loop.** Always generate the eval viewer so the person reviews real outputs before the skill is revised. The skill is emphatic on this point.
5. **Iterate, optionally blind.** Improve from feedback; an optional blind comparison judges two versions without knowing which is which.
6. **Optimize the description last.** Generate should-trigger and should-not-trigger queries, review them with the user, run an optimization loop, apply the best description.
7. **When updating, keep the name.** Preserve the folder and `name` field; copy to a writable location before editing.

## Quality and depth

The most rigorous builder available: three grader, comparator and analyzer sub-agent definitions, eight scripts (run eval, run loop, aggregate benchmark, generate report, improve description, package, quick validate, utilities) plus the viewer generator, and JSON schemas. Its weakness for a lay user is weight; the full loop is a real evaluation project.

## Maintenance, licence and cost

Maintained by Anthropic. Free; evaluation runs use plan allowance.

## Fit for a grooming business

This is how a groomer-specific skill gets built, and a non-technical owner can use the light path in claude.ai by conversation alone. What the owner must bring: one real example of the task done well (a great review reply, a rebooking text that worked), the rules in their head (never promise a time for matted coats, always mention the vaccination policy), and three real test cases. Suits every business type; multi-location operators benefit most because a skill makes staff output consistent.

## How a groomer makes money with this

1. Build three skills first: review reply, lapsed-client text, price-increase notice. Test each on five real cases with names and phone numbers removed. Write into the lapsed-client skill that it skips anyone without a written opt-in, anyone who replied STOP, open complaints and pets that have died.
2. Put prices, policies and service area in a `references/` file so one edit updates every skill.
3. Re-run the tests after any price or policy change.
4. For the growth-agent builder: use the baseline comparison to prove each grooming skill beats plain Claude before shipping it.

Example prompt: "Create a skill that drafts my replies to Google reviews. Here are six replies I wrote and my rules. Test it on these three new reviews and show me the results."
