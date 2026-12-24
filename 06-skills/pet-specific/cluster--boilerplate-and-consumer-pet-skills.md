---
title: Cluster - template-generated and consumer-side pet skills (lionelsimai pet-grooming trio, Crawlora Rover research, Canifi Rover, Thai pet-care)
domain: skills
type: pet-specific
angle: cluster--boilerplate-and-consumer-pet-skills
skill_name: pet-grooming-business; pet-grooming-operations; pet-grooming-studio; pet-boarding-plan; pet-boarding-operations; animal-shelter-operations; pet-services-research; pet-care-provider-shortlisting; rover; pet-care
publisher: lionelsimai; crawlora-org; Cognitus-Lab (Canifi); aiunlocked1412
source_url: https://github.com/lionelsimai/claude-skills-collection/blob/main/skills/pet-grooming-business/SKILL.md
kind: skill-pack
runs_on: [claude-code, any-skills-compatible-agent]
requires: [none for lionelsimai; Crawlora API key; Rover login for the Canifi skill]
licence: "MIT (lionelsimai, crawlora); not clearly stated for the others"
cost: free; Crawlora API is a paid service
maintenance: "lionelsimai/claude-skills-collection 46 stars, pushed 2026-11-08; crawlora-skills 2 stars, pushed 2026-12-23; Axim-Skills 0 stars, pushed 2026-12-23; claude-skill-unlock 24 stars, pushed 2026-04-16 (observed 2026-12-24)"
verification: read-skill-text
jobs: []
grooming_fit: 1
applies_to: [salon, mobile, home-based]
revenue_lever: other
related: [comparison.md, kissmyskills--ferris-pet-grooming-business-manager.md, kursku--pet-business-marketing.md, ../skill-ecosystems-and-collections/, ../research-and-competitive-intelligence/]
sourcing: web-researched
last_updated: 2026-12-24
---

# Cluster - template-generated and consumer-side pet skills

## What it is

Skills whose names promise pet-business help and whose contents do not deliver it, plus consumer-side pet skills that are for owners, not operators. They are recorded so nobody re-evaluates them, and because they are what a groomer finds first when searching GitHub for a grooming skill.

## What it does

**lionelsimai/claude-skills-collection** - `pet-grooming-business`, `pet-grooming-operations`, `pet-grooming-studio` (all three read in full), plus `pet-boarding-plan`, `pet-boarding-operations`, `animal-shelter-operations`, `veterinary-marketing` and `veterinary-protocol`. Each grooming file is 33 to 38 lines and about 1 KB. The description is a single clause ("Plan pet grooming businesses.") and the body is an identical four-step generic workflow (understand, research, draft, refine), an empty output table (component, details, owner, timeline), a three-horizon action plan with placeholders, and a four-item quality checklist. The three files differ only in name, one-line description and category label. There is **no grooming content at all**: no services, prices, breeds, schedules or channels. The collection is mass-generated from one template.

**crawlora-org/crawlora-skills** - `pet-services-research` (read) and `pet-care-provider-shortlisting`. Thin wrappers over the paid Crawlora data API that return public Rover sitter and trainer profiles as JSON for a location and service type. The shortlisting skill has 30 installs on skills.sh, the highest of any pet-named skill found. Rover covers sitters, walkers and trainers, not grooming salons, so competitor research for a groomer is not possible with it.

**Cognitus-Lab/Axim-Skills** - `rover`. A consumer skill for a "Canifi LifeOS" agent that finds sitters and walkers on Rover by driving a logged-in browser session; it asks the user to store Rover credentials or log in manually. Owner-side only.

**aiunlocked1412/claude-skill-unlock** - `pet-care`. A 153-line Thai-language pet-owner adviser (nutrition, training, health checklist, grooming, travel) tuned for Thailand's climate. Owner-side only. The same pack's `salon-owner` skill is far more relevant and is covered in [cluster--salon-barber-spa-skills.md](cluster--salon-barber-spa-skills.md).

## Trigger conditions

The lionelsimai skills trigger on any request mentioning their own name, which makes them fire readily while adding nothing.

## Inputs and outputs

Template skills: any request in, a generic plan table out. Crawlora: location and service type in, JSON out.

## Tools and connectors required

None for the templates. Crawlora needs an API key in the environment.

## Method it encodes

The template skills encode no method beyond "be structured". An agent with one of them installed produces roughly what it would produce without it, in a fixed table shape.

## Quality and depth

Lowest in the category. Their existence inflates counts on directories: a search for "pet grooming skill" returns several hits, and none of these three contains a single grooming fact.

## Maintenance, licence and cost

Free. Repos are pushed regularly because they are generated in bulk.

## Fit for a grooming business

None for the templates. The Crawlora skills fit a dog walker or sitter studying Rover competition, or a groomer who also offers walking. Installing a browser-driving skill that holds marketplace credentials is not worth the risk for a small business.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Do not install the template skills. Ten minutes writing down your own services, prices, appointment lengths and policies as a context file gives any assistant more to work with than all three combined.
- If you run add-on walking or sitting, a one-off Rover price scan for your ZIP code helps set rates; it can be done by hand in the Rover app in a few minutes.

Example prompt (the free replacement): "Here is my salon fact sheet: services, prices, time per service by size, hours, policies, target neighbourhoods, three competitors. Use it as standing context. First task: tell me which two services are underpriced relative to the time they take."
