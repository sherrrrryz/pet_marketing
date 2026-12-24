---
title: email-sequence, email-subject-lines and newsletter (OpenClaudia/openclaudia-skills)
domain: skills
type: email-and-sms
angle: cluster--openclaudia-email-skills
skill_name: email-sequence; email-subject-lines; newsletter
publisher: OpenClaudia (OpenClaudia/openclaudia-skills)
source_url: https://github.com/OpenClaudia/openclaudia-skills/tree/main/skills
kind: skill-pack
runs_on: [claude-code, codex, any-agent-skills-client]
requires: [none; optional RESEND_API_KEY to send from the command line]
licence: MIT
cost: free; Resend account needed to send
maintenance: "779 stars, last push 2026-12-01 (observed 2026-12-24)"
verification: read-skill-text-partial
unread: "the middle sections of the longer skill files"
jobs: [fill-the-book, rebook-and-retain]
grooming_fit: 3
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [comparison.md, resend--resend-skills.md, coreyhaines31--emails.md, anthropic-marketing--email-sequence.md, ../../01-marketing/email-sms-marketing/email-newsletter.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# email-sequence, email-subject-lines and newsletter (OpenClaudia/openclaudia-skills)

## What it is

Three single-file email skills from `OpenClaudia/openclaudia-skills`, a 78-skill open-source marketing pack. They are grouped here because they share an author, a format (one `SKILL.md` each, no references or scripts: 16 KB, 13 KB and 8 KB) and a template-driven style. Verification note: the frontmatter and opening sections of all three were read in full, and the heading structure and the sending section of `email-sequence` were read; the middle of the longer files was skimmed by heading only.

## What it does

- **email-sequence**: drafts drip and nurture flows from five built-in templates (welcome 5 emails, abandoned cart 3, re-engagement 4, product launch 6, onboarding 7), with copy rules, HTML guidance and an output format that ends in an A/B plan. It can also **send**, by calling the Resend API with `curl` if a `RESEND_API_KEY` is set.
- **email-subject-lines**: generates and evaluates subject lines by formula (curiosity, urgency, personalization and others), defaulting to ten options with three A/B pairs and length targets of 30–50 characters.
- **newsletter**: plans and grows a newsletter (it names three archetypes, starting with curated links and the single original essay), with subscriber-growth and monetization advice aimed at creator platforms such as Substack and Beehiiv.

## Trigger conditions

Each lists explicit trigger phrases in its description: "email sequence", "drip campaign", "welcome series", "send email" and "send sequence" for the first; "subject line ideas", "improve open rates" for the second; "newsletter strategy", "grow my newsletter" for the third.

## Inputs and outputs

The sequence skill gathers eight inputs (type, product or service, audience, goal, sender name, tone, ESP, existing metrics) and returns an overview, individual emails, segmentation rules, success metrics and a 30-day test plan. The subject-line skill wants purpose, a content summary, audience, tone, brand do's and don'ts and past performers. The newsletter skill produces content structure and growth plans.

## Tools and connectors required

`email-sequence` declares `allowed-tools: Bash` so it can check for the API key and post to Resend's single and batch endpoints. Without the key it drafts only. The sender domain must be verified in Resend. The other two need nothing.

## Method it encodes

- Template first: every sequence type has a fixed email count and day-by-day spacing.
- Subject and preview rules: 30–50 characters, front-load the key word, custom preview text of 40–90 characters that does not repeat the subject, first-name personalization used sparingly.
- A spam-trigger avoidance list and plain HTML guidance.
- In the sending section, a compliance paragraph: every marketing email needs a visible unsubscribe link, postal address and honest From and subject; add one-click `List-Unsubscribe` headers; the unsubscribe endpoint must act on POST because link scanners fetch every URL; rate-limit large batches.
- The newsletter skill's impact claims for subject formulas ("High", "Medium") are unsourced.

## Quality and depth

Medium. Clear, usable templates and the only community *drafting* skill here with a built-in send path. Three cautions. First, the send path is a raw API call with no approval gate, no consent check and no suppression-list lookup; the batch endpoint sends several emails at once, which is not how a timed sequence should be delivered. Second, sending a marketing sequence through a transactional API leaves unsubscribe handling to the user to build. Third, the batch example blurs "send email 1 to many people" with "send all emails now". Compare the gated approach in `indranilbanerjee--send-email-campaign.md`.

## Maintenance, licence and cost

MIT, free, last pushed 2026-12-01.

## Fit for a grooming business

The templates are e-commerce and SaaS shaped (cart, launch, onboarding) and need the usual re-mapping to welcome, rebook and win-back. The subject-line skill is directly usable by anyone writing a salon newsletter. The newsletter skill's monetization and paid-subscriber content is irrelevant to a groomer; its content-structure advice is fine. Do not let an agent use the Resend send path for client lists unless unsubscribe handling and consent are already solved elsewhere.

## How a groomer makes money with this

Before installing, have someone read the full instructions, including the send commands (we skimmed the middle sections), and keep that exact version. Do not give it a Resend key.

- Generate ten subject lines for the monthly "openings and seasonal tips" email and test two; on a small list the cheapest lever is getting the email opened at all.
- Use the re-engagement template as the starting draft for a lapsed-client series, then move it into the salon's real ESP, for clients who agreed to marketing email only, leaving out open complaints and pets that have died.

Example prompt: "Use email-subject-lines: monthly newsletter from a dog grooming salon, content is December holiday booking slots filling up plus a paw-care tip. Friendly, no all caps, no fake urgency. Give me ten options and pick two to A/B."
