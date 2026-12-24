---
title: Skill ecosystems and collections — overview
domain: skills
type: skill-ecosystems-and-collections
angle: overview
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [comparison.md, ../_taxonomy.md, ../../04-ai/_taxonomy.md, ../../04-ai/risks-and-compliance/_overview.md, ../../01-marketing/_taxonomy.md, ../../02-pet-grooming/_taxonomy.md, ../../03-pet-marketing/_taxonomy.md, ../../05-lead-conversion/_taxonomy.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Skill ecosystems and collections

## What this category covers

Not individual skills. This folder documents the layer above them:

1. **Formats and runtimes**: what a skill, plugin, connector, custom GPT, rule file or agent template is, where it runs, and how a non-technical groomer would install one.
2. **Directories and marketplaces**: where these things are listed and what each listing's vetting is worth.
3. **Whole packs compared as packs**: skill count, categories, shared-context mechanism, install methods, licence, stars, last push, and how SaaS-centric or local-friendly each is. Individual skills from these packs are filed in the other sixteen categories.
4. **Skill-building tools**: what a groomer-specific skill or plugin would be built with.

The `kind` field in this folder adds four values to the brief's list: `format`, `directory`, `skill-pack`, `builder-tool`.

## Why it matters for grooming revenue

A groomer does not make money from a format. They make money when the right handful of skills is installed safely, knows the business, and can reach the appointment and payment data. The choices documented here decide that: which pack supplies the operating loop (leads answered, lapsed clients contacted, reviews replied to), which supplies local-search depth, whether install is a click or a terminal session, and whether what gets installed can be trusted with a client list. The conclusion in [comparison.md](comparison.md) is to start from Anthropic's `small-business` plugin, add `garrettjsmith/localseoskills` once someone has read its instructions and scripts, borrow method from `coreyhaines31/marketingskills`, and write the grooming-specific layer new.

## Files in this folder

| File | One line |
|---|---|
| [comparison.md](comparison.md) | Full table of everything here, pack-vs-pack and format-vs-format tables, security notes, job-by-job picks, recommended starting pack, gaps |
| **Formats** | |
| [anthropic--claude-skills-format.md](anthropic--claude-skills-format.md) | `SKILL.md` folders and progressive disclosure; click-install in claude.ai |
| [anthropic--claude-plugins-and-marketplaces.md](anthropic--claude-plugins-and-marketplaces.md) | Plugins bundle skills and connectors; two install paths; what a plugin can run |
| [agentskills--open-standard-and-npx-skills.md](agentskills--open-standard-and-npx-skills.md) | The open spec, the `npx skills` CLI, skills.sh and its security record |
| [openai--custom-gpts-and-chatgpt-plugins.md](openai--custom-gpts-and-chatgpt-plugins.md) | Custom GPTs scheduled for retirement on 2026-12-11; ChatGPT and Codex plugins replace them |
| [cursor--rules.md](cursor--rules.md) | Editor rule files and `AGENTS.md`; low relevance to groomers |
| [cluster--gemini-extensions-and-codex-plugins.md](cluster--gemini-extensions-and-codex-plugins.md) | Google and OpenAI plugin equivalents; which packs ship manifests for them |
| [mcp--servers-and-connectors.md](mcp--servers-and-connectors.md) | Connectors as the data layer; Verified, Community and Custom labels |
| [cluster--agent-templates-n8n-zapier-lindy.md](cluster--agent-templates-n8n-zapier-lindy.md) | Event-triggered automation templates and how they divide work with skills |
| **Directories** | |
| [cluster--official-directories.md](cluster--official-directories.md) | claude.com/plugins, official Claude Code marketplace, knowledge-work marketplace, Connectors directory, MCP Registry |
| [cluster--community-directories.md](cluster--community-directories.md) | skills.sh, SkillsMP, Tessl, ClaudePluginHub, agentskill.sh, KissMySkills, PulseMCP, Smithery, awesome lists |
| **Packs** | |
| [anthropic--knowledge-work-plugins.md](anthropic--knowledge-work-plugins.md) | Every plugin in the repo with skill counts; which matter to a groomer |
| [anthropic--small-business-plugin.md](anthropic--small-business-plugin.md) | 44 owner workflows, 35 connectors, approval gates; recommended base |
| [cluster--anthropic-small-business-onboarding-router-and-builders.md](cluster--anthropic-small-business-onboarding-router-and-builders.md) | smb-onboard, smb-router, build-agent: stored business context, routing and approval gates; the design pattern for a groomer agent |
| [anthropic--skills-repo.md](anthropic--skills-repo.md) | Document and example skills; reference for skill craft |
| [coreyhaines31--marketingskills.md](coreyhaines31--marketingskills.md) | 53 marketing playbooks around one context file; SaaS-framed, best maintained |
| [alirezarezvani--claude-skills.md](alirezarezvani--claude-skills.md) | 400+ skills across 21 domains; pick single skills |
| [agricidaniel--claude-seo-and-claude-ads.md](agricidaniel--claude-seo-and-claude-ads.md) | Scored SEO and ads audit suites with a local path |
| [garrettjsmith--localseoskills.md](garrettjsmith--localseoskills.md) | The only local-first pack: GBP, reviews, citations, briefs, schedules |
| [indranilbanerjee--digital-marketing-pro.md](indranilbanerjee--digital-marketing-pro.md) | 164-skill agency operating system; AGPL-3.0 |
| [kostja94--marketing-skills.md](kostja94--marketing-skills.md) | Markdown-only page-type and SEO library |
| [dgtldept--claude-marketing.md](dgtldept--claude-marketing.md) | Scored ad, analytics and lifecycle audits; formerly thatrebeccarae |
| [openclaudia--openclaudia-skills.md](openclaudia--openclaudia-skills.md) | 78 framework and API-wrapper skills; no shared context |
| [zubair-trabzada--ai-marketing-claude.md](zubair-trabzada--ai-marketing-claude.md) | 15-command site audit suite; stale since March 2026 |
| [classicchins--compounding-marketing.md](classicchins--compounding-marketing.md) | npm-distributed B2B SaaS pack; learnings loop worth copying |
| [cluster--other-marketing-packs.md](cluster--other-marketing-packs.md) | Ryze, NotFair and Wondel.ai: three more packs with traction |
| **Builder tools** | |
| [anthropic--skill-creator.md](anthropic--skill-creator.md) | Write, test against a baseline, and tune a skill |
| [anthropic--cowork-plugin-management.md](anthropic--cowork-plugin-management.md) | Customize or create a plugin by conversation in Cowork |
| [anthropic--plugin-dev.md](anthropic--plugin-dev.md) | Engineer a distributable Claude Code plugin with hooks and validation |

## The landscape in a paragraph

By late 2026 the industry has settled on one shape: a `SKILL.md` folder for method and an MCP server for tools, bundled as a plugin. Anthropic, OpenAI (whose FAQ sets 2026-12-11 as the standard retirement date for custom GPTs, in favour of plugins), Google and the editor vendors all ship a container for it, and the Agent Skills standard makes the skill part portable. Supply is enormous and mostly unvetted: Anthropic's own directory showed 2,349 plugins, ClaudePluginHub claimed 145,820, SkillsMP about 4.5 million skill files, and a Snyk study found security flaws in over a third of 3,984 public skills. For marketing, the main publishers are Anthropic (knowledge-work plugins, including the one small-business pack), a few individual authors with very large followings (Corey Haines at 68k stars, AgriciDaniel at 37k and 12k, Alireza Rezvani at 32k), vendors using skills as a front door to a data service (Local SEO Data behind localseoskills, NotFair, Ryze), and a long tail of smaller packs. Sixteen pack repositories were opened for this folder, holding roughly 1,450 skills between them with heavy overlap. Almost all are written for SaaS or agency marketers. One is local-first. None mentions grooming.

## Choices made

- `anthropics/knowledge-work-plugins` is covered twice: the whole repo, and the `small-business` plugin separately because it is the most relevant single pack. Its onboarding, routing and builder skills have a cluster file here because they are a design pattern, not a grooming job.
- The brief's `thatrebeccarae/claude-marketing` is filed under its current owner, `dgtldept`.
- `claude-seo` and `claude-ads` share one file (same author and design).
- Three packs not in the brief were added after a star-sorted GitHub search and clustered in one file.
- Individual vendor MCP servers, pet-specific listings and single skills are left to their owning categories.

## Checked and dropped

- `VoltAgent/awesome-agent-skills`: redirects to `VoltAgent/claude-code-skills`; a curated list, noted in the community-directories file only.
- `ComposioHQ/awesome-claude-skills`, `travisvn/awesome-claude-skills`, `heilcheng/awesome-agent-skills`: lists, not packs; metadata recorded, contents not opened.
- `obra/superpowers` (343k stars) and `wshobson/agents` (44k stars): software-development packs, not marketing; metadata only.
- `onewave-ai/claude-skills` (488 stars), `seranking/seo-skills` (236), `calm-north/seojuice-skills` (23, last push 2026-02-27), `zubair-trabzada/geo-seo-claude` (12.5k): exist per `gh api`; not opened here because they belong to the SEO and AI-search categories or have little traction.
- `Jakeschincariol/founder-skill`, `borghei/Claude-Skills`, `LeoYeAI/agent-master-skills`, `Illyism/seo-skills`, `everyinfra/seo-skills`, `gooseworks-ai/goose-skills`, `Insightful-Pipe/local-skills` (2 stars, local-business skills): seen in search results only, not opened.
- Zapier agents templates page: returned no readable content; Zapier is represented by its verified marketplace plugin entry instead.
- MCP Registry docs page: returned only a title; the repo README and live API were used.
- Smithery: page gave no counts and reported its proxy service shut down.
- Ferris pet-grooming listing on KissMySkills: not visible on the home page; not confirmed. Left to `../pet-specific/`.
- Not opened at all: `claude-plugins.dev`, `claudemarketplaces.com`, `skillsdirectory.com`, `mcpservers.org`, `mcp.so`, `glama.ai/mcp`, `cursor.directory`, the GPT Store itself.

## Related knowledge in the other domains

- Risks of automated messaging, reviews and client data: [../../04-ai/risks-and-compliance/_overview.md](../../04-ai/risks-and-compliance/_overview.md)
- No-code automation set-up: [../../04-ai/no-code-workflows/setup-and-tools.md](../../04-ai/no-code-workflows/setup-and-tools.md)
- AI domain map (build-vs-buy, growth-agent opportunity, tools landscape): [../../04-ai/_taxonomy.md](../../04-ai/_taxonomy.md)
- Local SEO and GBP knowledge a local pack would apply: [../../01-marketing/local-seo-google-business-profile/_overview.md](../../01-marketing/local-seo-google-business-profile/_overview.md), [../../03-pet-marketing/google-business-profile-local-seo/_overview.md](../../03-pet-marketing/google-business-profile-local-seo/_overview.md)
- Win-back and reviews knowledge the small-business skills would apply: [../../01-marketing/lapsed-customer-reactivation/_overview.md](../../01-marketing/lapsed-customer-reactivation/_overview.md), [../../01-marketing/reviews-reputation/_overview.md](../../01-marketing/reviews-reputation/_overview.md)
- Grooming trade and lead-conversion maps: [../../02-pet-grooming/_taxonomy.md](../../02-pet-grooming/_taxonomy.md), [../../05-lead-conversion/_taxonomy.md](../../05-lead-conversion/_taxonomy.md)

## How a groomer makes money with this

**Before any install:** treat every community pack as unreviewed software. Have someone read its instructions and every script, install from that exact source, take the fewest skills you need, and start connectors read-only.

1. Use one assistant you already pay for and install one owner-oriented plugin from its official directory before anything else.
2. Add local-search skills second, after that check, because map-pack visibility and reviews drive new-client calls for a local service.
3. Keep one business-context file and reuse it everywhere; it is the difference between generic and usable drafts.
4. Spend building effort only on what no pack has: your intervals, fees, policies and voice.
