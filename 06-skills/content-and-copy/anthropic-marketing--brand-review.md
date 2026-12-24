---
title: brand-review (Anthropic marketing plugin)
domain: skills
type: content-and-copy
angle: anthropic-marketing--brand-review
skill_name: brand-review
publisher: Anthropic
source_url: https://github.com/anthropics/knowledge-work-plugins/tree/main/marketing/skills/brand-review
kind: claude-plugin
runs_on: [cowork, claude-code, claude-ai]
requires: [none]
licence: Apache-2.0
cost: free (needs a paid Claude plan)
maintenance: "installed v1.2.0; upstream repo 38.6k stars, marketing folder last commit 2026-09-21 (observed 2026-12-24)"
verification: read-skill-text
jobs: [raise-prices-and-upsell, fill-the-book]
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [tribe-ai--brand-voice.md, arnabbagxd--brand-voice.md, cluster--anthropic-marketing-content-drafting.md, comparison.md, ../../01-marketing/legal-compliance/_overview.md, ../../03-pet-marketing/price-increases-and-communication/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# brand-review (Anthropic marketing plugin)

## What it is

A review skill in Anthropic's `marketing` plugin (v1.2.0, installed locally; source at [anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins/tree/main/marketing/skills/brand-review)). It checks a draft against a brand voice and style guide and screens for risky claims. It is the longest skill in the plugin because it also carries a full template for writing the voice guide in the first place.

## What it does

Audits one or several pieces of content for voice, terminology, messaging and style-guide compliance, rates each issue by severity, rewrites the worst offenders, and lists legal or compliance flags separately. Can also help the user document a brand voice from scratch.

## Trigger conditions

The `/brand-review` command, or a request to review, check or audit content against brand guidelines before it ships.

## Inputs and outputs

Input: pasted text, a file, a URL or a batch, plus a style guide (from local settings, pasted, or described in a sentence). Output: a summary, a findings table (issue, location, severity, suggestion), before/after rewrites for the top three to five issues, and a legal flags list. It then offers to apply all fixes, fix only high-severity items, or document the voice.

## Tools and connectors required

None. A knowledge-base connector (Notion or similar) is optional for pulling the guide. Without any guide it runs a generic clarity, consistency and professionalism review.

## Method it encodes

- **Two modes.** With guidelines: voice and tone, terminology, messaging pillars, style mechanics. Without: clarity, consistency, professionalism.
- **Always-on claims screen**, guide or no guide: unsupported superlatives ("best", "only"), health or financial claims and guarantees needing disclaimers, competitor comparisons, testimonials without attribution or disclosure, and text that looks closely paraphrased from elsewhere.
- **Severity scale.** High means the text contradicts the voice, carries compliance risk or undermines the message; medium is inconsistent; low is preference.
- **Voice documentation framework.** Personality as a person; three to five attributes each written as "we are / we are not / sounds like / does not sound like"; seven spectrums (formality, authority, emotion, complexity, energy, humour, innovation); tone by channel and by situation, including a row for bad news such as a price increase (honest, respectful, solution-oriented).
- **Voice fixed, tone flexes.** The attributes never change; context dials them up or down.
- **Style sheet.** Oxford comma, heading case, numbers, exclamation marks, emoji by channel, preferred and avoided terms, inclusive language.

## Quality and depth

Medium to deep (about 13 KB, single file, no scripts or evals). The review rubric and the output format are concrete and reusable. The embedded style examples are generic software-company ones. It does not verify claims against evidence; it only flags them.

## Maintenance, licence and cost

Apache-2.0, Anthropic-maintained, free with a plan that supports plugins.

## Fit for a grooming business

Strong with light adaptation. A solo groomer rarely has a style guide, but the "we are / we are not" template can be filled in twenty minutes and then reused for every piece of copy. The claims screen maps directly onto grooming risks: "best groomer in [town]", "certified", "vet-approved", "hypoallergenic", "safe for all dogs", sedation-free promises, and before/after photos or testimonials used without consent. The price-increase tone row is exactly the register a rate letter needs. Product-name and trademark sections are baggage.

## How a groomer makes money with this

- Write the voice guide once, save it, and run every web page, policy and letter through the review so a second groomer or a front-desk hire sounds like the owner.
- Run the claims screen over the website before a price increase: a premium price is easier to hold when nothing on the page reads as puffery. See [legal compliance](../../01-marketing/legal-compliance/_overview.md).
- Review the price-increase letter for tone before it goes to the client list; see [price-increase communication](../../03-pet-marketing/price-increases-and-communication/_overview.md).

Example prompt: "/brand-review Here is my new matted-coat policy and my price-increase letter. Our voice: kind, plain-spoken, never scolding, never salesy; we say 'pet parents' not 'customers'; no exclamation marks. Flag anything that sounds like blame, any claim I can't prove, and give me fixed versions."
