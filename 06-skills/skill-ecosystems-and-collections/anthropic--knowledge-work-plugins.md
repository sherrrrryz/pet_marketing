---
title: knowledge-work-plugins (Anthropic)
domain: skills
type: skill-ecosystems-and-collections
angle: anthropic--knowledge-work-plugins
skill_name: knowledge-work-plugins
publisher: Anthropic
source_url: https://github.com/anthropics/knowledge-work-plugins
kind: skill-pack
runs_on: [cowork, claude-ai, claude-desktop, claude-code]
requires: [none to start; connectors optional per plugin]
licence: Apache-2.0
cost: free; connected services billed by their providers
maintenance: "38.6k stars, 4.4k forks, last push 2026-12-18 (gh api, 2026-12-24); marketing plugin installed locally at v1.2.0"
verification: read-skill-text-partial
unread: "most individual skills in the pack; this entry judges the pack as a whole"
jobs: [fill-the-book, rebook-and-retain, reviews-and-referrals, convert-leads, report-results]
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [anthropic--small-business-plugin.md, anthropic--cowork-plugin-management.md, cluster--official-directories.md, comparison.md, ../strategy-and-planning/, ../content-and-copy/]
sourcing: web-researched
last_updated: 2026-12-24
---

# knowledge-work-plugins (Anthropic)

## What it is

Anthropic's open-source repo of role plugins, built for Cowork and compatible with Claude Code: [anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins). The README says the repo hosts only Anthropic's own plugins and that the full catalog is at claude.ai/plugins.

## What it does

Each plugin turns Claude into a role specialist. Every plugin folder in the repo on 2026-12-24, with `SKILL.md` counts from the repo tree:

| Plugin | Skills | Use to a groomer |
|---|---|---|
| `small-business` | 44 | **High. The only small-business-oriented plugin; see its own file** |
| `marketing` | 8 | Medium: campaign plans, email sequences, brand review, SEO audit, performance report |
| `productivity` | 4 | Medium: task list and memory |
| `customer-support` | 5 | Medium: reply drafting, knowledge-base articles |
| `operations` | 9 | Low to medium: process docs, capacity plan |
| `human-resources` | 9 | Low to medium: job offers, onboarding, for shops that hire |
| `design` | 7 | Low |
| `data` | 10 | Low: needs exports or a warehouse |
| `sales` | 36 | Low: B2B pipeline |
| `finance` | 8 | Low: corporate close and SOX |
| `legal` | 9 | Low: in-house legal |
| `product-management` | 8 | None |
| `engineering` | 10 | None |
| `enterprise-search` | 5 | None |
| `bio-research` | 6 | None |
| `cowork-plugin-management` | 2 | Builder tool; see its own file |
| `pdf-viewer` | 1 | Utility |
| `partner-built/` | apollo 3, brand-voice 3, common-room 10, slack 2, zoom-plugin (developer SDK skills) | brand-voice is the useful one |

The repo's `marketplace.json` lists 123 plugins in total because it also points at partner repos (Canva, Zapier, QuickBooks, ActiveCampaign, HubSpot, Postiz, Synthflow, Twilio, Wix and others). The README table still says "11 plugins", which is out of date against the tree.

## Trigger conditions

Skills fire on matching requests; each is also a slash command such as `/marketing:email-sequence`.

## Inputs and outputs

Inputs are a plain request plus whatever is connected or pasted. Outputs are documents: briefs, sequences, reports, HTML dashboards.

## Tools and connectors required

Each plugin ships an `.mcp.json`. The marketing plugin pre-wires Slack, Canva, Figma, HubSpot, Amplitude, Notion, Ahrefs, Similarweb, Klaviyo and Supermetrics. Without them the skills fall back to pasted data.

## Method it encodes

The pack's distinctive mechanism is tool-agnostic placeholders. The marketing plugin's `CONNECTORS.md` (read from the installed copy) explains that skill text refers to a category such as `~~email marketing` or `~~SEO`, and the connector file supplies the actual product. That is the shared-context mechanism for tools. For business context the pack is uneven: `small-business` stores a business profile, voice profile and brand style; `marketing` relies on the user supplying brand guidelines each time or on the partner `brand-voice` plugin; `productivity` keeps a memory file.

## Quality and depth

Installed marketing skills run from about 4.6 KB to 19 KB each (93 KB for eight). They are well structured and conservative, and written for an in-house marketing team: channels, stakeholders and pipelines rather than walk-in trade. Everything is markdown and JSON, with no code to audit, which is a real safety advantage over community packs that ship scripts.

## Maintenance, licence and cost

Apache-2.0, actively pushed, free. The README says pull requests are not actively maintained.

## Fit for a grooming business

Install `small-business` first and `marketing` second. Skip the rest unless there is staff (HR) or a real support inbox. The baggage in `marketing` is B2B vocabulary (MQLs, product launches, competitive battlecards); a groomer has to supply services, prices, service area and the fact that the "customer" is a pet owner with a 4 to 8 week repeat cycle.

## How a groomer makes money with this

1. `small-business` for the weekly loop: leads answered, quiet clients won back, reviews replied to. Win-back goes only to clients with a recorded opt-in, with an opt-out line.
2. `marketing:email-sequence` for a new-client welcome series and a lapsed-client series; `marketing:campaign-plan` for seasonal pushes (holiday, shedding season, back to school).
3. Use `cowork-plugin-customizer` to swap the placeholder tools for the ones you own.

Example prompt: "Plan a four-week holiday-booking campaign for my two-table salon: email, texts and Google posts, budget $150 at most, and no more bookings than our open slots. Text only clients with a recorded written opt-in; leave out STOP replies, open complaints and pets that have died. Opt-out line in every message. Drafts only."
