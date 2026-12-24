---
title: reputation-management (digital-marketing-pro)
domain: skills
type: reviews-referrals-and-reputation
angle: indranilbanerjee--reputation-management
skill_name: reputation-management
publisher: Indranil Banerjee (indranilbanerjee/digital-marketing-pro)
source_url: https://github.com/indranilbanerjee/digital-marketing-pro/blob/main/skills/reputation-management/SKILL.md
kind: claude-plugin
runs_on: [claude-code, cowork, codex, cursor]
requires: [none; optional brand profile; Python 3.10+ for plugin scripts]
licence: AGPL-3.0
cost: free
maintenance: "1,045 stars, last push 2026-12-22, plugin version 3.48.0 (observed 2026-12-24)"
verification: read-skill-text-partial
unread: "no record of reading its six reference files"
jobs: [reviews-and-referrals]
grooming_fit: 3
applies_to: [salon, multi-location]
revenue_lever: retention
related: [comparison.md, indranilbanerjee--review-response.md, garrettjsmith--review-management.md, ../../01-marketing/legal-compliance/ftc-reviews-and-endorsements.md, ../../01-marketing/reviews-reputation/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# reputation-management (digital-marketing-pro)

## What it is

The program-level reputation skill in Digital Marketing Pro ([skill text](https://github.com/indranilbanerjee/digital-marketing-pro/blob/main/skills/reputation-management/SKILL.md)). It is a 20 KB reference-style skill with six companion files: review strategy, review management platforms, sentiment monitoring, crisis communication, brand safety and recovery playbooks. Single replies are routed to [review-response](indranilbanerjee--review-response.md); full crises to a separate `crisis-response` skill.

## What it does

Covers review generation, negative-review frameworks, crisis planning, brand safety in advertising, sentiment monitoring, recovery plans after a bad event, fake-review attacks and employer-review sites.

## Trigger conditions

Requests to get more reviews, respond to negative reviews on any platform, prepare for or respond to a brand crisis, monitor sentiment, plan recovery, handle misinformation or fake reviews, or manage Glassdoor-type reviews.

## Inputs and outputs

Asks for the situation (proactive, reactive or maintenance), severity, industry, platforms, current review profile, brand voice, approvers, existing monitoring, history and team capacity. Output formats named in the skill: a review response, a crisis communication plan, a brand safety audit, a sentiment report, a 30/60/90-day recovery plan, or a review management playbook.

## Tools and connectors required

None. It reads the plugin's brand profile and compliance files when they exist. No review platform is connected in the files read, so every figure about the business comes from the user.

## Method it encodes

- **Generation:** ask after the service is complete; consistent velocity over spikes; pick the platforms that drive decisions in the industry; do not solicit on Yelp; sequences by email, text, in-app prompt and QR code.
- **Compliance position:** never route happy customers to public sites and unhappy ones to a private form. The companion platforms file cites the FTC's Consumer Reviews and Testimonials Rule (16 CFR Part 465) and lists gating, fake reviews, employee reviews and incentivized reviews as prohibited on Google.
- **Negative reviews:** reply within 24 hours; acknowledge, apologize for the experience without admitting fault, explain if appropriate, offer a resolution, move offline; never argue; know the legal-review triggers (threatened litigation, allegations of illegal activity, regulated topics).
- **After resolution:** it is acceptable to ask politely whether the customer would update the review, never to pressure.
- **Fake review attacks:** document timing and reviewer patterns, report with evidence, reply professionally to each, speed up genuine review generation.
- **Crisis rules:** pause scheduled promotion during a crisis; one factual correction for misinformation, no back-and-forth.

## Quality and depth

Broad more than deep. It is written for agencies and in-house teams with legal, PR and executive approvers, so a third of it (brand safety in ad placements, influencer morality clauses, Glassdoor) is irrelevant to a salon. Two points need care:

- The skill file says incentives for leaving a review "require disclosure", which is an FTC framing. Google prohibits incentives for reviews outright, which the companion file does say. An agent reading only the top-level skill could propose a disclosed incentive for Google reviews.
- The companion file mentions pre-selecting a star rating through URL parameters, with a caution. That edges toward steering and is best ignored.

Dollar figures in the companion file are labelled by the author as planning priors to be refreshed.

## Maintenance, licence and cost

AGPL-3.0, free, pushed two days before observation.

## Fit for a grooming business

Moderate. The useful parts for a groomer are the fake-review procedure, the "pause promotion during a crisis" rule, and the 30/60/90 recovery plan after a public incident such as an injury that reaches a local Facebook group or Nextdoor. The rest is enterprise baggage. A multi-location operator with a marketing manager gets more from it than a solo groomer. For everyday review work, [boringmarketer's reviews](boringmarketer--reviews.md) or [Anthropic's review-reputation](anthropic-small-business--review-reputation.md) are better fits.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

If a pet or person was hurt, see to their care first, then call your insurer the same day. Post nothing, admit nothing and pay or promise nothing until the insurer has agreed.

- After a serious incident goes public, use it to write the one statement, the internal talking points for staff, and the 90-day plan to rebuild rating and recent-review count, instead of improvising replies in comment threads.
- Stop scheduled promotional posts and ads for the days the incident is live; promoting through a pile-on costs more bookings than it earns.
- If a wave of one-star reviews arrives from people who were never clients, follow the document-report-reply sequence.

Example prompt: "Use reputation-management. A client posted on Nextdoor and Google that her dog was cut during a groom at my salon; it has 40 comments. The dog has seen a vet. My insurer has been told; I will send them your draft before posting anything. Do not admit fault, name the client or mention payment. I am a two-location salon with no PR or legal staff. Give me a severity assessment, one public statement, what my staff should say on the phone, what to pause, and a 30/60/90-day recovery plan. Google reviews: no incentives of any kind."
