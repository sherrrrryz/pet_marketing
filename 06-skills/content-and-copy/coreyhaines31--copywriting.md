---
title: copywriting (coreyhaines31/marketingskills)
domain: skills
type: content-and-copy
angle: coreyhaines31--copywriting
skill_name: copywriting
publisher: Corey Haines (coreyhaines31)
source_url: https://github.com/coreyhaines31/marketingskills/tree/main/skills/copywriting
kind: skill-pack
runs_on: [claude-code, codex, cursor, windsurf, any-agent-skills-client]
requires: [none]
licence: MIT
cost: free
maintenance: "68.2k stars, last push 2026-12-22, skill v2.4.1 (observed 2026-12-24)"
verification: read-skill-text
jobs: [convert-leads, get-found, raise-prices-and-upsell]
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [coreyhaines31--copy-editing.md, blader--humanizer.md, cluster--alirezarezvani-content-skills.md, robpalmer99--direct-response-copy.md, comparison.md, ../../01-marketing/website-conversion-optimization/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# copywriting (coreyhaines31/marketingskills)

## What it is

The page-copy skill in Corey Haines's [marketingskills](https://github.com/coreyhaines31/marketingskills) pack, installed with `npx skills add coreyhaines31/marketingskills` and usable in any agent that follows the Agent Skills spec.

## What it does

Writes or rewrites homepage, landing, pricing, feature and about-page copy, and answers "which headline or promise should I lead with?"

## Trigger conditions

Requests to write or rewrite page copy or choose a lead message. The description hands editing to `copy-editing`, email to `emails` and offer design to `offers`.

## Inputs and outputs

Reads `.agents/product-marketing.md` first if it exists (a shared context file created by the pack's `product-marketing` skill), then asks only for what is missing: page purpose and the one action wanted, audience and their objections, the offer and proof, traffic source. Output is copy by section, short annotations, two or three alternatives for headlines and CTAs, and meta title and description. A one-line fix returns only the changed line with a reason.

## Tools and connectors required

None.

## Method it encodes

- **Diagnose before drafting.** Three situations: a blank brief or generic text (build the argument, with latitude on angle but never on facts); a draft with a real voice (restore it, keep the writer's vocabulary and emphasis); a point edit (touch only what was asked). The diagnosis is stated in one line with evidence.
- **Decompose and lock.** Draft two or three candidates per unit (headline, subhead, each section), keep the best, fix its worst flaw, lock it, then read the whole page once.
- **Three-question gate** for every line: can the reader picture it, can it be proven true or false, could a competitor print the same sentence. Lines that fail get rewritten from facts or marked `[NEED: ...]`.
- **Ration the punch.** Most lines plain and specific; one or two punchy moments per page.
- **Claims must be supportable.** A declined claim is named, the closest supportable version offered, and the evidence that would unlock it stated. It lists four ways unsupported claims creep back, including credentials nobody supplied ("licensed", "certified", "expert").
- **No AI tells.** Hard bans on staged contrasts, negation lists, trailing pile-ons, self-answered questions and stock openers; no em dashes in short copy; a 12-section reference list with rewrites and a self-check.
- Standard page skeleton (hero, proof, problem, benefits, how it works, objections, final CTA), plus a compact landing-page template that suits an ad page. A built page's CTA must work, and a tap-to-call link counts.

## Quality and depth

Deep. The main text (about 18.6 KB) and all three reference files (AI tells, page frameworks, transitions) were read. It credits the diagnosis and gate to another MIT-licensed skill (Profound's `improved-copywriting`). Strongest feature: it refuses to invent proof and tells the client what to go and get. Nearly every example is software.

The reference files are looser than the main text:

- The frameworks file repeats conversion, sales-cycle and referral lift figures from the author's own book. Treat them as unverified and do not quote them.
- Its page templates have slots for a guarantee, an urgent call to action and large customer counts. Fill them only with a guarantee the salon honours, a real deadline and a real count; otherwise delete the slot.
- The transitions file offers stock phrases that the AI-tells file bans. Tell the agent the ban wins.

## Maintenance, licence and cost

MIT, free, pushed two days before this was written.

## Fit for a grooming business

The best general-purpose choice for service-page and homepage copy. The swap test ("could the salon down the road print this sentence?") is the right discipline for a market where every site says "we treat your dog like family". The credential rule is directly relevant: it will not write "certified groomer" unless the owner supplies the certification. Software habits to translate: "free trial" becomes "Book online" or tap-to-call; logos become review counts and before/after photos; plans become packages by size and coat.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Rewrite each service page so it names the dog, the problem and the result, with a starting price and a working booking button; see [service and pricing pages](../../01-marketing/website-conversion-optimization/_overview.md).
- Use the `[NEED: ...]` flags as a to-do list: collect the review count, the certification, the photo permission.
- Fix a single weak headline without letting the agent rewrite the page.

Example prompt: "Write the service page for our de-shedding treatment. Audience: owners of huskies, labs and shepherds in [town] tired of hair on everything. One action: book online. Proof I have: 212 Google reviews at 4.9, 9 years open, photos of the undercoat we remove. Starting price $85. Do not claim anything I haven't given you."
