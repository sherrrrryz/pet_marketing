---
title: Official directories and marketplaces (Anthropic, MCP Registry)
domain: skills
type: skill-ecosystems-and-collections
angle: cluster--official-directories
skill_name: claude.com/plugins directory; claude-plugins-official; knowledge-work-plugins marketplace; anthropic-agent-skills; Connectors directory; MCP Registry
publisher: Anthropic; Model Context Protocol project
source_url: https://claude.com/plugins
kind: directory
runs_on: [claude-ai, claude-desktop, cowork, claude-code, any-mcp-client]
requires: [a Claude account]
licence: Apache-2.0 for the Anthropic repos; listed plugins carry their own
cost: free to browse and install
maintenance: "claude-plugins-official 50.5k stars, last push 2026-12-21; knowledge-work-plugins 38.6k stars, last push 2026-12-18; pages read 2026-12-24"
verification: read-readme
jobs: []
grooming_fit: 5
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [cluster--community-directories.md, anthropic--claude-plugins-and-marketplaces.md, anthropic--knowledge-work-plugins.md, mcp--servers-and-connectors.md, comparison.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Official directories and marketplaces

## What it is

The first-party places to find skills, plugins and connectors. Six were opened.

| Directory | What it lists | Size observed 2026-12-24 | Vetting stated |
|---|---|---|---|
| [claude.com/plugins](https://claude.com/plugins) | Plugins for chat, Cowork and Claude Code | 2,349 plugins; 866 "with skills"; filters for 12 departments and about 24 industries | Many carry an "Anthropic verified" label; the page does not define it. Docs say every directory version gets automated validation and a security scan |
| `claude-plugins-official` ([repo](https://github.com/anthropics/claude-plugins-official)) | Claude Code marketplace | 316 entries in the cached `marketplace.json`; 123 tagged development, 70 productivity | Being reduced to Anthropic's own plugins; submissions moved to `claude.ai/directory/manage` |
| `knowledge-work-plugins` ([repo](https://github.com/anthropics/knowledge-work-plugins)) | Cowork-oriented marketplace | 123 entries in `marketplace.json`; 22 live in the repo itself (17 Anthropic plugins, 5 partner-built) | README says the repo hosts only Anthropic's plugins and is not the full list |
| `anthropic-agent-skills` ([anthropics/skills](https://github.com/anthropics/skills)) | Example and document skills | 5 plugins, 19 skills plus a template | Anthropic-authored; README calls them demonstration and educational |
| Connectors directory (`claude.ai/customize/connectors`) | MCP connectors | not counted | Verified / Community / Custom labels |
| MCP Registry ([repo](https://github.com/modelcontextprotocol/registry)) | MCP servers for any client | not stated | README describes a preview-stage registry; no vetting described |

## What it does

Answers "is there already a plugin for X?" with a source whose install path is one click and whose listed versions have at least been scanned.

## Trigger conditions

Not applicable. Use the directory when choosing what to install; use the Industry filter on claude.com/plugins to narrow.

## Inputs and outputs

Search by service name or browse by department, industry, topic or type. Output is an Add or Connect button in claude.ai, or an install command for Claude Code.

## Tools and connectors required

None to browse. Team and Enterprise Owners control which sources members can see.

## Method it encodes

The useful reading is what each label actually promises:

- Directory listing means automated validation plus a security scan per version. It does not cover a plugin added by marketplace URL or uploaded.
- "Verified" on a connector means tested for quality and compatibility and policy-compliant at review time; the docs state it is not a security audit.
- Official marketplaces auto-update by default in Claude Code, except `knowledge-work-plugins` and `first-party-plugins`, which do not.

## Quality and depth

Coverage relevant to a groomer, read from the two cached or fetched manifests: Stripe, PayPal, SumUp, QuickBooks, ActiveCampaign, HubSpot (sales), Canva, Wix, Hostinger, Zapier, Twilio, Synthflow (voice agents), Postiz (social scheduling), Airtable, monday CRM, Windsor.ai, LegalZoom, and one small-business bundle. Square, Mailchimp, Xero and Gusto have no marketplace entry of their own in either manifest; they are reachable as connectors declared inside the `small-business` plugin. Marketing-method packs are thin in the official lists: Anthropic `marketing`, `small-business`, `brand-voice`, plus third-party `searchfit-seo` and `adspirer-ads-agent`. None of the big community marketing packs compared in this folder appeared in either manifest. No entry is specific to pets, grooming or salons.

## Maintenance, licence and cost

Very active. The split between a repo-based marketplace and the claude.ai directory is mid-transition, so the repo counts above will shrink.

## Fit for a grooming business

This is where a groomer should start and, for connectors, where they should stay. It covers tools and generic small-business workflows; it does not cover local-SEO depth or anything grooming-specific.

## How a groomer makes money with this

1. Install `small-business` from the directory and connect the two tools you use most, read-only where offered and with approval left on; its onboarding skill is built around that.
2. Search the Connectors directory for your payment processor and email tool by name before considering any third-party bridge.
3. Treat anything outside these directories as needing a read-through first.

Example prompt: "Search the plugin directory for anything that connects to Square appointments or handles review replies, and tell me what each would be allowed to do."
