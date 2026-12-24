---
title: recon-pet-grooming (uphiago recon-skills)
domain: skills
type: pet-specific
angle: uphiago--recon-pet-grooming
skill_name: recon-pet-grooming
publisher: uphiago (also carried in the fork entrovyx/hermes-agent-offsec)
source_url: https://skills.sh/uphiago/recon-skills/recon-pet-grooming
kind: claude-skill
runs_on: [claude-code, any-skills-compatible-agent]
requires: [security tooling on Linux per the pack - curl, nmap, httpx, nuclei etc.]
licence: MIT
cost: free
maintenance: "uphiago/recon-skills 1,510 stars, last push 2026-11-07; skill first seen on skills.sh 2026-07-09, 2 installs (observed 2026-12-24)"
verification: listing-only
jobs: []
grooming_fit: 1
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [comparison.md, ../../04-ai/risks-and-compliance/_overview.md, ../../01-marketing/legal-compliance/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# recon-pet-grooming (uphiago recon-skills)

## What it is

Despite the name, this is a **security reconnaissance** skill, not a business skill. It belongs to [uphiago/recon-skills](https://github.com/uphiago/recon-skills), a penetration-testing pack with one "sector recon" skill per industry (there are siblings for daycares, salons and many more). It shows up first in most searches for "pet grooming skill", which is why it is recorded here. Verification is listing-only: the skills.sh page shows the opening of the file and truncates the step-by-step section, and the raw file path given by the vibehackers.io listing returned nothing when fetched.

## What it does

Guides an agent through reconnaissance of websites belonging to grooming salons, pet care, dog walking, pet sitting and boarding businesses, looking for exposed customer data.

## Trigger conditions

When a security tester is assessing a pet-care company's site inside an authorized scope. The sibling methodology skills in the pack state that targets must come from authorized engagements or bug-bounty programs.

## Inputs and outputs

Input: a target domain in scope. Output: findings for a security report.

## Tools and connectors required

Command-line security tools on Linux (the pack's meta skill lists curl, nmap, python3, masscan, subfinder, httpx, nuclei).

## Method it encodes

From the visible part: the skill profiles the sector as mostly WordPress or custom PHP sites with booking portals, lists the common industry platforms a site may embed (the listing names Gingr, PetExec and Rover among others), names the endpoints worth checking (`/booking`, `/pet-profiles`, `/client-login`), and lists the findings it expects: debug logs exposing customer and pet details, booking-API object-reference flaws that leak other customers' records, location data left in photo metadata, weak client-portal login, and permissive cross-origin settings.

## Quality and depth

The pack is large and popular. Third-party audits shown on skills.sh are mixed for this skill: one pass, one warning, one fail. That is expected for offensive tooling and is a reason for a non-specialist not to install it.

## Maintenance, licence and cost

MIT, free, pack last pushed November 2026.

## Fit for a grooming business

None for growth, and a groomer should not run it. It is still worth knowing about for two reasons. First, it is a concise outside view of how grooming websites leak client data, which is a checklist an owner can hand to whoever built their site. Second, it shows that the "pet grooming" keyword in skill directories is currently occupied by a security tool, which says how empty the business side is.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

It protects revenue rather than creating it. Ask your web developer or host three questions drawn from its findings list: is debug logging off in production, do before/after photos have location metadata stripped before upload, and can one logged-in client see another client's booking by changing a number in the URL. A breach notice to a client list costs trust and rebookings; see `../../04-ai/risks-and-compliance/_overview.md`. Running scans against anyone else's site without written permission is illegal.

Example prompt (for a developer, not the skill): "Review our WordPress grooming site for the five issues common to pet-care sites: exposed debug logs, booking endpoints that leak other clients' records, photo EXIF location data, weak client-portal login, and permissive CORS. Report only, change nothing."
