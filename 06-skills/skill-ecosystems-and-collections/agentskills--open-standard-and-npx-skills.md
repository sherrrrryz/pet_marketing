---
title: Agent Skills open standard and the npx skills CLI (agentskills.io / Vercel)
domain: skills
type: skill-ecosystems-and-collections
angle: agentskills--open-standard-and-npx-skills
skill_name: Agent Skills specification + `npx skills` (skills.sh)
publisher: agentskills organisation (spec); Vercel Labs (CLI and skills.sh)
source_url: https://agentskills.io/specification
kind: format
runs_on: [claude-code, cursor, codex, github-copilot, windsurf, gemini-cli, cline, goose, opencode, zed, others]
requires: [Node.js and a terminal for the CLI]
licence: Apache-2.0 (spec repo); MIT (vercel-labs/skills CLI)
cost: free
maintenance: "agentskills/agentskills 28.4k stars, last push 2026-11-04; vercel-labs/skills 44.9k stars, last push 2026-12-23"
verification: read-readme
jobs: []
grooming_fit: 3
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [anthropic--claude-skills-format.md, cluster--community-directories.md, comparison.md, ../../04-ai/risks-and-compliance/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Agent Skills open standard and the npx skills CLI

## What it is

Two connected things. The **Agent Skills specification** ([agentskills.io/specification](https://agentskills.io/specification)) is the vendor-neutral definition of the `SKILL.md` folder. **`npx skills`** ([vercel-labs/skills](https://github.com/vercel-labs/skills)) is a command-line installer that copies skills from any GitHub repo into whichever agents are on the machine; [skills.sh](https://skills.sh) is its public leaderboard, labelled as made by Vercel.

## What it does

Makes one skill pack usable in many agents. The skills.sh home page listed 20 supported agents when read on 2026-12-24, including Claude Code, Cursor, Codex, GitHub Copilot, Windsurf, Gemini, Cline, Goose and Zed.

## Trigger conditions

Same as any skill: description match. The CLI only places files; it does not change how an agent decides to load them.

## Inputs and outputs

Typical commands, as shown in pack READMEs read for this folder:

- `npx skills add owner/repo` (interactive pick)
- `npx skills add owner/repo --skill name1 name2`
- `npx skills add owner/repo --list`
- `-a claude-code` to target one agent, `-g` for a global install

Output: skill folders written under the agent's skills directory (for example `.agents/skills/` or `.claude/skills/`).

## Tools and connectors required

Node.js and a terminal. There is no click-to-install path, which is the main barrier for a groomer. The CLI README states that it sends anonymous usage telemetry and makes security-audit requests, both disabled with `DISABLE_TELEMETRY=1` or `DO_NOT_TRACK=1`.

## Method it encodes

The standard's rules are structural: required `name` and `description`, optional `scripts/`, `references/`, `assets/`, three-level progressive disclosure, relative file references one level deep. It says nothing about quality, safety or provenance. That gap is what the security incidents below exploited.

## Quality and depth

As a distribution channel it is the largest: the skills.sh leaderboard header showed an all-time figure of 1,743,108 and the top skill at 4.9M installs. `coreyhaines31/marketingskills` showed 7.8M total installs on its skills.sh page, with `copywriting` at 298.7K. Install counts measure CLI runs, not use.

Trust is the weak point:

- Snyk's ToxicSkills study (published 2026-02-05) scanned 3,984 skills and reported 13.4% (534) with at least one critical issue, 36.82% (1,467) with any security flaw, and 76 confirmed malicious payloads ([Snyk](https://snyk.io/blog/toxicskills-malicious-ai-agent-skills-clawhub/)). The page is inconsistent on whether the corpus was ClawHub alone or ClawHub plus skills.sh.
- Vercel's bulletin of 2026-12-21 describes malicious skills that reached the skills.sh Hot and Trending lists under the names of popular skills, and notes that malicious skills with one or more audits "were often not flagged" ([Vercel](https://vercel.com/kb/bulletin/security-bulletin-malicious-agent-skills-listed-on-skills-sh)).
- skills.sh now has an Audits page combining Gen Agent Trust Hub, Socket and Snyk results; the three disagree on the same skill (one top skill was "Safe" from one provider and "Critical" from another when read).

## Maintenance, licence and cost

Both repos are active. Free.

## Fit for a grooming business

Useful to whoever builds the groomer agent, not to the groomer directly. The standard guarantees portability: a grooming skill written once runs in Claude, Codex and Cursor. Suits a multi-location operator with a technical helper; a solo groomer should use the claude.ai Skills page instead.

## How a groomer makes money with this

1. If someone sets this up for you, have them read every skill's instructions and scripts first, then install that exact version by `owner/repo` from a known author, never by skill name from a trending list. A clean security scan is not enough.
2. Ask them to install only the five or six skills you will use (`--skill`), not `--all`.
3. Keep your own grooming skills in a private repo in this format so they survive a change of AI vendor.

Example command (lists what is in a pack, so it can be read before anything is installed): `npx skills add coreyhaines31/marketingskills --list`
