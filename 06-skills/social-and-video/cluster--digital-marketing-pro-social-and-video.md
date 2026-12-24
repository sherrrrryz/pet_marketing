---
title: social-strategy, content-calendar, schedule-social, video-script, video-packaging (digital-marketing-pro)
domain: skills
type: social-and-video
angle: cluster--digital-marketing-pro-social-and-video
skill_name: social-strategy / content-calendar / schedule-social / video-script / video-packaging
publisher: Indranil Banerjee (indranilbanerjee)
source_url: https://github.com/indranilbanerjee/digital-marketing-pro
kind: claude-plugin
runs_on: [claude-code, cowork, codex, cursor]
requires: [brand profile created by the plugin; Python 3.10+ for scripts; a social-platform or scheduler MCP server for schedule-social]
licence: AGPL-3.0
cost: free
maintenance: "1.0k stars, last push 2026-12-22, plugin version 3.48.0"
verification: read-skill-text-partial
unread: "parts of the skill texts and most reference files"
jobs: [fill-the-book, report-results]
grooming_fit: 3
applies_to: [salon, multi-location]
revenue_lever: acquisition
related: [comparison.md, coreyhaines31--social.md, buffer--buffer-mcp.md, postiz--postiz-agent.md, ../../01-marketing/legal-compliance/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# digital-marketing-pro: social and video skills

## What it is

Five slash-command skills inside Digital Marketing Pro, an open-source plugin that describes itself as 164 skills and 24 agents built around a stored brand profile. Read for this file: `social-strategy` (59 lines), `content-calendar` (57), `schedule-social` (87), `video-script` and the head of `video-packaging`. The plugin also has an `influencer-creator` folder (briefs, contracts, FTC compliance, UGC strategy) of which only the UGC reference was skimmed, and `influencer-brief`, seen by listing only.

## What it does

- `social-strategy`: per-platform strategy with pillars, cadence, engagement playbook, KPIs and a 30-day plan.
- `content-calendar`: dated topics by platform with pillar and funnel tags and repurposing chains.
- `schedule-social`: formats one brief into per-platform variants and schedules them through connected MCP servers, behind a typed approval.
- `video-script`: a timestamped script with three hook variants, visual and audio columns, captions and a cover-frame concept.
- `video-packaging`: title and thumbnail-text pairs, or a critique of existing ones.

## Trigger conditions

Each is a named command such as `/digital-marketing-pro:social-strategy`. `schedule-social` sets `disable-model-invocation`, so the agent cannot start it on its own; a person must call it.

## Inputs and outputs

All load the active brand profile from `~/.claude-marketing/brands/` and any stored guidelines and compliance rules. `schedule-social` takes post content, platforms, date and time or "optimal", hashtags, link with tracking parameters, media, alt text and an optional first comment. It returns per-platform confirmations with post identifiers, character counts against limits, media-spec checks, tracking parameters and log entries.

## Tools and connectors required

Strategy, calendar and script skills need only the brand profile. `schedule-social` needs MCP servers that can write to the platforms; the plugin's connector guide names Buffer, X and LinkedIn for social and tells users to add them through the connectors panel. It ships no social publishing server of its own. Without a connector the skill can prepare variants but cannot schedule.

## Method it encodes

- A mandatory execution gate: show a full summary, require the user to type yes, record the approval with a script, execute, then mark it executed. Ambiguous input cancels. Failed writes are not retried automatically; after a timeout the agent must look the post up on the platform before re-sending, to avoid duplicates.
- After scheduling, query the platform to confirm the queue matches.
- Every skill opens with a block telling the agent to treat fetched or pasted material as untrusted.
- `video-script` separates organic scripts from ads and gives format rules for ads (for a 15-second skippable spot the message must land before the skip button at five seconds). Organic scripts must declare how the video will be found: search, browse or both. UGC-style ads still need disclosure.
- `video-packaging` forbids the title and thumbnail text from repeating each other's words.

## Quality and depth

Deep on process and safety, thinner on craft. The scheduling skill has the strictest approval and duplicate-prevention design of anything reviewed. The strategy and calendar skills are procedural outlines that lean on agent definitions for substance. The whole system assumes an agency or in-house team; setup overhead (brand profile, approval records, execution logs) is heavy for one person.

## Maintenance, licence and cost

AGPL-3.0, free. 1.0k stars, pushed 2026-12-22, version 3.48.0. AGPL matters only if someone redistributes or hosts a modified version.

## Fit for a grooming business

Best for a multi-location operator or a marketer serving several salons, where per-brand profiles, approvals and logs earn their keep. For a solo groomer the brand-profile setup and command vocabulary are more than the job needs; [coreyhaines31--social.md](coreyhaines31--social.md) plus a scheduler connector does the same work with less ceremony. The approval gate is worth copying into any groomer agent: nothing with a client's pet in it should go live without a human yes. `video-script`'s ad rules are useful once a salon boosts its best Reel.

## How a groomer makes money with this

Before installing, have someone read the instructions and any scripts, and keep that exact version. Use only photos and clips whose owners gave written permission to post them.

1. Multi-location: create one brand profile per salon so captions carry the right town, booking link and staff names.
2. Run `content-calendar` monthly with local key dates (school holidays, shedding season, de-shed promotions).
3. Use `schedule-social` with Buffer connected; review the execution summary on a phone and type yes.
4. Use `video-script` to write a 15-second ad cut of the month's best transformation before boosting it. First get the owner's written permission for ad use, and set a total budget and end date.

Example prompt: "/digital-marketing-pro:schedule-social Schedule this before/after carousel of Milo the schnauzer (owner's written permission on file) to our Riverside salon's Instagram and Facebook Page for Thursday 6pm local time, caption variants per platform, alt text for both images, booking link with UTM tags. Show me the execution summary first."
