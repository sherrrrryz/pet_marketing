---
title: Skill ecosystems and collections compared (formats, directories, packs, builder tools)
domain: skills
type: skill-ecosystems-and-collections
angle: comparison
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [_overview.md, ../_taxonomy.md, ../../04-ai/risks-and-compliance/_overview.md, ../../01-marketing/local-seo-google-business-profile/_overview.md, ../../01-marketing/lapsed-customer-reactivation/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Skill ecosystems and collections compared

All star counts and push dates are from `gh api` on 2026-12-24. Skill counts are `SKILL.md` files in each repo tree on that date unless marked "README".

## 1. Everything in this folder, side by side

| File | Publisher | Kind | Runs on | Scope | Depth | Opinionatedness | Required tools | Output | Local fit | Cost |
|---|---|---|---|---|---|---|---|---|---|---|
| [Claude Skills format](anthropic--claude-skills-format.md) | Anthropic | format | Claude apps, API | one procedure per folder | n/a | low | code execution on | any | 5 | free |
| [Claude plugins and marketplaces](anthropic--claude-plugins-and-marketplaces.md) | Anthropic | format | Claude apps, Claude Code | skills + connectors + agents | n/a | medium | Claude account | any | 5 | free |
| [Agent Skills standard / npx skills](agentskills--open-standard-and-npx-skills.md) | agentskills, Vercel | format | 20 agents listed | portable skill folder + CLI | n/a | low | Node, terminal | files | 3 | free |
| [Custom GPTs / ChatGPT plugins](openai--custom-gpts-and-chatgpt-plugins.md) | OpenAI | format | ChatGPT, Codex | GPTs retiring; plugins = skills + MCP | n/a | medium | ChatGPT plan | any | 3 | plan |
| [Cursor rules](cursor--rules.md) | Cursor | format | Cursor | standing context for an editor | n/a | low | editor | none | 1 | plan |
| [Gemini extensions / Codex plugins](cluster--gemini-extensions-and-codex-plugins.md) | Google, OpenAI | format | Gemini CLI, Codex, ChatGPT | plugin-equivalent containers | n/a | low | terminal or desktop app | any | 2 | plan |
| [MCP servers and connectors](mcp--servers-and-connectors.md) | MCP project, Anthropic | format | any MCP client | data and actions in outside apps | n/a | low | service accounts | tool calls | 4 | service fees |
| [Agent templates](cluster--agent-templates-n8n-zapier-lindy.md) | n8n, Zapier, Lindy | format | hosted platforms | event-triggered automations | shallow | low | platform + app accounts | actions | 4 | subscription |
| [Official directories](cluster--official-directories.md) | Anthropic, MCP project | directory | Claude apps | plugins, skills, connectors | n/a | n/a | none | listings | 5 | free |
| [Community directories](cluster--community-directories.md) | Vercel and others | directory | mostly CLI | GitHub-wide indexes, one paid store | n/a | n/a | none | listings | 2 | free / $9 items |
| [knowledge-work-plugins](anthropic--knowledge-work-plugins.md) | Anthropic | skill-pack | Cowork, Claude apps | 17 role plugins + partners | medium | medium | optional connectors | documents | 4 | free |
| [small-business](anthropic--small-business-plugin.md) | Anthropic | skill-pack | Cowork, Claude apps | 44 owner workflows | deep | high (approval gates) | 35 optional connectors | approved drafts, reports | 4 | free |
| [smb-onboard, smb-router, build-agent](cluster--anthropic-small-business-onboarding-router-and-builders.md) | Anthropic (small-business) | claude-plugin (3 skills) | Cowork, Claude Code, Claude chat | set up an owner, route requests, capture a task as a skill | deep | high (gates, one recommendation) | none | stored context, a pick, a skill file | 4 | free |
| [anthropics/skills](anthropic--skills-repo.md) | Anthropic | skill-pack | Claude apps, API | 19 document and example skills | deep, narrow | low | code execution | files | 3 | free |
| [marketingskills](coreyhaines31--marketingskills.md) | Corey Haines | skill-pack | many agents | 53 marketing playbooks | medium | medium-high | none | markdown | 3 | free |
| [claude-skills](alirezarezvani--claude-skills.md) | Alireza Rezvani | skill-pack | many agents | 400+ across 21 domains | uneven | medium | Python for scripts | markdown + script output | 3 | free |
| [claude-seo + claude-ads](agricidaniel--claude-seo-and-claude-ads.md) | AgriciDaniel | skill-pack | Claude Code, Codex | SEO audit suite; ads audit suite | deep | high (scored) | Python; optional paid data | scored reports | 3 | free + data |
| [localseoskills](garrettjsmith--localseoskills.md) | Garrett Smith | skill-pack | many agents | 40 local SEO skills | deep | high | paid data MCP for live scans | briefs, drafts, reports | 4 | free + credits |
| [digital-marketing-pro](indranilbanerjee--digital-marketing-pro.md) | Indranil Banerjee | skill-pack | many agents | 164-skill marketing OS | deep, heavy | very high (fixed 12 parts) | Python; own API keys | per-brand documents | 2 | free (AGPL) |
| [marketing-skills](kostja94--marketing-skills.md) | kostja94 | skill-pack | CLI agents | 106 active: pages, SEO, strategy | shallow-medium | medium | none | markdown | 2 | free |
| [claude-marketing](dgtldept--claude-marketing.md) | dgtldept | skill-pack | Claude Code + converters | 57 scored audits | medium-deep | high (scores) | exports or keys | scored reports, decks | 2 | free |
| [openclaudia-skills](openclaudia--openclaudia-skills.md) | OpenClaudia | skill-pack | CLI agents | 78 frameworks + API wrappers | shallow-medium | low-medium | many optional keys | markdown, JSON | 2 | free + keys |
| [ai-marketing-claude](zubair-trabzada--ai-marketing-claude.md) | Zubair Trabzada | skill-pack | Claude Code | 15 site-audit commands | shallow-medium | medium | none | scored markdown, PDF | 2 | free |
| [compounding-marketing](classicchins--compounding-marketing.md) | classicchins | skill-pack | many agents | 61 skills (README), B2B SaaS | unknown | high (fixed order) | Node | markdown | 2 | free |
| [Ryze / NotFair / Wondel.ai](cluster--other-marketing-packs.md) | three vendors | skill-pack | many agents | ads analysis; live ops; book frameworks | varies | high | vendor MCP for two | tables, changes, frameworks | 3 | free + vendor |
| [skill-creator](anthropic--skill-creator.md) | Anthropic | builder-tool | Claude apps, Claude Code | write and evaluate a skill | deep | high (test first) | sub-agents for full loop | skill + benchmark | 4 | free |
| [cowork-plugin-management](anthropic--cowork-plugin-management.md) | Anthropic | builder-tool | Cowork | customize or create a plugin | medium | medium | Cowork | `.plugin` file | 4 | free |
| [plugin-dev](anthropic--plugin-dev.md) | Anthropic | builder-tool | Claude Code | engineer a distributable plugin | deep | medium | Claude Code | plugin directory | 2 | free |

## 2. Pack versus pack

| Pack | Skills | Categories | Shared-context mechanism | Install methods | Licence | Stars | Last push | SaaS-centric or local-friendly |
|---|---|---|---|---|---|---|---|---|
| Anthropic small-business | 44 | finance, leads, marketing, customers, ops, hiring, briefings, building | stored business context + shared voice profile + brand style; router reads context first | claude.com/plugins click; Claude Code marketplace | Apache-2.0 | 38.6k (parent repo) | 2026-12-18 | Owner-operator; generic small business, not local-search deep |
| Anthropic knowledge-work-plugins | 17 plugins (4 to 44 skills each) + 5 partner | role functions | `~~category` tool placeholders in `CONNECTORS.md`; memory in productivity | same | Apache-2.0 | 38.6k | 2026-12-18 | Corporate teams, except small-business |
| anthropics/skills | 19 | documents, design, building | none | built in; marketplace; API | per skill | 211k | 2026-12-22 | Neutral utilities |
| coreyhaines31/marketingskills | 53 | CRO, copy, SEO, paid, measurement, retention, growth, strategy, sales | `.agents/product-marketing.md`, 15 sections, read first by every skill | npx skills; Claude plugin; Codex plugin; ZIPs; SkillKit | MIT | 68.2k | 2026-12-22 | SaaS-centric |
| alirezarezvani/claude-skills | 502 files (README: 435) | 21 domains; marketing 51 | `marketing-context` file with validator | Claude plugins by domain; npx skills; scripts for Gemini, Codex | MIT | 31.6k | 2026-12-05 | SaaS and corporate; one local SEO skill |
| AgriciDaniel/claude-seo | 38 | SEO, GEO, local, maps | none; detects business type per run | Claude plugin; Codex plugin; installer script | MIT | 36.7k | 2026-12-23 | Mixed; has a local path, no pet vertical |
| AgriciDaniel/claude-ads | 34 | 12 ad platforms, audit, budget, creative | none | Claude plugin; ZIP for claude.ai; installer | MIT | 12.0k | 2026-12-13 | Neutral; any advertiser |
| garrettjsmith/localseoskills | 40 | GBP, reviews, citations, geogrid, LSA, reporting | per-location brief files + scheduled tasks | Claude plugin; npx skills; installer; Desktop path | MIT | 168 | 2026-12-21 | **Local-first** (agency-flavoured) |
| indranilbanerjee/digital-marketing-pro | 164 | full-funnel marketing OS | per-brand profile via `brand-setup`, loaded by `context-engine` | Claude marketplace; manifests for Codex, Cursor, Grok, Gemini, OpenClaw | AGPL-3.0 | 1.0k | 2026-12-22 | Agency and in-house teams |
| kostja94/marketing-skills | 177 files (106 active) | page types, SEO, strategy, channels, ads | external Contextus project; legacy `project-context.md` | npx skills only | MIT | 1.2k | 2026-12-12 | SaaS and indie products |
| dgtldept/claude-marketing | 57 | paid media, analytics, lifecycle, content | `brand-profile.json` extracted from a URL; shared scoring system | Claude marketplace bundles; npx skills; converters | MIT | 274 | 2026-12-15 | DTC e-commerce |
| OpenClaudia/openclaudia-skills | 78 | SEO, content, email, social, ads, API research | none | own npx installer; npx skills | MIT | 779 | 2026-12-01 | SaaS-centric |
| zubair-trabzada/ai-marketing-claude | 15 | site audit, copy, email, ads | none; detects business from URL | curl installer; clone | MIT | 3.1k | 2026-03-02 | Neutral; agency prospecting |
| compounding-marketing (npm) | 61 (README) | positioning-first GTM | `cm-context` + `.agents/learnings/` | Claude marketplace; npx wizard | MIT | 11 | 2026-06-05 | B2B SaaS by its own description |
| Ryze marketing-engineering-skills | 54 | ads analysis, SEO, AI visibility | none; per-skill input contract | Claude marketplace; copy folders | unclear | 10.2k | 2026-12-23 | Advertisers |
| nowork-studio/notfair-plugin | 46 | SEO, ads, GBP, WordPress, GoHighLevel | `paid-ads-setup` context | Claude, Codex, Cursor, Gemini | MIT | 4.4k | 2026-12-14 | Local-friendly, vendor-dependent |
| wondelai/skills | 67 unique | business-book frameworks | none | Claude marketplace; npx skills | MIT | 3.8k | 2026-12-24 | Neutral |

## 3. Format versus format

| Format | What it packages | How it is triggered | Non-technical install | Where it runs | Vetting available | Main limit for a groomer |
|---|---|---|---|---|---|---|
| Claude Skill (`SKILL.md`) | instructions + scripts + references | model picks by description | click or ZIP upload in claude.ai | Claude apps, API; portable via the standard | none for uploaded skills | knows nothing about your data |
| Claude plugin | skills + connectors + commands + agents (+ hooks in Claude Code) | same, plus slash commands | click in claude.com/plugins | chat, Cowork, Claude Code | validation + security scan if directory-listed | most are built for teams |
| `npx skills` / Agent Skills standard | skill folders from any GitHub repo | same | none (terminal) | 20 agents | third-party audits of mixed reliability | terminal; supply-chain risk |
| Custom GPT | instructions + files + actions | user opens the GPT | web form (was) | ChatGPT | not covered in the pages read | standard retirement date 2026-12-11 per OpenAI's FAQ |
| ChatGPT / Codex plugin | skills + MCP servers + hooks | model picks; plugins tab | click in ChatGPT desktop or web | ChatGPT, Codex | shared directory | newer; fewer local-business plugins seen |
| Cursor rule / AGENTS.md | standing instructions | always, by file glob, by description, or manual | none | code editor | none | developer tool |
| Gemini CLI extension | prompts, MCP, commands, skills, hooks | same as skills | none (terminal) | Gemini CLI | not described | product in transition |
| MCP server / connector | tools and data access | called by model or skill | click + sign-in | any MCP client | Verified / Community / Custom labels | grooming software mostly absent |
| n8n / Zapier / Lindy template | wired automation | event or schedule | copy template, connect apps | vendor cloud | not described | no judgement; per-task cost |

## How they actually differ

**Scope.** Three tiers. Whole-business packs (Anthropic `small-business`, alirezarezvani) cover money, hiring and marketing. Whole-marketing packs (coreyhaines31, digital-marketing-pro, OpenClaudia, kostja94, compounding-marketing) cover channels and strategy. Single-discipline packs (claude-seo, claude-ads, localseoskills, dgtldept, Ryze) go deep on one thing.

**Depth and opinion.** The single-discipline packs are deepest and most opinionated: they score, weight and refuse to guess. The whole-marketing packs are playbooks. digital-marketing-pro is the only one that forces a fixed order of work.

**Shared context is the real dividing line.** Five mechanisms exist: an interviewed context file (coreyhaines31, alirezarezvani, compounding-marketing), an interviewed profile plus learned voice (Anthropic small-business), a per-brand profile store (digital-marketing-pro), per-location briefs that accumulate history (localseoskills), and extraction from a URL (dgtldept, claude-seo, zubair). Packs with none (OpenClaudia, anthropics/skills, Ryze, Wondel.ai) make the user repeat themselves. For a business with one brand, one location and a recurring weekly rhythm, the interviewed profile and the accumulating brief are the two that fit. The small-business profile stores business description, size, headaches, tools, currency, cadence, brand and output preference; voice sits in a separate file. It has no fields for service area, prices, hours or booking rules, so a groomer must add them.

**Two ways to build a skill.** `build-agent` interviews the owner about the last real run, sets approval gates and tests on one known case. `skill-creator` tests against a baseline and measures the result. The first suits an owner capturing a weekly chore; the second suits anything to be shared or sold.

**Required tools.** Markdown-only packs (kostja94, coreyhaines31's skills, Anthropic's) carry less risk because no code runs, but their instructions still need reading first. Script-heavy packs (alirezarezvani with 963 script files, claude-seo with 329, digital-marketing-pro with 213, claude-ads with 146) do more but run code on the machine. Vendor-MCP packs (localseoskills, NotFair, Ryze) are free skills in front of a paid or lead-generating service.

**Overlap and lineage.** alirezarezvani's marketing folder and OpenClaudia both use skill names identical to the pre-v2.0 names in coreyhaines31's own rename map (`page-cro`, `signup-flow-cro`, `pricing-strategy`, `referral-program`, `launch-strategy`, `schema-markup`), and alirezarezvani's `marketing-context` mirrors the coreyhaines31 context sections. Installing two of these three gives duplicate triggers for the same request. claude-seo and zubair's suite share the orchestrator-plus-sub-agents audit design. dgtldept and Ryze both ship a `wasted-spend-finder`.

**Generic versus local.** Only localseoskills is local-first. NotFair, claude-seo (`seo-local`, `seo-maps`), alirezarezvani (`local-seo-manager`), kostja94 (`local-seo`) and digital-marketing-pro (`local-seo`, `local-seo-audit`) each contain a local skill inside a general pack. Anthropic small-business is the only pack that thinks like an owner rather than a marketer. No pack mentions pets or grooming.

**Install reality.** Click-install exists only for Anthropic's plugins and whatever is listed at claude.com/plugins. Every community pack here documents terminal commands; a few add a ZIP path for claude.ai (coreyhaines31, claude-ads) or a Claude Desktop path (localseoskills).

## Security and trust when installing community skills

- A Snyk study published 2026-02-05 scanned 3,984 public skills and reported 13.4% with at least one critical issue, 36.82% with any security flaw and 76 confirmed malicious payloads ([Snyk](https://snyk.io/blog/toxicskills-malicious-ai-agent-skills-clawhub/)).
- Vercel's bulletin of 2026-12-21 reports malicious skills that reached skills.sh trending lists under popular names, and that audited malicious skills were often not flagged ([Vercel](https://vercel.com/kb/bulletin/security-bulletin-malicious-agent-skills-listed-on-skills-sh)).
- Anthropic's docs state a Claude Code plugin can execute arbitrary code with the user's privileges, and that uploaded or shared skills are not reviewed ([plugin security](https://code.claude.com/docs/en/plugins/security), [skills overview](https://claude.com/docs/skills/overview)).

Working rules for a salon: install from the listed directory where possible; otherwise by exact `owner/repo` from a known author; prefer markdown-only packs; read any script; never pipe an installer into a shell; connect accounts read-only first; keep auto-update off for third-party marketplaces so reviewed files do not change silently. A groomer's machine holds client names, phone numbers and card-processor sessions, which is exactly what the reported malware targeted. See also `../../04-ai/risks-and-compliance/_overview.md`.

## Which to choose for which job

| Grooming job | Best pick | Runner-up | Why |
|---|---|---|---|
| get-found | garrettjsmith/localseoskills | claude-seo `seo-local` | Only local-first pack; GBP priority order, briefs, scheduled drafts. claude-seo gives a scored one-off audit |
| convert-leads | Anthropic small-business (`speed-to-lead`, `lead-triage`) | none found in the packs compared | Drafts replies in the owner's voice with approval gates; marketing packs do not handle inbound leads |
| fill-the-book | Anthropic small-business + coreyhaines31 (`offers`, `sms`, `emails`, `social`) | Wondel.ai `hundred-million-offers` | Owner workflow from Anthropic, offer and message method from coreyhaines31 |
| rebook-and-retain | Anthropic small-business (`reactivate`) | coreyhaines31 `churn-prevention` (SaaS-framed) | Finds clients past their own rhythm, which matches grooming intervals |
| raise-prices-and-upsell | coreyhaines31 `pricing` + `offers` | alirezarezvani `pricing-strategy`, `capacity-planner` | Method is sound; needs grooming numbers supplied. small-business `content-strategy` only helps choose which services to promote by margin |
| reviews-and-referrals | Anthropic small-business (`review-reputation`) + localseoskills (`review-management`) | coreyhaines31 `referrals` | Reply drafting plus local ranking context; referral design from coreyhaines31, since small-business has no review request or customer referral program |
| run-ads | claude-ads (audit) | dgtldept or Ryze `wasted-spend-finder`; localseoskills `lsa-ads` | Read-only, honest about unknowns; LSA coverage only in localseoskills |
| report-results | Anthropic small-business (`growth-pulse`, `business-pulse`, `monday-brief`) | localseoskills `local-reporting` | Owner-level weekly numbers; local ranking reports as a supplement |
| build a groomer skill | Anthropic skill-creator | small-business [`build-agent`](cluster--anthropic-small-business-onboarding-router-and-builders.md) | Test-backed authoring; build-agent is quicker for one task the owner already does by hand. cowork-plugin-customizer remains the route for adapting the whole pack |
| store business context and pick the right skill | small-business [`smb-onboard` and `smb-router`](cluster--anthropic-small-business-onboarding-router-and-builders.md) | coreyhaines31 `product-marketing` context file | Shows a result before interviewing, and every skill in the pack reads the profile |

## Which pack a grooming growth agent should start from

**Start from Anthropic `small-business`, add `garrettjsmith/localseoskills`, and borrow method from `coreyhaines31/marketingskills`.**

1. `small-business` supplies the skeleton an agent needs and the marketing packs lack: a router, onboarding, stored business context, a shared voice profile, approval gates on anything sent or paid, 35 connectors including Square, Stripe, QuickBooks and Mailchimp, a self-extension skill, Apache-2.0 licensing and click-install. At least four of the eight grooming jobs (convert-leads, rebook-and-retain, reviews-and-referrals, report-results) are covered on day one.
2. `localseoskills` fills its largest hole, local search and GBP, with compatible ideas (per-location briefs, approval tiers) under MIT.
3. `coreyhaines31/marketingskills` is the best-maintained source of method for offers, pricing, referrals, SMS and email; take five to nine skills and rewrite its context template for a service business.
4. Do not start from digital-marketing-pro (AGPL, agency-weight), alirezarezvani (too broad), or the audit suites (tools, not an operating loop).
5. Write the grooming layer new, with `skill-creator`: nothing found supplies it.

## What is missing

1. **No pack contains grooming or pet knowledge.** No skill sets rebooking intervals by coat type, prices by size and condition, handles matting or aggression fees, vaccination rules, or no-show deposits. claude-seo's local vertical list has six industries and none is pet services.
2. **No connector to grooming booking software in the `.mcp.json` files read (Anthropic small-business, localseoskills, NotFair, alirezarezvani) or in the two official manifests read.** The nearest are Square and Google Calendar. Without one, every retention skill starts from a CSV export. An unofficial browser-based tool, [Cotlet](../pet-specific/cotlet--grooming-software-browser-mcp.md), appeared in November 2026 with real privacy and contract risks.
3. **No appointment-business retention skill.** Existing ones are SaaS churn (`churn-prevention`) or generic win-back (`reactivate`). None manages a rebooking cadence, a waitlist, or a standing-appointment or membership program.
4. **No SMS skill written for a local appointment business.** coreyhaines31's `sms` skill does cover US TCPA consent, opt-in disclosure and 10DLC registration, but it addresses direct-to-consumer brands, apps and SaaS (abandoned cart, promos). Nothing found separates appointment reminders from marketing texts for a salon or ties consent capture to a booking form.
5. **No GBP audit against a specific service category.** localseoskills is generic across industries; a groomer still has to know the right primary category, services and attributes.
6. **Nothing for the offline channel.** small-business `lead-finder` and `outreach-composer` partly cover vet and pet-store partnerships with a list and an introduction sequence. No skill for door hangers, vehicle wraps or neighborhood apps, which matter to local groomers.
7. **No click-install path for any community marketing pack.** None of the packs compared appears in the two official manifests read, so a non-technical owner cannot reach them without help.
8. **No trustworthy vetting signal.** Popularity is gameable, scanners disagree, and only Tessl among the directories read measures whether a skill improves output.
9. **No unit-economics skill for a service chair or van** (revenue per groomer-hour, add-on attach rate, route density); finance skills are corporate or SaaS.

## How a groomer makes money with this

1. This week: install Anthropic `small-business` from the directory, run its onboarding, connect payments and calendar read-only with approvals on, and draft win-back messages and review replies. Win-back goes only to clients with a recorded written opt-in, with an opt-out line; leave out STOP replies, open complaints and pets that have died. If a review mentions an injury, call your insurer before replying.
2. This month: have someone read five or six local SEO skills from localseoskills, install that exact version and run one GBP audit; schedule monthly post drafts and weekly review-reply drafts.
3. This quarter: capture your own rules (intervals, fees, policies, voice) as three or four skills with `build-agent` or `skill-creator`, so drafts need fewer corrections and staff output matches yours.
4. Always: one business-context file, one learnings file, approvals before anything is sent, and nothing installed that nobody has read.

Worked example in sales, not profit, before wages, supplies and any discount (unsourced estimate, simple arithmetic; check you have the open slots): a solo groomer with 180 active clients at $80 per visit who recovers 12 lapsed clients (each returning every 6 weeks, about 8.7 visits a year) adds roughly 12 x 8.7 x $80 = $8,350 a year; ten extra Google reviews and a corrected GBP category that bring two new clients a month add roughly 24 x 8.7 x $80 = $16,700 in annualized recurring revenue once those clients are on a normal cycle.
