---
title: content-strategy (coreyhaines31/marketingskills)
domain: skills
type: content-and-copy
angle: coreyhaines31--content-strategy
skill_name: content-strategy
publisher: Corey Haines (coreyhaines31)
source_url: https://github.com/coreyhaines31/marketingskills/tree/main/skills/content-strategy
kind: skill-pack
runs_on: [claude-code, codex, cursor, windsurf, any-agent-skills-client]
requires: [none (web search helps)]
licence: MIT
cost: free
maintenance: "68.2k stars, last push 2026-12-22, skill v2.1.9 (observed 2026-12-24)"
verification: read-skill-text-partial
unread: "no record of reading its two reference files"
jobs: [get-found]
grooming_fit: 3
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [anthropic-small-business--content-strategy.md, cluster--alirezarezvani-content-skills.md, comparison.md, ../../01-marketing/local-seo-google-business-profile/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# content-strategy (coreyhaines31/marketingskills)

## What it is

The planning skill in the [marketingskills](https://github.com/coreyhaines31/marketingskills/tree/main/skills/content-strategy) pack. It decides what to write, in what order, and why, and hands the writing itself to `copywriting`.

## What it does

Builds content pillars and topic clusters, scores and ranks topic ideas, and sets the mix of an editorial calendar. Also answers "why do our posts bring no customers?"

## Trigger conditions

Requests to plan content, choose or prioritise topics, or build a calendar or roadmap. Writing, SEO audits and social content are routed to other skills.

## Inputs and outputs

Asks about the business and its ideal customer, what customers ask before buying and object to, existing content and resources, and competitors. Output: three to five pillars with rationale, a list of priority topics (each tagged searchable or shareable, with content type, keyword, buyer stage and the customer evidence behind it), and a cluster map.

## Tools and connectors required

None. It suggests web searches of forums and competitor blogs for ideas and reads keyword data if the user has it.

## Method it encodes

- **Searchable or shareable.** Every piece must capture existing search demand, or spread because it says something new, or both; search comes first.
- **Information-gain gate.** Before committing to a search piece, read the current top results and write one sentence on what yours adds that none of them has. If that sentence cannot be written, do not write the piece.
- **Scoring.** Customer impact 40%, fit with what the business sells 30%, search potential 20%, resources 10%; score each 1 to 10 and rank.
- **Calendar split** of roughly 60% searchable, 30% shareable, 10% experimental, offered as a starting ratio.
- **Idea sources** in order of trust: keyword data, call transcripts, surveys, forums, competitor gaps, front-line staff.
- **Create once, distribute twice.** One strong piece re-cut for every channel, with the audience routed from borrowed channels to rented ones to owned ones (the email list). It warns against building on platforms the business does not control.
- **Per-format discipline**, such as writing ten title options before drafting a post.
- Most content can live under `/blog`; dedicated hub structures are for rare cases.

## Quality and depth

Deep (19 KB, two reference files, evals). The information-gain gate and the weighted score are concrete and usable. Buyer-stage keyword tables, case-study roundups and the headless-CMS reference are aimed at software companies with a content team.

## Maintenance, licence and cost

MIT, free, current.

## Fit for a grooming business

Useful after re-framing. A groomer's "content strategy" is small: service pages, a few city or neighbourhood pages, a short FAQ, and perhaps one post a month. The skill over-plans for that, and its instinct to build many articles can pull an owner away from the pages that convert. What is worth keeping:

- The information-gain gate stops a groomer publishing the hundredth generic "how often to groom your dog" article. A local salon's information gain is local and first-hand: breed mix in the area, photos of real coats, local seasons, their own prices and policies.
- The idea sources translate directly: questions asked at drop-off, review text, texts from clients, the neighbourhood Facebook group.
- The 40/30/20/10 score keeps effort on topics tied to a paid service.
- "Owned beats rented" is a sound argument for collecting client emails and phone numbers instead of relying on Instagram reach.

For deciding what to promote this month from sales data, [anthropic-small-business--content-strategy.md](anthropic-small-business--content-strategy.md) is the better fit; the two are complementary.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Pick three pillars that match paid services (for example doodle coat care, de-shedding, puppy first grooms) and write one substantial page per pillar with a booking link, before any blog posts.
- Score ten candidate topics and write only the top three.
- Turn each page into a Google Business Profile post and an item in a newsletter sent only to people who agreed to it, with an unsubscribe link and your postal address; see [local SEO](../../01-marketing/local-seo-google-business-profile/_overview.md).

Example prompt: "Plan six months of content for a one-location grooming salon in [town]. I can write one piece a month. Here are 30 questions clients asked us at the desk and my service list with prices. Score the topics, apply the information-gain gate against what already ranks locally, and give me six titles, each tied to a service I sell."
