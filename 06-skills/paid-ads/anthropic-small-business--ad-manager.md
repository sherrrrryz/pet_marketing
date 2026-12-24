---
title: ad-manager (Anthropic Small Business plugin)
domain: skills
type: paid-ads
angle: anthropic-small-business--ad-manager
skill_name: ad-manager
publisher: Anthropic (knowledge-work-plugins, `small-business` plugin)
source_url: https://github.com/anthropics/knowledge-work-plugins/tree/main/small-business/skills/ad-manager
kind: claude-skill
runs_on: [cowork, claude-code, claude-ai]
requires: [none to start (CSV export of the ads report); optional TikTok Ads connector, Zapier connection for Google or Meta, HubSpot, QuickBooks, Shopify or Square, Canva]
licence: Apache-2.0
cost: free (Claude plan; ad spend, Zapier and Canva are the user's own)
maintenance: "inside plugin v1.35.4 (2026-12-16); skill folder last commit 2026-12-17; repo 38.6k stars (observed 2026-12-24)"
verification: read-skill-text
jobs: [run-ads, report-results]
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: cost
related: [comparison.md, agricidaniel--paid-ads.md, coreyhaines31--ads.md, garrettjsmith--lsa-ads.md, google--ads-mcp.md, ../skill-ecosystems-and-collections/anthropic--small-business-plugin.md, ../analytics-and-reporting/anthropic-small-business--growth-pulse.md, ../../01-marketing/paid-search/_overview.md, ../../03-pet-marketing/paid-ads-for-groomers/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# ad-manager (Anthropic Small Business plugin)

## What it is

One skill in Anthropic's `small-business` plugin, written for an owner who is already spending on ads and cannot tell whether it pays. Source: [ad-manager/SKILL.md](https://github.com/anthropics/knowledge-work-plugins/blob/main/small-business/skills/ad-manager/SKILL.md) (about 9.8k characters). I read it and all five reference files, plus the three shared files it calls on (voice, page style, untrusted content). Runs in Cowork, Claude Code and the Claude apps.

## What it does

Gives each campaign a plain verdict, checks the platform's conversion count against your own records, ranks changes by monthly dollar effect, and drafts ad copy and a creative brief. After a separate yes per change, it makes the change or writes click-by-click instructions.

## Trigger conditions

Any mention of ads or ad spend, from "are my ads working" to a request for a new ad.

## Inputs and outputs

Inputs: a 30-day (and ideally 90-day) campaign export as CSV, or a connected ad account; optionally CRM or sales data for the truth check; the shared voice profile for copy. Outputs: a chat verdict, a one-page report with a per-campaign table and priced recommendations, three copy variants and a creative brief.

## Tools and connectors required

None. A CSV export is the normal starting point. The only native ads connector is TikTok; Google and others need a Zapier connection built by the sibling `build-connector` skill, or an export. The export steps cover Google Ads and TikTok, not Meta. Canva is optional.

## Method it encodes

- **No verdict without tracking.** A campaign without conversion tracking is never judged on clicks; fixing tracking comes first.
- **Minimum evidence**: 30 days or 50 results, whichever comes first, before pausing, three consecutive weeks before calling a trend. Status is measured against the account's own trailing 90 days, not internet benchmarks: within 15% is working, 15 to 40% worse is watch, over 40% worse or no results for 14 days is problem. A creative winner needs 1,000 impressions and 15 results per variant.
- **Small budget steps.** Increases of 20 to 30% at most, after 30 days of evidence. The most common fixable leak it names is ads shown outside the area you serve.
- **Two numbers, never blended.** Platform conversions and your own records are shown side by side, with no single return figure presented as fact. The owner steers by cost per closed job. The reference admits that calls and walk-ins carry no source, so the owner's own count runs low.
- **Dollars, not percentages.** Every recommendation states the monthly change in spend and the metric to watch.
- **One approval per change.** Each shows cost today, cost after, net effect and reversibility. One reference does let an owner approve several at once against a restated dollar total. Publishing a new ad is named as the highest-risk action.
- **Ad copy:** three variants testing offer, angle and format; no invented price, guarantee or response time; the page must match the ad.

## Quality and depth

Medium-deep and disciplined, but it has no keyword, match-type, negative-keyword or bidding method, and its examples are HVAC.

Three points need care:

- **Verdict versus action.** A campaign is labelled "problem" after 14 days without results, but the pause rule asks for 30 days or 50 results. The label is a warning, not permission to pause.
- **Rising costs.** The main file forbids more budget when cost per result is climbing, yet a worked example allows up to 20% more. Follow the stricter rule.
- **Before-and-after photos.** It says most platforms restrict them. Meta's rule covers [weight loss and cosmetic procedures](https://transparency.meta.com/policies/ad-standards/restricted-goods-services/health-wellness/), so it is not a reason to drop groom photos (my reading).

## Maintenance, licence and cost

Apache-2.0, Anthropic-maintained, plugin version 1.35.4 dated 2026-12-16. Free.

## Fit for a grooming business

Strong as the owner-facing "is it worth it" layer for a small Google or Meta spend. Local Services Ads, Yelp and Nextdoor are not mentioned. An account with 5 to 20 conversions a month can be judged on pausing after 30 days, but rarely reaches 15 results per ad variant, so copy tests will stay undecided.

A groomer must supply new-client counts by source in place of CRM deals. Because most grooming leads call or text, blank sources will make good ads look bad, so ask every new client how they found you. Compare December with last December, not with October.

**Privacy.** The skill suggests excluding existing customers from new-client ads. That usually means uploading your client list, and it gives no consent guidance. Google requires you to [disclose the sharing, and get consent where the law requires it](https://support.google.com/google-ads/answer/7475709?hl=en). For the verdict itself, give it counts by source, not names or phone numbers.

## How a groomer makes money with this

Before sharing an export, delete card details, addresses and anything the job does not need, and use a client number instead of names and phones where you can.

1. Export 90 days from Google Ads and from Meta, plus counts of new clients by "how did you hear about us" from the booking software.
2. Ask for the verdict per campaign and the cost per booked new client, not per click.
3. Approve one change at a time; pause a "problem" campaign only after 30 days or 50 results, and never the only one bringing in clients. Move that money to the campaign with the lowest cost per booked client.
4. Put the check-back date in the calendar.

Example prompt: "Here are my Google Ads and Meta exports for the last 90 days and my new-client counts by source. Which campaigns are paying for themselves at a $75 first groom, and what would you change, in dollars per month? Do not change anything without asking me."
