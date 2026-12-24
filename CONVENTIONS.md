# Pet Grooming Growth Knowledge Graph — Conventions

**Mission:** a knowledge graph that teaches pet grooming business owners in the US / North America how to make more money. Audience business types: independent salons, mobile / house-call groomers, home-based solo groomers, multi-location chains and franchises.

**Language:** English only.

## Top-level domains (one folder each, one owner session each)

| Folder | Scope |
|---|---|
| `01-marketing/` | General marketing and growth knowledge (strategy, channels, pricing, retention, analytics, copy, local/SMB marketing) |
| `02-pet-grooming/` | The grooming trade and business itself (services, operations, pricing, staffing, economics, regulation, equipment, customers) |
| `03-pet-marketing/` | Marketing applied to the pet industry and grooming specifically (pet-owner behavior, channels, playbooks, competitors, case studies) |
| `04-ai/` | AI as it applies to the three domains above (AI for marketing, AI for grooming ops, AI for pet marketing, tools, prompts, workflows, risks) |

Only write inside your own domain folder. Cross-reference other domains by relative path; never edit them.

## Structure inside a domain

```
NN-domain/
  _taxonomy.md          # full list of knowledge types in this domain, with status per type
  _progress.md          # running log: what is done, what is next, what is blocked
  <type-slug>/          # one folder per knowledge type
    _overview.md        # what this type is, why it matters for grooming revenue, map of its files
    <angle-slug>.md     # one file per angle / sub-topic
```

Angles to break each type down by (use all that apply, add others): fundamentals and definitions; frameworks and mental models; step-by-step playbooks; numbers and benchmarks; tools and vendors; by business type (salon / mobile / home-based / multi-location); by stage (launch / fill the book / raise prices / scale); mistakes and failure modes; examples and case studies; scripts and templates; metrics and how to measure; revenue impact estimate.

## File format

Every knowledge file starts with this frontmatter:

```markdown
---
title: <title>
domain: marketing | pet-grooming | pet-marketing | ai
type: <type-slug>
angle: <angle-slug>
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition | retention | pricing | upsell | capacity | cost | referral | other
related: [<relative paths to related files, any domain>]
sourcing: web-researched | model-knowledge | mixed
last_updated: 2026-12-24
---
```

Then the body. Every file must end with a section `## How a groomer makes money with this` giving concrete actions.

## Sourcing rules

- Use both web research and your own knowledge.
- A statistic, price, benchmark, regulation or named case study from the web carries an inline source link next to the claim.
- A figure from your own knowledge with no source is marked `(unsourced estimate)`. Never invent a source, a URL, a quote or a study.
- Regulations vary by state: name the state, and say when something needs checking locally.
- Do not copy source text. Summarize in your own words; at most one short quote per file.

## Quality bar

Specific over generic. A file a salon owner could act on tomorrow beats a survey. Numbers, scripts, checklists, worked examples with dollar math. No filler, no duplicated content across files — link instead.
