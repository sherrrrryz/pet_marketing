---
title: direct-response-copy (robpalmer99/claude-code-copywriting-skills)
domain: skills
type: content-and-copy
angle: robpalmer99--direct-response-copy
skill_name: direct-response-copy
publisher: Rob Palmer (robpalmer99)
source_url: https://github.com/robpalmer99/claude-code-copywriting-skills/tree/main/direct-response-copy
kind: claude-skill
runs_on: [claude-code, claude-ai, any-agent-skills-client]
requires: [none]
licence: CC-BY-4.0
cost: free
maintenance: "69 stars, last push 2026-11-10 (observed 2026-12-24)"
verification: read-skill-text
jobs: [convert-leads, fill-the-book]
grooming_fit: 2
applies_to: [salon, mobile, home-based]
revenue_lever: acquisition
related: [coreyhaines31--copywriting.md, wondelai--storybrand-messaging.md, comparison.md, ../../01-marketing/legal-compliance/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# direct-response-copy (robpalmer99)

## What it is

The main skill in a small set published by a working direct-response copywriter ([robpalmer99/claude-code-copywriting-skills](https://github.com/robpalmer99/claude-code-copywriting-skills)). The repository also holds `landing-page-copy`, `ad-copy`, `static-ad`, `angle-finder`, `copychief`, `funnel-teardown` and `compliance-checker`; only this skill and the opening of `compliance-checker` were read. It was chosen to represent the "classic direct-response frameworks" family after a search of GitHub and skills.sh; see the overview for the others found.

## What it does

Writes or critiques sales copy (landing pages, video sales letters, emails, headlines, CTAs, ads, upsells) in a conversational direct-response style, then summarises the frameworks of seven classic copywriters for reference.

## Trigger conditions

Broad: any request to write, rewrite, punch up or critique persuasive commercial copy, including "help me sell X". Installed alongside other copy skills it will compete for the same requests.

## Inputs and outputs

No intake questions are defined; it works from whatever offer the user describes. Output is copy. For video scripts it defaults to a lean voiceover-only format.

## Tools and connectors required

None.

## Method it encodes

- **Core stance**: write as if explaining to a smart, sceptical friend; back every claim with specifics; make the transformation vivid.
- **Headlines**: a master formula (action verb, specific outcome, timeframe or contrast) plus story, specificity, question and transformation patterns, each tied to a famous historical ad.
- **Openers**: challenge, story, confession, specific result, question, very short sentence; a list of openers to avoid.
- **Momentum devices**: curiosity gaps and open loops, "bucket brigade" transitions, short first sentences, varied paragraph length.
- **Pain quantification** and a "so what?" chain from feature to felt benefit.
- **Trust devices**: founder story, testimonials, and telling the wrong buyers the offer is not for them.
- **A final read-aloud test** of seven questions, ending with the aim to sell with honesty and respect for the reader's intelligence.
- **Reference section**: Schwartz's five levels of awareness, Hopkins, Ogilvy, Halbert, Caples, Sugarman and Collier in a paragraph or two each.
- A short list of AI tells to avoid.

## Quality and depth

Medium to deep (21 KB, one file). It is a readable primer with real craft in it, especially on headlines and flow. Its weaknesses for a general user: no intake, no rule against inventing proof, and examples built on income and results figures of the kind a small business cannot honestly use. Several of its recommended devices (the confession opener, "Here's the truth.", staged curiosity) are the same moves that [blader--humanizer.md](blader--humanizer.md) and [coreyhaines31--copywriting.md](coreyhaines31--copywriting.md) treat as machine tells, so the three do not combine cleanly. The author's own track-record figure in the file header is his claim and was not verified.

## Maintenance, licence and cost

Free under CC-BY-4.0 with attribution requested on redistribution (GitHub reports the licence as unrecognised; the licence file and skill header both state CC BY 4.0). Small following; last updated in November 2026.

## Fit for a grooming business

Low to moderate. Direct response is built for cold audiences buying a product from a stranger in one sitting. A groomer sells a recurring local service where trust and proximity decide, and hype reads badly next to a photo of someone's dog. What transfers:

- **Levels of awareness** is a useful lens for a salon: a searcher typing "dog groomer near me" needs proof and a booking button, not education; a new-puppy owner who does not yet know doodles mat needs the problem explained first.
- **Specificity headlines** suit service pages ("Nails trimmed in 10 minutes, no appointment" beats "Quality nail care").
- **Pain quantification** works honestly for matting or skipped grooms when the numbers are the salon's own.
- **Disqualification** ("we don't do same-day shave-downs on matted coats") signals standards and filters difficult clients.

Urgency, scarcity and curiosity-gap devices should be used only when true (a real number of holiday slots). Fake scarcity and invented testimonials are legal risks as well as bad manners; see [legal compliance](../../01-marketing/legal-compliance/_overview.md).

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Before any letter to past clients, a person removes anyone who asked not to be contacted, has an open complaint or has moved, and any pet that has died.
- Write a mailer or landing page for one specific offer with a real deadline, such as holiday-week appointments or a new-client puppy package.
- Match the message to awareness level on each page.

Example prompt: "Using direct-response-copy, write a one-page letter, sent by post, to lapsed clients (no visit in 6+ months). I have already removed do-not-contact requests, open complaints and pets that have died. Offer: priority booking for the two weeks before Christmas, 40 slots, opens Nov 1. Every number must come from what I've told you. No invented testimonials, no fake urgency."
