---
title: social-content-engine (Anthropic Small Business plugin)
domain: skills
type: social-and-video
angle: anthropic-small-business--social-content-engine
skill_name: social-content-engine
publisher: Anthropic (knowledge-work-plugins, `small-business` plugin)
source_url: https://github.com/anthropics/knowledge-work-plugins/tree/main/small-business/skills/social-content-engine
kind: claude-skill
runs_on: [cowork, claude-code, claude-ai]
requires: [none to draft; optional Canva (graphics), HubSpot Marketing Hub Professional (staging), Shopify (product photos and prices), Mailchimp (email drafts), Notion or Trello (calendar home)]
licence: Apache-2.0
cost: free (Claude plan; Canva, HubSpot and other services are the user's own)
maintenance: "inside plugin v1.35.4 (2026-12-16); skill folder last commit 2026-12-17; repo 38.6k stars (observed 2026-12-24)"
verification: read-skill-text
jobs: [fill-the-book, get-found]
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [comparison.md, coreyhaines31--social.md, buffer--buffer-mcp.md, postiz--postiz-agent.md, ../design-and-brand/anthropic-small-business--canva-creator.md, ../design-and-brand/canva--canva-plugin-and-mcp.md, ../skill-ecosystems-and-collections/anthropic--small-business-plugin.md, ../../01-marketing/organic-social-short-video/_overview.md, ../../03-pet-marketing/social-media-content/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# social-content-engine (Anthropic Small Business plugin)

## What it is

The standing content skill in Anthropic's `small-business` plugin: it keeps a rolling posting calendar between sessions, generates Canva graphics, writes captions in the owner's voice and stages posts for approval. Source: [social-content-engine/SKILL.md](https://github.com/anthropics/knowledge-work-plugins/blob/main/small-business/skills/social-content-engine/SKILL.md) (about 13.4k characters, five reference files and a worked month, all read in full).

## What it does

Opens the existing calendar and reports what published, what is scheduled and where the gap starts; extends the horizon (30 days by default); generates three design candidates per post in Canva by default; repurposes one approved design into story, cover, Facebook and LinkedIn sizes; writes captions and plain-text emails; stages posts for a future date. Nothing is published on the spot, but a post staged in HubSpot is scheduled and goes live at its set time unless the owner cancels it.

## Trigger conditions

Any talk of posting, content or social, from one post to a quarter's calendar. A finished, approved brief goes to [canva-creator](../design-and-brand/anthropic-small-business--canva-creator.md) instead.

## Inputs and outputs

Inputs: the shared voice profile (built from the owner's real posts and sent mail if missing), photos or a Canva brand kit, optionally a store catalog. Outputs: a calendar (HTML page by default, or Notion or Trello), designs exported as PNG, captions, email copy, and a staged queue or a scheduling CSV.

## Tools and connectors required

With nothing connected it produces the calendar and asset briefs for manual posting. Canva adds graphics. Publishing is staged through HubSpot social (Marketing Hub Professional only); otherwise a CSV for whatever scheduler the owner uses. The CSV is written for tools such as Buffer or Later, and nothing posts until you import it. Mailchimp can receive email copy as a draft. There is no Buffer, Postiz, Meta or Google Business Profile publishing path.

## Method it encodes

- **Voice first.** No caption before the voice profile exists.
- **Hold the calendar, do not rebuild it.** Each run extends it from where the gap starts.
- **Cadence the owner can sustain** (reference file): two posts a week and one email a month for a solo owner; roughly 40% useful, 30% proof, 20% offer, 10% people.
- **Three checkpoints:** calendar, one design per post, then copy.
- **Every image slot inventoried by name,** and every exported design looked at. A before-and-after template has two slots, so it asks for the missing photo instead of letting a stock picture through.
- **Never restate a price from memory.** Without Shopify, the owner confirms each price before it is posted.
- **Proof posts** (real jobs, real customers) are called the most underused type.

## Quality and depth

Deep on process and on Canva's failure modes; thin on platform craft. It makes a Reels cover but nothing on scripting video, local search terms in captions, or Google Business Profile posts. The worked month is an HVAC service business, so it carries over to a salon better than a shop example would.

## Maintenance, licence and cost

Apache-2.0, Anthropic-maintained, plugin version 1.35.4 dated 2026-12-16. Free. By the skill's own table, filling brand templates automatically needs Canva Enterprise, Pro and Teams get a design the owner finishes, and free Canva accounts cannot upload photos through the connection. The worked example shows Pro doing more than that, so test one post first.

## Fit for a grooming business

Fit 4. The core idea (a calendar that persists, proof posts from real job photos, the owner's voice) is exactly what a groomer needs, and before-and-after photos are natural "proof" rows. The baggage: HubSpot staging is the only connected publishing route and few groomers have it, so most will use the CSV or paste posts by hand; short-form video is absent; and nothing prompts for the pet owner's photo consent.

## How a groomer makes money with this

1. Give it 20 recent posts and messages so it learns your voice; correct it once.
2. Set two posts a week. Get the owner's written permission first, then take both photos of every dog you may post, and feed in the week's pairs every Friday.
3. Make the weekly "offer" row specific to open slots (for example Tuesday and Wednesday mornings) and repeat the booking link.
4. Pair it with a scheduler connector from this folder if you want posts queued without HubSpot.

Example prompt: "Here are this week's before-and-after photos, all with the owner's written permission, and my open slots for next week. Extend my calendar by two weeks, two posts a week, in my voice, and show me the captions before anything is scheduled."
