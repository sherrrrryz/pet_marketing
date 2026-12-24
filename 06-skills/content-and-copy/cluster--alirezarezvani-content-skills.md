---
title: Content skills in alirezarezvani/claude-skills (content-production, content-humanizer, copywriting, copy-editing, content-strategy, content-creator)
domain: skills
type: content-and-copy
angle: cluster--alirezarezvani-content-skills
skill_name: content-production, content-humanizer, copywriting, copy-editing, content-strategy, content-creator (deprecated)
publisher: Alireza Rezvani (alirezarezvani)
source_url: https://github.com/alirezarezvani/claude-skills/tree/main/marketing-skill/skills
kind: skill-pack
runs_on: [claude-code, codex, gemini-cli, any-agent-skills-client]
requires: [Python 3 for the bundled scripts (optional)]
licence: MIT
cost: free
maintenance: "31.6k stars, last push 2026-12-05; skill frontmatter dated 2026-03-06 (observed 2026-12-24)"
verification: read-skill-text-partial
unread: "no record of reading its 20 reference files or nine scripts"
jobs: [get-found, convert-leads]
grooming_fit: 3
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [coreyhaines31--copywriting.md, coreyhaines31--copy-editing.md, coreyhaines31--content-strategy.md, blader--humanizer.md, comparison.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Content skills in alirezarezvani/claude-skills

## What it is

Six content skills inside the `marketing-skill` folder of [alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills/tree/main/marketing-skill/skills), a large multi-discipline pack. They are filed as one cluster because three of them are close relatives of the coreyhaines31 skills of the same name and the others form one pipeline. The SKILL.md files were read; the reference files and Python scripts were seen in the file tree but not opened.

## What it does

- `content-production`: takes a topic to a finished article in three modes: research and brief, draft, optimise and polish.
- `content-humanizer`: detects AI patterns, removes them, then injects brand voice.
- `copywriting`, `copy-editing`, `content-strategy`: page copy, seven-sweep editing and topic planning.
- `content-creator`: a deprecated redirect to the two skills that replaced it.
- A `brand-guidelines` skill also exists; it is mostly visual identity and includes Anthropic's own colours, so it belongs to the design category.

## Trigger conditions

"Write a blog post / article / guide" for production; "sounds like ChatGPT", bland or stiff for the humanizer; headline, tagline, CTA or page copy for copywriting; polish, shorten or fix wording for editing; "what should I write" for strategy.

## Inputs and outputs

All read `.claude/product-marketing-context.md` if present. Production asks in one message for topic, keyword, audience, goal, length and existing content to link to, and outputs a brief, a draft and a publish-ready version. The humanizer asks for one example of writing the user likes and returns an audit, a rewrite and optionally a 0 to 100 score. The pack's shared output style is bottom line first, with confidence tags.

## Tools and connectors required

None required. The distinguishing feature is bundled Python scripts: an SEO optimiser, a content scorer, quality gates and a brand-voice analyser in production; a humanizer scorer; a headline scorer; an AI-content detector and readability scorer in editing; a topic-cluster mapper in strategy. They need a local Python and a file path, so they suit Claude Code more than a chat window. Without them the skills fall back to the manual checklists.

## Method it encodes

- **Production.** Study the top five to ten ranking pieces and find the gap; collect three to five citable sources before drafting, and never write "studies show" without the study; fill a brief template; outline first; an intro that names the reader's situation in three or four sentences; each section states its point first, proves it, gives one action. Then run the SEO and readability tools and fix what they flag.
- **Humanizer.** Seven categories of tell rated by severity (filler vocabulary, hedging chains, dash overuse, identical paragraph shapes, vagueness, false authority, the recap conclusion). Replace, never just delete. Scores under 60 mean rewrite instead of patch. Voice injection through anecdote, direct address, stated opinions, asides and a rhythm signature. It flags when voice guidance is missing instead of guessing, and admits its word list is a snapshot that dates.
- **Copywriting, copy-editing, content-strategy.** The same structure and wording as the coreyhaines31 skills at an earlier revision (same context questions, principles, page framework and Seven Sweeps), plus the script hooks and three sections on proactive triggers, output artifacts and communication style. They lack the newer diagnosis step, claim-substantiation rules and the long AI-tell blacklist.

## Quality and depth

Medium. Production (11 KB) and the humanizer (15 KB) are original and practical. The three relatives are thinner than the current upstream versions. The scripts give a repeatable number, which is attractive, but a score from a word-list script is a proxy and can be gamed. The humanizer's own before/after example swaps one set of tells for another (a "nobody says this out loud" opener and a punchy closer), which blader's and Haines's rules would flag.

## Maintenance, licence and cost

MIT, free. The repository is active; these skill files carry a March 2026 date and version 1.0.0.

## Fit for a grooming business

`content-production` is the most complete blog-post pipeline here and suits a groomer publishing local-search articles, provided the owner supplies the local facts; it states its experience as B2B SaaS and developer tools. The "find what ranks and fill the gap" step works for local queries too. For page copy and editing, prefer the upstream [coreyhaines31--copywriting.md](coreyhaines31--copywriting.md) and [coreyhaines31--copy-editing.md](coreyhaines31--copy-editing.md). For humanizing, [blader--humanizer.md](blader--humanizer.md) is more careful about preserving facts and voice.

## How a groomer makes money with this

- Before installing, have someone technical read the instructions and scripts (the scripts were not opened here), and keep to that version.
- One researched, cited local article per month on a question with search demand, ending in a booking link.
- Use the brief step to make the agent show its sources before it writes, which keeps invented pet-health claims out of the post.

Example prompt: "Use content-production, mode 1 then 2. Topic: 'summer shave-downs for double-coated dogs: when it helps and when it harms'. Audience: owners in [hot-climate town]. Find what currently ranks, cite veterinary or breed-club sources for every health claim, and end with a booking link for a de-shed treatment."
