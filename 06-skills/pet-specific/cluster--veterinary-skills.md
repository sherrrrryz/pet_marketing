---
title: Cluster - veterinary skills and plugins (the best-served pet vertical, and what groomers can borrow)
domain: skills
type: pet-specific
angle: cluster--veterinary-skills
skill_name: OpenVet animal-meridian; alexclowe veterinarian plugin; keupera veterinary-clinic-seo; manypicom veterinary-clinic-leads; others
publisher: OpenVet-Projects; alexclowe; keupera; manypicom; clawic; wonsukchoi; lionelsimai
source_url: https://github.com/alexclowe/awesome-claude-cowork-plugins/tree/main/veterinarian
kind: skill-pack
runs_on: [claude-code, cowork, codex, any-skills-compatible-agent]
requires: [none for most; PubMed and drug-database access for the clinical pack]
licence: MIT (animal-meridian, awesome-claude-cowork-plugins, niche-seo-content, lead-gen-playbooks)
cost: free
maintenance: "animal-meridian 53 stars, pushed 2026-12-12; awesome-claude-cowork-plugins 32 stars, pushed 2026-12-24; niche-seo-content 0 stars, pushed 2026-09-08; lead-gen-playbooks 1 star, pushed 2026-09-08 (observed 2026-12-24)"
verification: read-skill-text-partial
unread: "no record of whether every skill and reference file in the package was read"
jobs: [get-found, reviews-and-referrals]
grooming_fit: 3
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [comparison.md, agensi--pet-service-provider-comms-kit.md, cluster--other-local-service-vertical-skills.md, ../seo-and-local-seo/, ../../03-pet-marketing/google-business-profile-local-seo/_overview.md, ../../03-pet-marketing/reviews-and-reputation/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Cluster - veterinary skills and plugins

## What it is

Veterinary medicine is the one pet vertical with a real body of skills. That is worth documenting for two reasons: it shows what a serious vertical pack looks like, and two of the skills transfer to grooming with light edits. Skill texts read in this session: `pet-owner-communication` (alexclowe), `veterinary-clinic-seo` (keupera), `veterinary-clinic-leads` (manypicom), `veterinary-marketing` (lionelsimai). The others are recorded from repository trees and skills.sh listings.

## What it does

- **OpenVet animal-meridian** ([repo](https://github.com/OpenVet-Projects/animal-meridian)). A clinical evidence pack: veterinary PubMed search, clinical guidelines, physical exam, drug lookup, drug-interaction checker, evidence grading, emergency triage, toxicology calculator, dental grading, taxonomy lookup. Installs on skills.sh are in the single and low double digits per skill. Clinical, not commercial; out of scope for a groomer, who must not triage or advise on drugs.
- **alexclowe veterinarian plugin** ([repo](https://github.com/alexclowe/awesome-claude-cowork-plugins)). A Cowork plugin with six skills: client-email, discharge-summary, pet-owner-communication, referral-letter, soap-note, veterinary-medicine. `pet-owner-communication` (77 lines) is the transferable one.
- **keupera veterinary-clinic-seo** ([repo](https://github.com/keupera/niche-seo-content)). One of thirty vertical SEO skills (the pack also has HVAC and plumbing, cleaning services, medspa). 109 lines.
- **manypicom veterinary-clinic-leads**. A playbook for people *selling to* vets (qualify by vet count and corporate ownership). Not for a clinic's own marketing; irrelevant to groomers except as a view of how vendors target them.
- **Others seen**: `clawic/skills` veterinary, `wonsukchoi/domain-experts` veterinary-assistant and veterinary-technician roles, a Thai `veterinarian-helper`, and `lionelsimai/veterinary-marketing` and `veterinary-protocol`, which are the same 38-line generic template as that author's grooming skills.

## Trigger conditions

Each loads on its named task: drafting client-facing vet communications; running or auditing a vet practice website; building a vet lead list.

## Inputs and outputs

Text in, drafts and checklists out. No connectors to practice systems in any of these.

## Tools and connectors required

None for the communication and SEO skills.

## Method it encodes

**pet-owner-communication.** Always use the pet's name; acknowledge the bond; be honest but plain (say what is known, then what it means); offer options without judgment; for costs, give ranges not single figures, break down what each part covers, and present tiers (full, essential, minimum) without making the owner feel guilty for choosing the cheaper one. That tiered, no-guilt cost framing is exactly how a groomer should present a dematting fee or a shave-down versus brush-out choice.

**veterinary-clinic-seo.** Splits search into emergency intent (answer and phone number in the first screen) and considered intent (thorough guides). Treats Google Business Profile as at least as important as the site: precise primary category, current hours, real photos of the actual premises and team, services list that matches reality, seeded Q&A, and a reply to every review, with the opinion that a thoughtful reply to a critical review converts better than many unanswered five-star ones. Organises content by species, life stage, condition and procedure, and ends with `VeterinaryCare` schema. A grooming version would swap emergency intent for "matted dog, need appointment this week" urgency, life stage for puppy first groom and senior handling, and procedure pages for service pages by coat type.

## Quality and depth

The keupera and alexclowe skills are short but opinionated and specific, a clear step above template packs. The clinical pack is the deepest pet-related skill work anywhere. None has meaningful adoption numbers.

## Maintenance, licence and cost

All free and MIT; three of four repos pushed within the last four months.

## Fit for a grooming business

Borrow, do not install as-is. The communication skill needs its end-of-life and prescription sections removed and grooming scenarios added. The SEO skill needs the category, schema type and content plan swapped. A groomer must stay out of diagnosis entirely.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Rewrite your dematting and behaviour-surcharge conversation using the three-tier, no-guilt cost framing; fewer disputes and more accepted upgrades.
- Apply the SEO skill's profile checklist to your own Google Business Profile, then write one page per coat type and one for puppy first grooms. See `../../03-pet-marketing/google-business-profile-local-seo/_overview.md`.
- Reply to every review, including the hard ones. If one mentions an injury or illness, post nothing until a person has checked the facts and called the insurer.

Example prompt: "Using the cost-discussion approach from the veterinarian pet-owner-communication skill, write what I say at drop-off when a doodle is pelted. If the dog is in pain or the skin looks sore, bleeding or smelly, say to see a vet before any groom. Otherwise offer humane shave-down, or partial dematting with a comfort limit where the coat allows, with a price range for each. Do not suggest brushing a pelted coat at home. No blame, use the dog's name, and end by asking for a written yes before I start."
