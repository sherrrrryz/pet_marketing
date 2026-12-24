---
title: testimonial-collector (brianrwagner / ai-marketing-skills)
domain: skills
type: reviews-referrals-and-reputation
angle: brianrwagner--testimonial-collector
skill_name: testimonial-collector
publisher: Brian R. Wagner (brianrwagner/ai-marketing-skills)
source_url: https://github.com/brianrwagner/ai-marketing-skills/blob/main/testimonial-collector/SKILL.md
kind: skill-pack
runs_on: [claude-code, any agent that reads SKILL.md]
requires: [none]
licence: MIT
cost: free
maintenance: "485 stars, last push 2026-11-14; skills.sh lists about 450 installs (observed 2026-12-24)"
verification: read-skill-text-partial
unread: "about the second half of the skill file"
jobs: [reviews-and-referrals]
grooming_fit: 2
applies_to: [salon, mobile, home-based]
revenue_lever: acquisition
related: [comparison.md, coreyhaines31--referrals.md, ../../03-pet-marketing/reviews-and-reputation/using-reviews-in-marketing.md, ../../01-marketing/legal-compliance/ftc-reviews-and-endorsements.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# testimonial-collector (brianrwagner/ai-marketing-skills)

## What it is

A skill for collecting client testimonials, written for consultants and service freelancers ([skill text](https://github.com/brianrwagner/ai-marketing-skills/blob/main/testimonial-collector/SKILL.md)). It is recorded here as the representative "testimonial" skill; about the first half of its 7.4 KB file was read. Other testimonial-named skills on skills.sh (video testimonial generators, a `testimonials-generator`) were seen in listings only and were not opened.

## What it does

Produces outreach scripts asking a client for a testimonial, scores the raw material, and formats it for use on a site or in sales material.

## Trigger conditions

When someone needs social proof, wants to collect feedback, wants to turn happy clients into public advocates, or asks for help requesting or drafting a testimonial.

## Inputs and outputs

Inputs: client name, company, industry, project type, key results (it insists on at least one number), desired format, urgency. Three modes: `quick` (one script and one format), `standard` (a full collection system), `deep` (adds multi-channel strategy and a case study pipeline). Output: a situation summary, a quality score on four dimensions (specificity, measurability, authentic voice, length), ask templates, and formatted testimonials.

## Tools and connectors required

None. Nothing is sent.

## Method it encodes

- Gate on context: no drafting until there is a concrete result to anchor the testimonial.
- Score before drafting; anything scoring 2 or lower on a dimension goes back for more material.
- Three ask routes: a direct ask, a three-question route (situation before, what changed, would you recommend), and a **draft-on-behalf** route where the business writes the testimonial in the client's voice for the client to approve or edit.
- Structure for a drafted testimonial: situation before, what changed, specific result, recommendation; avoid unsupported superlatives.

## Quality and depth

Medium, and clearly B2B. The scoring rubric is a sensible discipline. The draft-on-behalf route is the part to treat with care in this category:

- It is acceptable for a testimonial the client approves and that the business publishes on its own site with permission.
- It must never be used for a Google, Yelp or Facebook review. Reviews are written by the customer. The coreyhaines review reference read in this research states that customers author their own reviews and that an agent must not impersonate a reviewer, and the FTC rule on reviews and testimonials covers fake and misattributed reviews ([FTC compliance notes](../../01-marketing/legal-compliance/ftc-reviews-and-endorsements.md)).

The skill itself does not draw that line in the portion read.

## Maintenance, licence and cost

MIT, free, last pushed about six weeks before observation.

## Fit for a grooming business

Low to moderate. A groomer's social proof is Google reviews and before-and-after photos, not consulting case studies with percentage lifts. Two things transfer: the three-question route, which works as a text to a long-time client, and the habit of asking for one specific detail (the dog's name, the problem solved, how long they have been coming). The "number" requirement becomes something like "four years, every six weeks". Photo and name permission is the groomer's job to record; the skill has no permission ledger (the coreyhaines review reference does).

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Collect five testimonials, each with the owner's written yes to the exact words, the name, the photo and where you will use them, for the website's booking page and the Google Business Profile photo captions, where they support conversion from visitor to booked appointment.
- Use the three-question text with your ten longest-standing clients; their answers also tell you what to say in ads.
- Never paste a testimonial you drafted into a review site, and never ask the client to.

Example prompt: "Use testimonial-collector in quick mode. Client: Maria, owner of Benny, a senior shih tzu who used to need sedation at the vet for nail trims and now does a full groom with me every five weeks for three years. I want a two-sentence quote for my website with her first name and Benny's photo. Write the text asking her the three questions and asking permission to use her name and the photo. Do not write the testimonial for her."
