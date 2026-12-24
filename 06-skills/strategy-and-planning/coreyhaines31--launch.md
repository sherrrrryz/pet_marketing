---
title: launch (coreyhaines31/marketingskills)
domain: skills
type: strategy-and-planning
angle: coreyhaines31--launch
skill_name: launch
publisher: Corey Haines (coreyhaines31)
source_url: https://github.com/coreyhaines31/marketingskills/tree/main/skills/launch
kind: skill-pack
runs_on: [claude-code, codex, cursor, any agent supported by npx skills]
requires: [none]
licence: MIT
cost: free
maintenance: "68.2k stars, last push 2026-12-22, skill v2.3.0 (observed 2026-12-24)"
verification: read-skill-text-partial
unread: "the text after line 75, seen in outline, and three reference files"
jobs: [fill-the-book]
grooming_fit: 2
applies_to: [salon, mobile, multi-location]
revenue_lever: acquisition
related: [comparison.md, anthropic-marketing--campaign-plan.md, coreyhaines31--offers.md, cluster--digital-marketing-pro-campaign-and-pricing.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# launch (coreyhaines31/marketingskills)

## What it is

A launch-strategy skill for software products and features in Corey Haines's pack, read at [github.com/coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/main/skills/launch) (first 75 lines in full, the rest by outline).

## What it does

Plans a launch as a sequence rather than a day: which channels to use, whether the product is ready, phased release from internal to full, Product Hunt tactics, post-launch follow-through and how to keep announcing after launch. It ends with pre-launch, launch-day and post-launch checklists.

## Trigger conditions

Planning a product or feature launch, asking whether it is ready, when to announce or how to get noticed; betas, early access, waitlists, release notes. Offers and post-launch marketing are routed to sibling skills.

## Inputs and outputs

Reads the shared context file, asks task-specific questions, returns a phased plan and checklists in prose.

## Tools and connectors required

None.

## Method it encodes

Two ideas carry it. First, the ORB channel model: owned channels (email list, blog, community) compound and should receive all traffic; rented channels (social platforms, marketplaces) give reach but change their rules; borrowed channels are other people's audiences. Pick one or two of each and always funnel back to owned. Second, launching is repeated: a five-phase path (internal, alpha, beta, early access, full) with a readiness gate, and a habit of treating every meaningful improvement as a small launch, with guidance on which updates deserve an announcement. The examples seen are software companies (Superhuman's waitlist and one-to-one onboarding, Notion's community templates).

## Quality and depth

About 2,300 words plus three references (launch week, shipped changes, site launch QA) and evals. Coherent and experienced. A large share is Product Hunt and beta-program advice with no local equivalent.

## Maintenance, licence and cost

MIT, free, actively maintained. alirezarezvani/claude-skills has a shorter `launch-strategy` with the same opening and philosophy; kostja94/marketing-skills has `product-launch` and `product-hunt-launch`; digital-marketing-pro has `launch-plan` (listed, not opened).

## Fit for a grooming business

Low to moderate. Groomers do launch things: a new location, a mobile van, a membership, a new service such as cat grooming or teeth cleaning, a self-wash bay. Three ideas transfer. Owned-first: collect phone numbers and emails before opening day. Phasing: a soft opening for friends and existing clients, then a founding-member window, then public. Repetition: announce each new service, staff hire or extended hours as a small launch. Nothing covers a grand opening, local press, neighbourhood groups, Google Business Profile timing or signage. For most groomers `campaign-plan` produces a more usable document; use this skill for the sequencing logic.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Before selling a membership, check local automatic-renewal and prepaid rules, and put price, renewal and cancellation terms in writing. Announce only to people who opted in to marketing texts or email.
- Run a founding-member window for a new membership: limited places, existing clients first, then the public list.
- Build a waitlist before a second location or van route opens so week one is booked.
- Treat each new add-on as a mini-launch to the list rather than a silent menu change.

Example prompt: "Plan a phased launch for my salon's new monthly membership using owned, rented and borrowed channels. Skip Product Hunt and anything software-specific. Phases: staff and five loyal clients, then the clients on my text list with a written marketing opt-in, then Google Business Profile and Instagram. Cap founding members at 40."
