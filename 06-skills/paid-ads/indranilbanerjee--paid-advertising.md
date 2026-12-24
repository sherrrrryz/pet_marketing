---
title: paid-advertising, ad-creative and launch-ad-campaign (digital-marketing-pro)
domain: skills
type: paid-ads
angle: indranilbanerjee--paid-advertising
skill_name: paid-advertising; ad-creative; launch-ad-campaign
publisher: Indranil Banerjee (indranilbanerjee)
source_url: https://github.com/indranilbanerjee/digital-marketing-pro/tree/main/skills/paid-advertising
kind: claude-plugin
runs_on: [claude-code, cowork]
requires: [brand profile created by the plugin; Python 3.10+ for scripts; an ads MCP server for launches]
licence: AGPL-3.0
cost: free
maintenance: "1.0k stars, last push 2026-12-22 (observed 2026-12-24)"
verification: read-skill-text-partial
unread: "no record of reading its 13 reference files"
jobs: [run-ads]
grooming_fit: 2
applies_to: [multi-location]
revenue_lever: acquisition
related: [google--ads-mcp.md, meta--ads-mcp.md, coreyhaines31--ads.md, comparison.md, ../../01-marketing/paid-search/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# paid-advertising, ad-creative and launch-ad-campaign (digital-marketing-pro)

## What it is

Three ads skills inside Indranil Banerjee's `digital-marketing-pro` plugin, which presents itself as a marketing operating system with brand profiles, approval records and connector scripts. Source: [github.com/indranilbanerjee/digital-marketing-pro](https://github.com/indranilbanerjee/digital-marketing-pro). `paid-advertising` is 25 KB with 12 platform reference files; `launch-ad-campaign` is 17 KB; `ad-creative` is 7 KB.

## What it does

- `paid-advertising`: structures or fixes campaigns on Google, Meta, LinkedIn, TikTok, Microsoft, retail media and programmatic, with dated notes on platform and API changes.
- `ad-creative`: writes ad copy variants to platform specs, scored for quality and compliance, in the brand voice.
- `launch-ad-campaign`: creates a campaign on a connected platform behind an approval gate, then sets up monitoring.

## Trigger conditions

`paid-advertising` loads for structuring or fixing paid ads and questions such as whether to use Performance Max. `launch-ad-campaign` cannot be invoked by the model on its own; the user must call it.

## Inputs and outputs

All three expect a brand profile on disk and ask for business type (local business is one option), platforms, monthly budget, goals, audience and tracking status. Outputs are plans, copy sets and, for launches, an execution summary followed by connector calls and log entries.

## Tools and connectors required

Python scripts for approvals, campaign history and benchmarks. Launches need a connected ads MCP server. Without one the plan stays on paper.

## Method it encodes

The launch skill has the most explicit write-safety procedure of any skill reviewed. It shows a full preview, requires the user to type yes, records the approval, and only then executes. Every campaign, ad set and ad is created paused regardless of user preference. Turning it on is a second write with its own summary and fresh approval. Failed executions are never retried automatically. Both writes are logged with approval IDs. The skill admits that a write through an MCP tool is outside its script-level check and relies on the typed approval and the host's permission prompt.

`paid-advertising` is a change log as much as a method: Google's AI Max auto-upgrade, the end of new Smart campaigns, the retirement of call-only ads, Meta and TikTok API changes. One line is aimed at small advertisers: under $5,000 a month, concentrate on one platform and add a second only after the first shows diminishing returns. It tells the agent to label press-sourced product news as reported, not confirmed.

It mentions Local Services Ads only as API facts: Google Ads API v24.2 added a field for managing LSA inside Performance Max asset groups, and v26 requires a country code when creating a Local Services Performance Max campaign. There is no LSA strategy.

## Quality and depth

Deep and heavily dated, which helps trust but makes it read like release notes. One stale fact found: its connector table (checked 2026-10-04) calls Google's official MCP server strictly read-only, while Google's own page and repository now document a limited set of write tools ([details](google--ads-mcp.md)). That is a reminder that skill text ages quickly.

## Maintenance, licence and cost

AGPL-3.0, free, pushed 2026-12-22. The copyleft licence matters if someone builds a commercial agent from it.

## Fit for a grooming business

Low as shipped. The plugin assumes brand folders, approval records and API version tables, which is an agency workflow. A groomer gets little from it directly. Its value to this project is as a design reference: the paused-by-default, two-approval launch pattern is what a grooming growth agent should copy. The $5,000 rule supports the advice in [paid search for groomers](../../01-marketing/paid-search/_overview.md) to run one channel well.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- If you let any agent create a campaign, insist on this pattern: created paused, you review in the ad platform, then a separate approval to go live.
- Use `ad-creative` only if you have already set up a brand profile; otherwise a lighter copy skill is quicker.
- Take the one-platform rule seriously at grooming budgets.

Example prompt: "/digital-marketing-pro:launch-ad-campaign google. Build a Search campaign for my grooming salon at $20 a day, 6-mile radius, presence-only targeting. Show me the full execution summary first. Create everything paused and do not activate until I approve separately."
