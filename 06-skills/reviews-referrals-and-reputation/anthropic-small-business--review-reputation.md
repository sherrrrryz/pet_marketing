---
title: review-reputation (Anthropic small-business plugin)
domain: skills
type: reviews-referrals-and-reputation
angle: anthropic-small-business--review-reputation
skill_name: review-reputation
publisher: Anthropic (knowledge-work-plugins, small-business plugin)
source_url: https://github.com/anthropics/knowledge-work-plugins/tree/main/small-business/skills/review-reputation
kind: claude-plugin
runs_on: [cowork, claude-code, claude-ai]
requires: [none for reviews (pasted or exported); a CRM, payments (Square, Stripe, PayPal) or storefront connector, or an appointment export, for quiet customers]
licence: Apache-2.0
cost: free (needs a paid Claude plan; connected tools billed by their vendors)
maintenance: "repo 38.6k stars, last push 2026-12-18, plugin version 1.35.4 (observed 2026-12-24); not installed on this machine"
verification: read-skill-text
jobs: [reviews-and-referrals, rebook-and-retain, report-results]
grooming_fit: 5
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [comparison.md, boringmarketer--reviews.md, ryze-ai--review-reply.md, cluster--google-business-profile-mcp-servers.md, ../../01-marketing/reviews-reputation/_overview.md, ../../03-pet-marketing/reviews-and-reputation/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# review-reputation (Anthropic small-business plugin)

## What it is

A skill in Anthropic's 44-skill `small-business` plugin ([folder](https://github.com/anthropics/knowledge-work-plugins/tree/main/small-business/skills/review-reputation)), and the only first-party Anthropic skill found that is about customer reviews. The main text and all five reference files were read in full.

## What it does

Two jobs. Public: gather Google, Yelp and Facebook reviews, group them into themes and draft a reply to every one. Private: find customers who have gone quiet by their own standards and draft a win-back message.

## Trigger conditions

Questions about reviews, ratings, complaints or repeat business: how to answer a one-star, why the rating fell, who has stopped coming.

## Inputs and outputs

In: reviews from an export, pasted text or public pages, covering 90 days by default, plus order history, refunds, disputes and complaint emails where connected. Out: a page showing the rating on each platform, sources that worked or failed, themes with word-for-word quotes, reply drafts, quiet customers ranked by past value, and three things to do this week.

## Tools and connectors required

**No connector in the plugin reads or posts Google or Yelp reviews.** You paste or export reviews, then post approved replies by hand, unless you add a separate [Google Business Profile connector](cluster--google-business-profile-mcp-servers.md). For quiet customers it wants purchase history from a customer database, a payment processor or a store. Square, Stripe and PayPal all count, so a groomer who takes payment through Square can connect it directly. Others should supply an appointment export.

## Method it encodes

- Quote customers exactly, and rank themes by how often they appear, not by the loudest review.
- Never average Google and Yelp together. Label a web pull as partial.
- Keep replies under 60 words. Negative: name the specific failure, say what changed only if something did, give a name and number, stop. Mixed: answer both halves. False: correct one fact, then stop.
- Request removal only for a clear rule breach, and expect most requests to be declined.
- Approve public replies one at a time. Check first that the owner has not already answered.
- **Quiet** means a gap over twice the customer's own usual interval; **gone** means over three times. With fewer than three visits, it uses the business average and labels it an estimate.
- Rank by past value, except that anyone who left a bad review and then stopped goes first. High-value clients get a call.
- Send one win-back, then stop. The sibling `reactivate` plans three, so choose one rule.
- Never offer a discount the owner has not approved.

## Quality and depth

Deep, with good and bad examples of each reply. Three weaknesses. It has **no way to ask for reviews** and no referral program. Its sample replies claim the business has changed something, so check that every such claim is true before posting. It says Google and Yelp both let owners download reviews but does not explain how; that was not verified, and pasting works.

## Maintenance, licence and cost

Apache-2.0, maintained by Anthropic, version 1.35.4 (2026-12-16). Free, but needs a [paid Claude plan](https://academy.claude.com/tutorials/how-to-install-the-claude-for-small-business-plugin).

## Fit for a grooming business

High. The worked example is a local service business, and judging each customer by their own rhythm suits 4-to-8-week grooming cycles. The default is slow for grooming, though: a 6-week dog is not flagged until after week 12, so ask for a tighter cut-off. Handle any claim that a pet was hurt through [the negative review playbook](../../03-pet-marketing/reviews-and-reputation/negative-review-playbook.md) before replying in public.

## How a groomer makes money with this

Before sharing an export, delete card details, addresses and anything the job does not need, and use a client number instead of names and phones where you can.

- Run it monthly on pasted reviews and an appointment export, and post approved replies the same day. Hold any review that mentions a hurt or sick pet until you have checked the facts and called your insurer.
- Work the quiet list with personal messages, only to clients with consent for that channel (Canada requires it for email too). Leave out opt-outs, open complaints and pets that have died, and include a way to opt out. Winning back three clients at $75 a visit, eight visits a year, is about $1,800 a year in sales, before groomer pay (unsourced estimate, simple arithmetic).
- Fix the top complaint, such as pickup waits or unexplained matting charges, before it reaches more reviews.

Example prompt: "Here are my Google reviews and last year's appointments from my grooming software. Show me the themes and draft a reply to every unanswered review in my voice, except any that mentions an injury or illness: list those for me with no draft. Do not claim we changed anything unless I confirm it. Then list the 15 regulars most overdue against their own schedule, flagging anyone past 1.5 times their usual gap and leaving out anyone marked opted out, open complaint or pet deceased. Do not offer a discount."
