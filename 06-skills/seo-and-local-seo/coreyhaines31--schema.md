---
title: schema (coreyhaines31/marketingskills)
domain: skills
type: seo-and-local-seo
angle: coreyhaines31--schema
skill_name: schema
publisher: Corey Haines (coreyhaines31)
source_url: https://github.com/coreyhaines31/marketingskills/tree/main/skills/schema
kind: skill-pack
runs_on: [claude-code, claude-ai, cursor, codex, any-agent-skills-client]
requires: [none; Google Rich Results Test for validation]
licence: MIT
cost: free
maintenance: "68,194 stars, last push 2026-12-22 (observed 2026-12-24); skill version 2.0.5"
verification: read-skill-text
jobs: [get-found]
grooming_fit: 3
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [coreyhaines31--seo-audit.md, cluster--garrettjsmith-localseoskills-rest.md, comparison.md, ../../01-marketing/local-seo-google-business-profile/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# schema (coreyhaines31/marketingskills)

## What it is

The structured-data skill in Corey Haines's marketing pack: a 7 KB `SKILL.md`, a 9 KB reference file of JSON-LD examples and an eval set. The main file and the examples file were read in full.

## What it does

Chooses the right schema.org type for a page, writes JSON-LD, validates it, and explains whether the markup can earn a visible Google feature or only describes the page.

## Trigger conditions

Requests to add, fix or validate schema markup; "which type fits this page"; "is this markup allowed"; Search Console structured-data errors. Broader SEO goes to `seo-audit`, AI search to `ai-seo`.

## Inputs and outputs

Inputs: page type and content, existing markup, the search appearance wanted. Output: JSON-LD blocks plus validation steps.

## Tools and connectors required

None. Validation is done by the user in Google's testing tools and Search Console.

## Method it encodes

Four principles: describe only what is visibly on the page, use JSON-LD, follow Google's supported-feature list, validate before and after deploy. It lists ten common types with required properties, including `LocalBusiness` (name, address).

Its distinctive section is **"check Google feature support first"**: a type being valid schema.org vocabulary does not mean Google shows anything for it. It states that:

- FAQ rich results stopped showing on 7 May 2026;
- HowTo rich results were retired in September 2023;
- the sitelinks search box was retired in November 2024.

The instruction is to ask which consumer needs the markup and not to implement a type to chase a retired appearance — and equally not to rip out working markup because a retired report disappeared.

The companion `seo-audit` reference adds the local-specific rules: use the most specific `LocalBusiness` subtype, one stable identifier per real location, never mark service towns as branches, never publish a hidden home address through JSON-LD, and do not copy a Google profile rating into self-serving review markup to get stars.

## Quality and depth

Medium depth, high accuracy. It is the most current skill in this folder on what Google has retired, which matters because at least two other skills here (Anthropic's `seo-audit` and alirezarezvani's `local-seo-manager`) still point the agent toward FAQ markup. It is generic: the local guidance lives in the neighbouring skill.

The examples file has one `LocalBusiness` block, a coffee shop with address, map coordinates, phone, hours and price range. It shows no service list, service area, booking link or hidden address, so the agent writes those from general knowledge and the result needs validating. Its product and software examples include star-rating blocks. Do not copy those to a salon page.

## Maintenance, licence and cost

MIT, free, actively maintained (see frontmatter).

## Fit for a grooming business

Useful once, at website build or rebuild. A groomer needs one correct `LocalBusiness` block. The skills reviewed here show no dedicated groomer type, so plain `LocalBusiness` with clear service descriptions is the honest choice; confirm against schema.org before use. Most groomers use a site builder or their booking software's page, where schema is a plugin setting, not hand-written code. The skill's value is stopping wasted effort on markup that shows nothing.

Salons get the standard address-based block. Mobile and home-based groomers who hide their address should expect no LocalBusiness rich result; the skill pair says so plainly instead of suggesting a fake address.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

Schema does not create demand; it removes ambiguity so Google and AI assistants state your hours, phone, price range and booking link correctly.

- Generate one `LocalBusiness` block that matches the Google profile exactly (name, phone, hours, URL), paste it into the site's header-code field, and validate it.
- Ask for `Service` entries for the main services (full groom, bath and brush, nail trim, de-shed), named as on the profile. This goes beyond the skill's examples, so validate it.
- For a multi-location chain, one block per location page, each with its own identifier.
- Skip FAQ and review-star markup; neither earns a visible result for a groomer's own site.

Example prompt: "Write LocalBusiness JSON-LD for my dog grooming salon. Use only these facts: [name, address, phone, hours, booking URL, price range, services]. Match my Google Business Profile exactly, tell me which Google rich result (if any) this makes me eligible for, and give me the steps to validate it on Squarespace."
