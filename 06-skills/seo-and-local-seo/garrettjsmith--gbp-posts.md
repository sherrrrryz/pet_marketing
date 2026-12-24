---
title: gbp-posts (garrettjsmith/localseoskills)
domain: skills
type: seo-and-local-seo
angle: garrettjsmith--gbp-posts
skill_name: gbp-posts
publisher: Garrett Smith (garrettjsmith)
source_url: https://github.com/garrettjsmith/localseoskills/tree/main/skills/gbp-posts
kind: skill-pack
runs_on: [claude-code, claude-ai, cowork, cursor, codex, any-agent-skills-client]
requires: [none; publishing needs a person or a write-capable connector]
licence: MIT
cost: free
maintenance: "168 stars, last push 2026-12-21 (observed 2026-12-24); skill version 1.0.0"
verification: read-skill-text
jobs: [get-found, fill-the-book]
grooming_fit: 5
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [garrettjsmith--gbp-optimization.md, mangollc--seo-local.md, cluster--n8n-gbp-post-templates.md, local-falcon--mcp.md, comparison.md, ../../03-pet-marketing/google-business-profile-local-seo/photos-and-posts.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# gbp-posts (garrettjsmith/localseoskills)

## What it is

A 6.5 KB skill from the Local SEO Skills pack that plans and writes Google Business Profile posts. Read in full. No reference files or scripts.

## What it does

Explains the three post types, sets a cadence, provides a four-week calendar pattern, writing rules, four fill-in templates, a multi-location approach and what to measure.

## Trigger conditions

"GBP posts", "Google posts", "what should I post on Google", "GBP content calendar". General profile work routes to `gbp-optimization`.

## Inputs and outputs

Asks for priority services and keywords, single or multi-location, what photos exist, who will publish, and the current cadence. Produces post drafts and a calendar as text. In the pack's scheduled-task set, a monthly "GBP Post Drafts" task writes drafts into the client brief's `drafts/` folder and holds them for approval.

## Tools and connectors required

None. The pack's default data server cannot publish to a profile, so the owner pastes posts into Google, or uses a connector that can write (for example [local-falcon--mcp.md](local-falcon--mcp.md), whose `manageLocalFalconGbpPosts` tool publishes live with user approval).

## Method it encodes

- **Why post:** freshness, keyword relevance, a conversion surface with a button, engagement.
- **Types:** Update (no expiry), Offer (start and end dates, optional code), Event (title and times).
- **Cadence:** one a week minimum, two or three recommended, daily allowed with diminishing returns.
- **Calendar:** alternate service highlight, customer tip, seasonal offer, behind-the-scenes, before/after, community, FAQ answer.
- **Writing:** hook in the first 80 characters because that is the preview; under 300 words; one natural keyword and one location mention; a clear call to action; a real photo on every post; no all-caps.
- **Templates:** service highlight, seasonal, customer story (never naming the customer), educational tip.
- **Multi-location:** either template posts with city and phone variables pushed centrally, or corporate posts plus local-manager posts.
- **Order of operations:** its closing rule is to stop and optimize the profile first if posting is the first thing being done — posts amplify a complete profile and cannot rescue a weak one.

It also flags a developing change: Google testing social-media posts shown prominently on profiles, so it advises linking social accounts in the profile and keeping them active while continuing Google posts.

## Quality and depth

Medium depth, very practical. It is honest about posts being maintenance, not a ranking lever by themselves. It conflicts with other skills on two points: it treats posts as a freshness and keyword signal, whereas the coreyhaines31 local reference says not to invent a posting-frequency ranking benefit and the Agrici skill cites a source saying posts have no direct ranking impact. It suggests geo-tagging photos, a contested practice that only the alirezarezvani skill also recommends. No industry examples.

## Maintenance, licence and cost

MIT, free; version 1.0.0, part of an actively pushed repo.

## Fit for a grooming business

Usable as-is. Grooming is unusually well suited to posts: every appointment yields a before-and-after photo, there are obvious seasonal hooks (shedding season, summer shave-downs, holiday bookings, flea and tick months), and offers map directly to slow days. A groomer must get photo permission from owners. The skill gives no grooming calendar; the owner or another skill supplies the seasonal list.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- With the owner's written permission, post one before-and-after a week with the breed, the service name and the neighborhood in the first line, and a Book button to the booking page.
- Use Offer posts to fill specific holes: "Tuesday and Wednesday bath-and-brush, $10 off through March 31". Put an end date on it.
- Post holiday booking reminders four to six weeks ahead; December slots sell out and the post is the reminder.
- Turn the three questions the front desk answers daily (matted coats, first puppy groom, how often) into tip posts.
- Count Book-button clicks monthly; drop post types that never get clicked.

Example prompt: "Write four weeks of Google Business Profile posts for my mobile dog grooming van serving Frisco, Plano and McKinney, TX. Two posts a week. Services to push: de-shed treatment and puppy intro groom. Slow days are Tuesday and Wednesday. For each post give the first 80 characters, the body, the button, and the photo I should take."
