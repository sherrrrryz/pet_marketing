---
title: content-creation + draft-content (Anthropic marketing plugin)
domain: skills
type: content-and-copy
angle: cluster--anthropic-marketing-content-drafting
skill_name: content-creation, draft-content
publisher: Anthropic
source_url: https://github.com/anthropics/knowledge-work-plugins/tree/main/marketing
kind: claude-plugin
runs_on: [cowork, claude-code, claude-ai]
requires: [none]
licence: Apache-2.0
cost: free (needs a paid Claude plan)
maintenance: "installed v1.2.0; upstream repo 38.6k stars, marketing folder last commit 2026-09-21 (observed 2026-12-24)"
verification: read-skill-text
jobs: [get-found, fill-the-book]
grooming_fit: 3
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [anthropic-marketing--brand-review.md, coreyhaines31--copywriting.md, comparison.md, ../../01-marketing/website-conversion-optimization/_overview.md, ../../01-marketing/local-seo-google-business-profile/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# content-creation + draft-content (Anthropic marketing plugin)

## What it is

Two skills in Anthropic's `marketing` knowledge-work plugin (v1.2.0, installed on this machine; source in [anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins/tree/main/marketing)). `draft-content` is the user-facing command (`/draft-content`); `content-creation` is a background reference skill (`user-invocable: false`) that holds the templates the command leans on. They are filed together because they cover the same six content types with the same advice.

## What it does

Drafts blog posts, social posts, email newsletters, landing-page copy, press releases and case studies, with headline options, an SEO note and a call to action.

## Trigger conditions

`draft-content` runs when the user types the command or asks to draft, write or create marketing content. `content-creation` loads on any marketing-writing request that needs channel formatting, headline options or CTAs.

## Inputs and outputs

Asks for content type, topic, audience, two to four key messages, tone and length, and will not start without them. Output is a formatted draft followed by a note on the voice applied, SEO recommendations for web content, and suggested next steps, then an offer to revise or re-cut for another channel.

## Tools and connectors required

None. The plugin's connector list (Notion, Canva, HubSpot, Ahrefs and others) is optional. Brand voice is read from a local settings file if one is configured; otherwise the skill asks, and falls back to a neutral professional tone.

## Method it encodes

- **Fixed skeletons per content type.** Blog: headline under about 60 characters with the keyword, a 100 to 150 word hook intro, three to five H2 sections, a short conclusion with CTA, and a meta description under 160 characters. Landing page: headline, subhead, hero, three or four value propositions, proof, objection handling, repeated CTA. Press release: dateline, five-Ws lead, quotes, boilerplate, contact.
- **Channel rules.** Eighth-grade reading level for blogs, short paragraphs, a subheading every 200 to 300 words, one data point or example per section; "you" language and benefits before features on web pages.
- **On-page SEO checklist.** One primary and two or three secondary keywords; primary keyword in headline, first paragraph, one subheading, meta description and slug; two or three internal links; alt text.
- **Formula lists.** Seven headline patterns, six opening-hook patterns, CTA verbs and placement rules (one primary CTA; above the fold on landing pages; end of blog posts).

It has no opinion on truthfulness of claims, no anti-AI-writing rules and no editing pass; that work is left to `brand-review`.

## Quality and depth

Shallow to medium. About 13 KB across the two files, no reference files, scripts or evals. It is a competent checklist, and the checklist is the standard advice found in any content-marketing primer. Every example is B2B SaaS (churn, A/B tests, free trials). The headline and hook formulas are the patterns other skills in this folder now ban as AI tells (the staged statistic, the contrarian opener), so output benefits from a pass through [blader--humanizer.md](blader--humanizer.md) or [coreyhaines31--copy-editing.md](coreyhaines31--copy-editing.md).

## Maintenance, licence and cost

Apache-2.0, maintained by Anthropic. Free with a Claude subscription that supports plugins.

## Fit for a grooming business

Useful as the default "write me a blog post" path because it is already installed and needs nothing connected. What transfers: blog structure, the on-page checklist, press-release format for a grand opening or a charity wash. What does not: the audience prompt (role, industry, seniority), "get a demo" CTAs, and the case-study template built around metrics. It knows nothing about local intent, so the owner has to supply the town, neighbourhoods, breeds and service names, and ask for "Book online" or "Call" as the CTA.

## How a groomer makes money with this

- Publish one local-intent post a month that answers a question clients ask at the counter (matting, de-shedding season, puppy first groom), each ending in a booking link. Service and city pages matter more than blog volume; see [local SEO](../../01-marketing/local-seo-google-business-profile/_overview.md).
- Write a press release for a new location or a rescue partnership and send it to the neighbourhood paper.
- Re-cut the same post as a newsletter item instead of writing twice.

Example prompt: "/draft-content Blog post, 700 words, for dog owners in [town] searching 'how often should a doodle be groomed'. Key messages: every 4 to 6 weeks, brushing between visits, what matting costs. Tone warm and plain. CTA: book a de-matting assessment at [URL]. Do not invent statistics."
