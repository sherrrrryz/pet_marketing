---
title: marketing-skills (kostja94)
domain: skills
type: skill-ecosystems-and-collections
angle: kostja94--marketing-skills
skill_name: marketing-skills
publisher: kostja94
source_url: https://github.com/kostja94/marketing-skills
kind: skill-pack
runs_on: [claude-code, cursor, codex, any-agent-skills-client]
requires: [none]
licence: MIT
cost: free
maintenance: "1.2k stars, 172 forks, last push 2026-12-12 (gh api, 2026-12-24)"
verification: read-skill-text-partial
unread: "most individual skills in the pack; this entry judges the pack as a whole"
jobs: [get-found, fill-the-book, run-ads]
grooming_fit: 2
applies_to: [salon, multi-location]
revenue_lever: acquisition
related: [coreyhaines31--marketingskills.md, comparison.md, ../seo-and-local-seo/, ../cro-and-landing-pages/]
sourcing: web-researched
last_updated: 2026-12-24
---

# marketing-skills (kostja94)

## What it is

A markdown-only marketing and SEO library aimed at people building websites and products with AI coding tools: [kostja94/marketing-skills](https://github.com/kostja94/marketing-skills).

## What it does

The repo tree holds 177 `SKILL.md` files. The README explains the number: 106 active skills across research, SEO, content, paid ads, channels, platforms and strategies, plus 3 retained brand and URL skills, plus 71 compatibility redirect entries kept so old install commands still resolve. By folder: pages 44, SEO 32, strategies 27, components 25, channels 12, paid ads 11, platforms 9, content 6, research 6, analytics 5.

Its distinctive area is page-type and site-component guidance (home, pricing, about, FAQ, contact, landing page, 404, navigation, footer, hero, CTA) and granular technical SEO (canonical, robots, indexing, crawlability, Core Web Vitals, internal links, metadata, Open Graph). There is one `local-seo` skill.

## Trigger conditions

One-sentence descriptions that state the job and then route neighbours explicitly. The local skill, for example, sends `LocalBusiness` schema to `schema-markup`, location pages to `programmatic-seo` and SaaS directories to `directory-submission`.

## Inputs and outputs

Input: a site or page and optional project context. Output: audits and specifications in markdown. Skills end with a verification step and a defined deliverable.

## Tools and connectors required

None. The README states `skills/` is entirely markdown and that a validation script checks for hidden instructions, prompt-injection patterns, executable URL schemes and credential-exfiltration directives. One script file in the whole tree.

## Method it encodes

- **Small skills, explicit boundaries.** The local SEO skill is 4.5 KB in five sections: scope and boundaries, inputs and ranking pillars, GBP hygiene with NAP and reviews, citation audit with prioritized directories, verification and deliverable. Compare 13.6 KB for the GBP skill alone in `garrettjsmith/localseoskills`.
- **Evidence-based restraint.** The README cites an independent benchmark, SkillsBench, reporting that curated skills raised average pass rate from 33.9% to 50.5% and that focused sets of at most three modules beat larger bundles ([arXiv 2602.12670](https://arxiv.org/abs/2602.12670), as summarized in the README; not independently opened). The author uses that to argue for installing few, task-relevant skills.
- **Context externalized.** Shared context moved to a separate project, Contextus (`kostja94/contextus`, 2 stars), a file-first context layer; the older `project-context.md` template remains as a fallback.

## Quality and depth

Clean, consistent, shallow-to-medium per skill, and safe to install because there is nothing executable. The page-type skills are effectively a website content specification, which is rare in other packs. Coverage of retention, reviews, SMS and offers is absent or thin; the orientation is websites and search for software products (pages like changelog, docs, API, integrations, Product Hunt launch).

## Maintenance, licence and cost

MIT, free. Install is `npx skills add kostja94/marketing-skills` with skill selection; no Claude plugin manifest in the tree, so there is no click path.

## Fit for a grooming business

Low overall, with one good use: when a salon site is being built or rebuilt, the page skills give a checklist for home, services and pricing, about, contact, FAQ and landing pages, and the technical SEO skills catch indexing mistakes. It will not help fill the book next week. Suits a salon with a web contractor; not a solo groomer on a booking-app profile page.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

1. Hand the contractor five skills: `home`, `pricing`, `faq`, `contact`, `local`. Ask for the site to pass each skill's verification list.
2. Follow the README's own advice and install at most a handful, each read first and kept at that version.
3. Use the FAQ page skill to answer the questions that cost you phone time (matting fees, vaccination rules, cancellation policy).

Example prompt: "Audit my services-and-pricing page against the pricing page skill and list what a new client still cannot find out without calling."
