---
title: local-seo and local-seo-audit (indranilbanerjee/digital-marketing-pro)
domain: skills
type: seo-and-local-seo
angle: indranilbanerjee--local-seo
skill_name: local-seo; local-seo-audit
publisher: Indranil Banerjee (indranilbanerjee)
source_url: https://github.com/indranilbanerjee/digital-marketing-pro/tree/main/skills/local-seo
kind: claude-plugin
runs_on: [claude-code]
requires: [none; Python 3.10+ for the scoring script; a brand profile set up in the plugin]
licence: AGPL-3.0
cost: free
maintenance: "1,045 stars, last push 2026-12-22 (observed 2026-12-24)"
verification: read-skill-text
jobs: [get-found, report-results]
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [garrettjsmith--local-seo-audit.md, garrettjsmith--multi-location-seo.md, comparison.md, ../../01-marketing/local-seo-google-business-profile/_overview.md, ../../01-marketing/booking-funnel/]
sourcing: web-researched
last_updated: 2026-12-24
---

# local-seo and local-seo-audit (indranilbanerjee/digital-marketing-pro)

## What it is

The local module of Digital Marketing Pro, a large open-source Claude plugin built around a stored brand profile. `local-seo` is a 22 KB strategy skill with four reference files: `gbp-optimization.md`, `citation-management.md`, `local-content.md` and `multi-location.md` (about 80 KB together). `local-seo-audit` is a short command skill that runs a Python scorer, `local-seo-checker.py`.

## What it does

`local-seo` covers the Google profile, business listings, map-pack ranking, town and location pages, local links, reviews and mobile (service-area) businesses. `local-seo-audit` produces a 0–100 score, five quick wins and a 90-day plan.

## Trigger conditions

A long list, including "google business profile", "map pack", "near me", "nap consistency", "location pages", "service area", "city pages" and "franchise seo".

## Inputs and outputs

The audit requires name, address, phone, number of locations and website; profile URL, service area, review numbers and competitors help. It first loads any brand profile and compliance rules from `~/.claude-marketing/`. Output is a scored report and action plan.

## Tools and connectors required

None. The scorer fetches nothing: it grades what you or the agent type in, across 16 profile fields, and compares supplied listings with your main record. As published, the audit's command passes only the main record, and the script stops with an error unless listings are supplied too. The agent must add your listings and profile details. Both skills treat fetched or pasted content as untrusted.

## Method it encodes

- **Profile priorities:** name, primary category, address, phone, website and hours first; then secondary categories, description, attributes, photos, products and services; then posts, Q&A and booking link.
- **Category:** copy what the top three map results use, and pick the most specific that fits.
- **Listings:** fix the three big data suppliers first, then major directories, then niche ones; steady pace, check quarterly.
- **Town pages:** at least 600 unique words with real local jobs and reviews, otherwise one broader service-area page.
- **Mobile businesses:** hide the address, set areas by town or ZIP, never use a P.O. box.
- **Multi-location:** page templates, review targets per site, and checklists for opening (from eight weeks before) or closing a location.
- **Agentic booking (2026):** the skill says Google's AI booking now extends to pet care, naming groomers. It advises a supported booking partner, live availability data and listed prices. I did not verify this; claude-seo reports the same announcement and says to confirm availability. The template file it cites for availability data contains no such template.

## Quality and depth

I read both skills, all four references and the scorer in full. The listing, town-page and opening/closing material is solid. The profile guide is dated and full of unsourced statistics. Three tips to skip:

- **Q&A seeding** from a personal account, which it says Google approves. No source is given, and other skills here report that Q&A is being phased out.
- **Location-tagging photos** before upload. claude-seo's reference says this has no effect.
- **Profile messaging.** claude-seo lists it as removed in July 2024.

The score is also soft: full photo marks come at 10 photos, while the guide asks for 25 to 100, and the script has no pet-business tips. Groomers are named twice, in the booking note and as a search that sometimes shows local results without a town. There is no pet directory list.

## Maintenance, licence and cost

Active, about 1k stars, free. **AGPL-3.0**, the only copyleft licence in this folder: fine to use, restrictive for anyone building a commercial product on it.

## Fit for a grooming business

Good content, heavier set-up, and some advice to filter out. The score stays at 4 for the priority order, town-page rules and second-location checklist, which transfer directly. Best for an owner or agency already using the whole plugin. The licence rules it out as a base for a commercial grooming agent.

## How a groomer makes money with this

- Before installing, have someone technical read the plugin's instructions and scripts, and keep to that version.
- Fix the first-priority profile fields the same day and the next group within the week.
- Connect your grooming software's booking link to the Google profile, test it monthly, and list prices or ranges on every service.
- Opening a second salon? Start its page and listings on the eight-week checklist.
- Track booked new clients, not the score.

Example prompt: "/digital-marketing-pro:local-seo-audit — Pawfection Grooming, 1 location, [address], [phone], example.com, pet grooming, 62 Google reviews at 4.7. Here are my profile details and my Yelp, Facebook and Apple listings. Score us and list first- and second-priority gaps. Skip Q&A seeding and photo geotagging."
