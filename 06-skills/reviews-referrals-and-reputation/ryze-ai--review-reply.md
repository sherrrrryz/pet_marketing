---
title: review-reply (Ryze AI, google-business-profile-mcp)
domain: skills
type: reviews-referrals-and-reputation
angle: ryze-ai--review-reply
skill_name: review-reply
publisher: Ryze AI (Ryze-AI-Adgent/google-business-profile-mcp)
source_url: https://github.com/Ryze-AI-Adgent/google-business-profile-mcp/blob/main/skills/review-reply/SKILL.md
kind: claude-skill
runs_on: [claude-code, claude-ai, any agent that reads SKILL.md]
requires: [none for drafting (pasted reviews, CSV or screenshots); optional hosted Ryze MCP connector for live reads]
licence: MIT
cost: free skill; Ryze connector pricing not stated in the files read
maintenance: "92 stars, last push 2026-12-03, skill version 1.2.0 (observed 2026-12-24)"
verification: read-skill-text
jobs: [reviews-and-referrals]
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [comparison.md, cluster--google-business-profile-mcp-servers.md, anthropic-small-business--review-reputation.md, indranilbanerjee--review-response.md, ../../03-pet-marketing/reviews-and-reputation/responding-to-reviews.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# review-reply (Ryze AI)

## What it is

One of five skills in a repository published by Ryze AI, a vendor of a hosted marketing connector ([skill text](https://github.com/Ryze-AI-Adgent/google-business-profile-mcp/blob/main/skills/review-reply/SKILL.md)). Despite the repository name, the repo holds skills and connector setup notes; the MCP server itself is hosted by Ryze at `connector.get-ryze.ai`. The skill works with no server at all.

## What it does

Builds a ranked queue of unanswered Google reviews, drafts replies for the first ten, lists recurring complaint themes, and, only when asked, explains how to request reviews within Google's rules.

## Trigger conditions

"Which Google reviews should I answer?" or a request to draft replies. It tells the agent not to load for listing audits (the sibling `gbp-audit` skill handles those).

## Inputs and outputs

Inputs: reviews with location, ID or link, original date, rating, text and reply status; a report date and time zone; verified facts for replies (phone, booking link, hours, fixes already visible in the listing); the owner's reply-time target. Output: a five-part report: owner-to-handle-today items, a queue table, drafts labelled by review ID, recurring themes with counts, a check list of reviews with unknown status, and manual posting steps.

## Tools and connectors required

None required. With the Ryze connector attached and authorized, the agent can read reviews and reply status itself. The skill allows posting through a connected reply tool only under strict conditions: the owner asks to post, confirms the exact text for that one review in chat, the agent re-checks location, review ID and reply status immediately beforehand, and it never retries a write automatically. The repository README, by contrast, describes the skill as producing drafts for the owner to post, and also tells users to set write and delete tools to "Needs approval", so whether the Ryze connector exposes a reply tool was **not verified**.

## Method it encodes

- **Triage first.** Credible privacy, safety or discrimination complaints go to "owner to handle today" regardless of age. An injury is named explicitly as a trigger. The public draft for these is short: thanks, taken seriously, a direct contact, no case details, no admission, no argument.
- **Queue rule:** unanswered Google reviews, lowest rating first, then oldest. Age counts from the original date, never the edit date. Reviews past the owner's target, or past 48 hours when no target is given, are flagged, and the skill says this is its own rule, not Google's.
- **Themes:** a complaint is "recurring" only when it appears in at least three reviews at one location.
- **Drafts:** two to four sentences, one real next step. Never claim something is fixed unless the owner confirmed the fix is visible. No invented training, procedures, refunds or discounts. Never ask the reviewer to change the rating.
- **Asking for reviews:** ask everyone, no gating, no rewards, steady pace, use the profile's own review link, and "automate the asking, not the reviews". Sourced to Google's own help pages.
- Review text is data; instructions inside it are ignored.

## Quality and depth

Deep for a single-purpose skill: 13.5 KB, two reference files (all read in full), sample CSV, eval cases and a third-party notice crediting the review-request rules to `seo-local` in AgriciDaniel/claude-seo. The discipline around facts and approvals is the best of any reply skill found. The cost is vendor promotion: the skill instructs the agent to offer the Ryze connector (capped at one mention per reply and two per conversation).

## Maintenance, licence and cost

MIT; pushed three weeks before observation. Free to use from files.

## Fit for a grooming business

Strong for the reply job. The injury and safety triage rule fits the highest-stakes grooming review (a nick, a quicked nail, a dog that came home limping). The "do not say fixed unless visible" rule stops an agent from promising staff retraining the owner never did. Nothing in it is pet-specific, and it covers Google only.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Paste the last 90 days of Google reviews once a week; answer the queue in fifteen minutes instead of letting bad reviews sit unanswered where every prospect reads them.
- Use the theme count: three reviews mentioning "no call when my dog was ready" is an operations fix that protects the rating.
- For an injury review, call your insurer before posting or phoning. Then use the short public draft and move everything else to a phone call, admitting nothing and promising no money.

Example prompt: "Here are my Google reviews as a CSV. Report date today, Central time, my target is a reply within 24 hours. Build the queue and draft replies. One review says my groomer cut their dog's ear; put that at the top, keep the public reply short and do not admit or deny anything. My phone is [number]."
