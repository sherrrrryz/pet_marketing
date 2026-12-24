---
title: local-business-marketing (celeryhq/simplified-ai)
domain: skills
type: strategy-and-planning
angle: celeryhq--local-business-marketing
skill_name: local-business-marketing
publisher: celeryhq (Simplified)
source_url: https://github.com/celeryhq/simplified-ai/tree/main/skills/local-business-marketing
kind: skill-pack
runs_on: [claude-code, codex]
requires: [Simplified workspace and its social tools for drafting and scheduling; planning works without]
licence: MIT
cost: free skill; publishing needs a Simplified account (pricing not checked)
maintenance: "4 stars, last push 2026-11-13, 11 installs on skills.sh (observed 2026-12-24)"
verification: read-skill-text
jobs: [get-found, fill-the-book]
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [comparison.md, wondelai--one-page-marketing.md, anthropic-marketing--campaign-plan.md, ../../01-marketing/_taxonomy.md, ../../03-pet-marketing/_taxonomy.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# local-business-marketing (celeryhq/simplified-ai)

## What it is

A local-marketing planning skill in the `celeryhq/simplified-ai` repository, read in full with its channel playbook at [github.com/celeryhq/simplified-ai](https://github.com/celeryhq/simplified-ai/tree/main/skills/local-business-marketing). The repo holds a Claude plugin copy and an `agents/openai.yaml` beside the skill, so it targets Claude and OpenAI's agent. It is tied to the Simplified social-media product's tools. It is filed here because its first half is a planning method.

## What it does

Plans and drafts locally relevant social and Google Business Profile content for storefronts, multi-location brands, mobile or service-area businesses and appointment-led services, with the goal of calls, bookings, directions and visits.

## Trigger conditions

Requests for local marketing, neighbourhood content, Google Business posts, appointment or booking campaigns, local events, service-area awareness, location launches, or a practical social plan for a small local business.

## Inputs and outputs

Captures the location model, geography, audience, demand windows, offer, proof, conversion action and operating constraints. Output leads with the local growth objective and conversion path, then channel and location roles, a content plan as a matrix (date, account, purpose, copy, media, call to action, offer terms, verification status), a verification checklist, drafts created, a measurement plan and any fact blocking publication.

## Tools and connectors required

Simplified's tools for listing connected social accounts, managing assets and creating posts as drafts. Without a connected account the skill says to keep planning and provide accountless drafts, and to state that publishing needs the verified account.

## Method it encodes

Verify before publishing: hours, prices, offer terms, dates, booking destination. Never fabricate reviews, partnerships, scarcity or local knowledge. Audit real local inputs first (questions customers ask, availability, team expertise, events, landmarks, seasonality, weather, booking capacity). Balance the plan across five jobs: be found, reduce uncertainty, prove trust, create timely reasons to act, strengthen community relevance. Each post carries one concrete local detail and one call to action; no keyword-stuffed city lists; no identical caption across locations. It insists the plan "reflect capacity": do not promote slots the business cannot fulfil. Drafts first, scheduling only after explicit approval; measure calls, bookings and visits separately from engagement.

The channel playbook gives each channel a role:

- **Google Business:** openings, offers, access and parking information.
- **Instagram:** process and proof, with permission.
- **Facebook:** community news and events.
- **TikTok and YouTube:** only if someone has time to make video.
- **LinkedIn:** mainly for selling to companies; most groomers can skip it.

Its checklist requires approval before showing a client or team member, or reusing a review, and it is cautious about before-and-after results.

## Quality and depth

About 790 words plus one channel playbook reference. Short, but every line is about local reality, and its guardrails are the most relevant to an appointment business of any skill here. It is narrow (content planning, not pricing, offers or retention), leans on Simplified's other skills for publishing, and is weakly maintained: four stars and eleven installs suggest little outside use.

## Maintenance, licence and cost

MIT. Small vendor repo; treat longevity as uncertain.

## Fit for a grooming business

High for what it covers. Mobile and service-area businesses, appointment-led services and multi-location consistency are all named. The capacity rule and the "verify offer terms" rule prevent the classic groomer mistake of promoting a special into a fully booked week. A groomer without Simplified still gets the method by pasting the skill's approach into any agent; the tool calls would simply be skipped.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Plan four weeks of Google Business posts and social content around real open slots, not a generic calendar.
- Split content across the five jobs. The skill asks only for a balance of offers and trust; as a starting point, this catalog suggests offers in no more than about one post in five (unsourced estimate).
- Get the owner's written permission before posting a dog's photo.
- For chains, vary team, proof and booking link by location.

Example prompt: "Plan two weeks of local content for my mobile grooming van. Service area: three named neighbourhoods. Open capacity: Tuesday and Thursday mornings. Proof: 140 five-star reviews, fear-free certified. One call to action: my booking link. Produce the matrix with verification status and drafts only, nothing scheduled."
