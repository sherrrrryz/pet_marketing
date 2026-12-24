---
title: Community directories and paid stores (skills.sh, SkillsMP, Tessl, ClaudePluginHub, agentskill.sh, KissMySkills, MCP lists)
domain: skills
type: skill-ecosystems-and-collections
angle: cluster--community-directories
skill_name: skills.sh; skillsmp.com; tessl.io/registry; claudepluginhub.com; agentskill.sh; kissmyskills.com; pulsemcp.com; smithery.ai; awesome lists
publisher: Vercel; unnamed operators; Tessl; Yuki Capital; KREAL; PulseMCP; Smithery (Arcade)
source_url: https://skills.sh
kind: directory
runs_on: [claude-code, claude-ai, cursor, codex, chatgpt, any-mcp-client]
requires: [none to browse; a terminal for most installs]
licence: directories index third-party work; each skill keeps its upstream licence
cost: free, except KissMySkills ($9 typical item; $6.99/month or $49/year subscription)
maintenance: "home pages read 2026-12-24"
verification: listing-only
jobs: []
grooming_fit: 2
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [cluster--official-directories.md, agentskills--open-standard-and-npx-skills.md, comparison.md, ../pet-specific/, ../../04-ai/risks-and-compliance/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Community directories and paid stores

## What it is

Third-party indexes of skills, plugins and MCP servers. None is affiliated with Anthropic. Only home or listing pages were read; figures are each site's own claims on 2026-12-24.

| Directory | Operator (as stated) | Claimed size | Vetting or scoring shown | Install path |
|---|---|---|---|---|
| [skills.sh](https://skills.sh) | Vercel | leaderboard header figure 1,743,108 (all time); top skill 4.9M installs | Audits page combining Gen Agent Trust Hub, Socket and Snyk; warning banner on unscanned skills | `npx skills add owner/repo` |
| [skillsmp.com](https://skillsmp.com) | not named | about 4,500,000 skills aggregated from GitHub | none described; no minimum-quality bar stated | links to source repos |
| [tessl.io/registry](https://tessl.io/registry) | Tessl | not stated | per-skill score, quality %, impact %, eval uplift, Snyk-powered security rating | `npx tessl i github:owner/repo --skill name` |
| [claudepluginhub.com](https://claudepluginhub.com) | described as community maintained | 145,820 plugins; 868,703 skill files; 63,326 creators | stars, maintenance score, risk flags for hooks or MCP; verified-owner badge (ownership, not safety); paid "Sparks" can boost ranking | copyable Claude Code commands |
| [agentskill.sh](https://agentskill.sh) | Yuki Capital | 279,000+ skills | per-listing security score and quality score, 0 to 100 | `npx @agentskill.sh/cli@latest setup` |
| [kissmyskills.com](https://kissmyskills.com) | KREAL, Wrocław | 4,500+ skills, agents, prompt sets and bundles | not described; 30-day money-back guarantee advertised | paid download |
| [pulsemcp.com](https://www.pulsemcp.com/servers) | PulseMCP | 21,378 MCP servers | Official / Anthropic reference / Community labels; submissions paused | links out |
| [smithery.ai](https://smithery.ai) | now part of Arcade | not stated | none described; its proxy service shut down on October 31 | links out |

Curated GitHub lists, checked by `gh api` only: `ComposioHQ/awesome-claude-skills` (82.2k stars, last push 2026-09-18), `VoltAgent/claude-code-skills` (38.5k, 2026-12-21; the old `awesome-agent-skills` name redirects here), `travisvn/awesome-claude-skills` (16.2k, 2026-04-28), `heilcheng/awesome-agent-skills` (6.5k, 2026-12-21).

## What it does

Discovery. These are search engines over GitHub, plus one paid shop.

## Trigger conditions

Use one when the official directory has nothing for a job, for example local-SEO depth.

## Inputs and outputs

Keyword in, repo links and install commands out.

## Tools and connectors required

Almost all install paths are terminal commands, some through the directory's own CLI. Installing a directory's CLI is itself running third-party code.

## Method it encodes

Three different trust models:

- **Popularity** (skills.sh installs, ClaudePluginHub copies and stars). Gameable: the Vercel bulletin of 2026-12-21 describes malicious skills placed on Hot and Trending lists under popular names ([Vercel](https://vercel.com/kb/bulletin/security-bulletin-malicious-agent-skills-listed-on-skills-sh)).
- **Automated scanning** (Tessl, agentskill.sh, skills.sh Audits). Useful but not decisive: the same bulletin says audited malicious skills were often not flagged, and on the Audits page providers gave one skill opposite verdicts.
- **Evaluation** (Tessl only, among those read): measures whether a skill changes agent output, which is the only signal here about usefulness rather than safety.

Size claims are not comparable and mostly count duplicates: 4.5 million "skills" is every `SKILL.md` on GitHub, including forks and mirror trees.

## Quality and depth

For marketing packs these sites add little beyond GitHub: every pack in this folder was found and verified faster through `gh api`. KissMySkills lists industry shelves including "Veterinary Pet Care"; no pet-grooming skill was visible on its home page (a "Grooming" label appeared under everyday life with no product shown). The paid Ferris grooming listing named in the brief could not be confirmed from the home page.

## Maintenance, licence and cost

All live. Skills keep upstream licences; a directory listing grants nothing.

## Fit for a grooming business

Low for a groomer directly. They are research tools for whoever assembles the agent. Nothing found is grooming-specific, and the security record makes "install whatever ranks first" a bad habit.

## How a groomer makes money with this

1. Do not shop here yourself. Start from the official directory and the packs compared in [comparison.md](comparison.md).
2. If a helper uses these sites, require the source repo URL, star count and last-push date for anything proposed, and a read of each `SKILL.md` and any script.
3. Do not pay $9 for a single prompt-style skill when maintained MIT packs cover the same job.

Example prompt: "Before I install this skill, read its SKILL.md and scripts and tell me every command it would run and every site it would contact."
