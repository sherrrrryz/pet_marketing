---
title: aeo (alirezarezvani / claude-skills)
domain: skills
type: ai-search-optimization
angle: alirezarezvani--aeo
skill_name: aeo
publisher: Alireza Rezvani (alirezarezvani/claude-skills)
source_url: https://github.com/alirezarezvani/claude-skills/blob/main/marketing-skill/skills/aeo/SKILL.md
kind: claude-skill
runs_on: [claude-code, codex, gemini-cli, cursor]
requires: [Python 3 to run the three scripts; optional requests and beautifulsoup4 for URL mode]
licence: MIT
cost: free
maintenance: "31,597 stars, last push 2026-12-05 (observed 2026-12-24)"
verification: read-skill-text-partial
unread: "no record of reading its five reference files or three scripts"
jobs: [get-found]
grooming_fit: 2
applies_to: [salon, multi-location]
revenue_lever: acquisition
related: [coreyhaines31--ai-seo.md, calm-north--optimize-for-ai.md, incrementors--n8n-ai-brand-visibility-tracker.md, comparison.md, ../../04-ai/ai-x-marketing/ai-search-and-aeo/content-and-schema-for-llms.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# aeo (alirezarezvani / claude-skills)

## What it is

The answer-engine skill in the marketing folder of `alirezarezvani/claude-skills`, a 400+ skill library mirrored for Claude Code, Codex, Gemini CLI and others ([repo](https://github.com/alirezarezvani/claude-skills)). The brief for this research listed an `ai-seo` skill in this pack; it no longer exists as a folder. The `aeo` skill's reference list says two of its reference files were merged in from the former `ai-seo` skill. The skill is a 226-line `SKILL.md`, five reference files and three Python scripts. I read most of the skill text and none of the references or script code.

## What it does

Three jobs, each tied to a script: score a page or draft on E-E-A-T and structure (`aeo_audit.py`), produce a rewritten variant (`aeo_optimizer.py`), and keep a local ledger of citations observed in AI answers (`citation_tracker.py`).

## Trigger conditions

When content should be cited by ChatGPT, Perplexity, Claude or Gemini, and before rewriting it. The skill lists when *not* to use it: pure click-through SEO, brand-voice content with no factual claims, and breaking news.

## Inputs and outputs

Input: a URL or a markdown file, plus an `--industry` flag. Output: a markdown or JSON audit with a 0–100 composite, four dimension scores and the top three fixes with estimated point gains; an optimized copy of the content; and a citation ledger exportable to CSV, stored under the user's home directory.

## Tools and connectors required

Python 3. The scripts are described as standard-library only, with two optional packages for fetching URLs. No API keys, no connector. The citation tracker does not query any assistant: a human pastes in each citation they saw.

## Method it encodes

- **Pre-flight on bot access.** Check `robots.txt` against a crawler matrix first; a blocked bot is always the first fix.
- **E-E-A-T as the score.** Experience (first-person, dated evidence), expertise (bio, credentials, sources), authoritativeness (authority backlinks, schema), trust (HTTPS, contact details, corrections policy, density of verifiable claims).
- **Three rewrite intensities:** conservative, balanced and aggressive, defined by the share of words changed. The optimizer adds numbered references, moves verifiable claims into the opening, and injects FAQ, HowTo or Article schema.
- **Industry thresholds.** Eight industries (SaaS, healthcare, finance, legal, e-commerce, B2B, media, education) with minimum scores and must-have signals.
- **Stated anti-patterns:** keyword stuffing, unreviewed AI text, link wheels, schema spam, optimizing for one assistant, ignoring SEO.
- Some framing is contestable. It describes AEO success as arriving on "LLM training cycles" and says assistants' citation patterns are highly correlated because of shared training data; other skills in this category report low overlap between engines and stress live retrieval over training. It also names GPTBot, ClaudeBot and Google-Extended as the bots to unblock, which other packs classify as training or control tokens rather than the search crawlers.

## Quality and depth

The only general skill here with runnable scoring and a built-in tracking ledger, which makes results repeatable. But a script can only count surface signals, and an "aggressive" automatic rewrite that adds references and schema is a risk if nobody checks the facts. FAQ and HowTo schema injection ignores the retirement of those Google rich results noted by other skills.

## Maintenance, licence and cost

MIT, free. 31,597 stars, last push 2026-12-05 (observed 2026-12-24).

## Fit for a grooming business

**Local coverage: none.** The word "local" appears only for local file storage. No Google Business Profile, reviews, Yelp, Bing Places or maps, and no local-services industry among the eight profiles. A groomer's site would be scored against SaaS or e-commerce expectations (case studies with metrics, analyst quotes, return policy) that do not describe a good salon page. Running Python scripts is also a hurdle for most owners. The one piece worth borrowing is the idea of the ledger: a dated record of which assistant recommended you for which question. A spreadsheet does the same job, and an [n8n template](incrementors--n8n-ai-brand-visibility-tracker.md) automates it.

## How a groomer makes money with this

1. Keep a simple citation ledger: date, assistant, question, were we named, who was. Review it monthly.
2. If someone on the team is comfortable with a terminal, have them first read the instructions and scripts (the scripts were not opened here) and keep to that version. Then run the audit on the two longest informational pages (for example a breed coat-care guide) in conservative mode and check every added reference by hand.
3. Do not let any tool auto-inject schema; a wrong price or rating in markup is worse than none.

Example prompt: "Audit my 'Doodle grooming guide' page with the aeo skill, e-commerce profile, markdown output. List the top three fixes, then show a conservative rewrite of the first section only. Do not add any statistic or source I have not given you."
