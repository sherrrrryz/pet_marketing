---
title: grow-pipeline, lead-finder, outreach-composer (Anthropic small-business)
domain: skills
type: lead-handling-and-sales
angle: cluster--anthropic-small-business-pipeline
skill_name: grow-pipeline / lead-finder / outreach-composer
publisher: Anthropic (knowledge-work-plugins, `small-business` plugin)
source_url: https://github.com/anthropics/knowledge-work-plugins/tree/main/small-business/skills
kind: claude-plugin
runs_on: [cowork, claude-code, claude-ai]
requires: [none (web research plus a customer CSV gives a list and drafts); optional Apollo or Clay, HubSpot, Gmail or Microsoft 365, Mailchimp]
licence: Apache-2.0
cost: free plugin; needs a paid Claude plan; Apollo or Clay credits and HubSpot billed by their vendors
maintenance: "plugin v1.35.4 dated 2026-12-16; repo 38.6k stars, last push 2026-12-18 (observed 2026-12-24)"
verification: read-skill-text
jobs: [fill-the-book, reviews-and-referrals]
grooming_fit: 2
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [anthropic-small-business--speed-to-lead.md, cluster--coreyhaines31-prospecting-and-cold-email.md, comparison.md, ../crm-and-automation/anthropic-small-business--reactivate.md, ../../03-pet-marketing/referral-programs/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Pipeline skills: grow-pipeline, lead-finder, outreach-composer

## What it is

Three outbound skills in Anthropic's [small-business plugin](https://github.com/anthropics/knowledge-work-plugins/tree/main/small-business/skills). `lead-finder` builds a list, `outreach-composer` writes to it, and `grow-pipeline` chains both between a market read and a CRM log. All three SKILL.md files and their nine reference files were read in full.

## What it does

`grow-pipeline` runs four steps: what changed in the market, who to contact, what to say, and logging through `crm-autopilot`. The other two also run alone.

## Trigger conditions

Needing more leads, wanting a prospect list, or asking for a cold email, follow-up sequence, introduction or re-engagement note.

## Inputs and outputs

In: paying-customer history, the owner's sent mail, optional competitor list. Out: a top ten in chat, a 15-column XLSX, message sequences on a page with copy blocks, and CRM records if approved.

## Tools and connectors required

None is mandatory. Apollo or Clay enriches contacts, HubSpot supplies history and logging, and Gmail or Microsoft 365 sends. Without them the skills use web research and a CSV, and the owner sends by hand. (The plugin's own connector map lists Apollo or Clay plus HubSpot as a gate; the skill text says otherwise.)

## Method it encodes

- **Profile from evidence.** Value each customer by revenue, tenure and prompt payment, compare the best quarter with the worst, and keep only traits that differ, five at most. Under about ten customers, say there is no pattern.
- **Score:** 40% fit, 40% dated signal, 20% reachability. Resembling bad customers caps fit. Warm paths score highest.
- **40 to 60 companies,** but a short honest list beats a padded one. Contacts are tagged verified, inferred or unknown; emails are never invented.
- **Hooks in order:** a signal, a shared connection, a specific observation, a comparable result.
- **Sequence shapes:** cold is four messages over three weeks, the first under 120 words; a warm referral is three over two weeks, naming the referrer first, once that person has agreed; re-engagement is three over four weeks, the first selling nothing.
- **No email address, no email:** it offers a call script instead of guessing one.
- **Stops:** any reply, a removal request, a hard bounce or the last touch.
- **Separate approvals** for the profile, list, CRM import and each send batch. Approving message one does not approve follow-ups.

## Quality and depth

Deep, with strict anti-cliché rules. Gaps: no CAN-SPAM, TCPA or consent guidance appears in the text; it honors removal requests only.

## Maintenance, licence and cost

Apache-2.0, maintained by Anthropic. Metered enrichment credits are quoted before a search. The paid-plan requirement comes from [Anthropic's tutorial](https://claude.com/resources/tutorials/how-to-install-the-claude-for-small-business-plugin).

## Fit for a grooming business

Fit 2. Prospects are companies, scored on business traits. That suits partner outreach: vets, pet stores, daycares, trainers, rescues, apartment managers. The profile step reads whoever pays you, which for a groomer means pet owners, so hand it your referral partners instead. The warm-introduction sequence is the best part for groomers. It is not a customer referral program (no reward, ask or tracking), and it must not be used to cold-message pet owners. Reviving past clients belongs to [reactivate](../crm-and-automation/anthropic-small-business--reactivate.md).

## How a groomer makes money with this

1. List which partners already send you clients; use them as the profile.
2. Ask for 20 nearby businesses with a named contact and one true, specific reason to write to each.
3. Send five a week yourself, with your mailing address and a way to opt out (check Canada's consent rules first). Offer no reward to a vet clinic or its staff. Offer something useful such as a new-puppy handout, and log which partner each new client names.

Example prompt: "Two vets and a daycare already send me clients. Find 20 similar businesses within five miles, tell me which contact details are verified, and draft a short introduction for the best five. Drafts only."
