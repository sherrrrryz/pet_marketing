---
title: copywriting + article-content (kostja94/marketing-skills)
domain: skills
type: content-and-copy
angle: cluster--kostja94-copywriting-and-article
skill_name: copywriting, article-content
publisher: kostja94
source_url: https://github.com/kostja94/marketing-skills/tree/main/skills/content
kind: skill-pack
runs_on: [claude-code, codex, cursor, any-agent-skills-client]
requires: [none]
licence: MIT
cost: free
maintenance: "1.2k stars, last push 2026-12-12, both skills v2.0.0 (observed 2026-12-24)"
verification: read-skill-text
jobs: [get-found, convert-leads]
grooming_fit: 3
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [coreyhaines31--copywriting.md, cluster--alirezarezvani-content-skills.md, comparison.md, ../../01-marketing/legal-compliance/_overview.md, ../../01-marketing/website-conversion-optimization/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# copywriting + article-content (kostja94/marketing-skills)

## What it is

Two writing skills in the `content` folder of [kostja94/marketing-skills](https://github.com/kostja94/marketing-skills), an MIT-licensed library of marketing and SEO workflows installed with `npx skills add kostja94/marketing-skills --skill <name>`. The README advises installing two or three skills per task instead of the whole library. They are filed together because they share one house style: dense rules, explicit ownership boundaries, compliance citations and a four-way fact labelling in the output.

## What it does

- `copywriting`: short conversion copy, meaning headlines, value propositions, CTAs and objection handling.
- `article-content`: the body of a new blog post, guide or other long-form piece.

Page layouts are deliberately out of scope. The pack's page skills (including service, pricing and refund-policy pages) are now stubs that redirect to a separate repository, [kostja94/pagina](https://github.com/kostja94/pagina), whose `page-builder` skill holds the page rules; that belongs to the landing-pages category and was only spot-checked here.

## Trigger conditions

Persuasive short-form messaging for `copywriting`; blog posts, guides and long-form drafts for `article-content`. Each description names the sibling skill to use for the other job and for SEO tuning or schema.

## Inputs and outputs

Both read a root project file (`{project}.md`) if present for voice, audience, positioning and approved proof. `copywriting` returns the framework chosen and why, two or three headline and subhead options, an objection-aware body structure and CTA variants. Both split their final report into **observed** (verified sources), **inferred**, **proposed** and **unverified**.

## Tools and connectors required

None. `article-content` will run a repository's own lint or link checks if they exist.

## Method it encodes

`copywriting`:
- Above the fold must answer four questions at once: what it is, who it is for, the outcome, the next action.
- Match the landing-page promise to the ad or email that sent the visitor.
- Four frameworks with a use for each: PAS, AIDA, BAB, FAB.
- Proof over hype; handle objections next to the CTA without hiding fees or renewal terms.
- CTA wording tied to named WCAG 2.2 success criteria.
- Hard refusals: no invented urgency, scarcity counts, discounts, benchmarks or reviews; no AI-written testimonials; disclosure of incentives, citing the FTC's reviews rule (16 CFR Part 465) and endorsement guides.

`article-content`:
- Reject the stock outline (definition, benefits, steps, trends, FAQ). Three gates before drafting: a standalone-value test, a **topic-swap test** (if the headline and thesis still read fine with another topic swapped in, rewrite), and a section-necessity test.
- One canonical page owns each definition or price rule; other pages link to it.
- Answer first; choose paragraphs, bullets, numbered steps or tables by the meaning of the content.
- Ground claims in dated primary sources and first-hand evidence; no invented testing or author personas.
- Bridge to the product only where it helps the reader; no CTA quota.
- Avoid scaled low-value rewrites; put affiliate disclosures before recommendations.

Neither skill will publish or change a live site without explicit approval.

## Quality and depth

Medium in length (about 6 KB each, no reference files) but high in density and unusually strict. The compliance grounding and the observed/inferred/proposed/unverified split are the best in this category for keeping an agent honest. The cost is readability: the skills are written as compressed rule lists with few examples, so a non-marketer gets less guidance on what good looks like than from the coreyhaines31 skills.

## Maintenance, licence and cost

MIT, free, updated this month. A smaller project with a single maintainer.

## Fit for a grooming business

`article-content` is the best check against the generic pet-care blog post: the topic-swap test fails any article that would read the same for a salon in another city. The canonical-owner rule suits a grooming site well (prices live on the pricing page; the blog links to it instead of repeating numbers that will go stale after the next increase). The FTC rules on testimonials and fake reviews apply to a salon exactly as written; see [legal compliance](../../01-marketing/legal-compliance/_overview.md). Baggage: developer-site assumptions (MDX, routes, validators), and a tone that expects the user to know the acronyms.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Use `copywriting` for the top of each service page and make it answer the four questions in one screen.
- Use the unverified list as a checklist of proof to collect before publishing.
- Keep one pricing page as the single source so a price increase is one edit.

Example prompt: "Use article-content to draft a post for my salon in [town]: 'What a matted coat costs you and your dog'. Run the topic-swap test and tell me what makes this ours. Link to our pricing page instead of quoting prices. List anything unverified separately."
