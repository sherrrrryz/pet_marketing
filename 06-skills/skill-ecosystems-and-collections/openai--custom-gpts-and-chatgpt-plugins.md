---
title: Custom GPTs, the GPT Store and ChatGPT / Codex plugins (OpenAI)
domain: skills
type: skill-ecosystems-and-collections
angle: openai--custom-gpts-and-chatgpt-plugins
skill_name: Custom GPTs (retiring) and ChatGPT / Codex plugins
publisher: OpenAI
source_url: https://help.openai.com/en/articles/20001519-custom-gpt-retirement-and-migration-faq
kind: format
runs_on: [chatgpt, codex]
requires: [ChatGPT account; plan-dependent]
licence: proprietary platform
cost: needs a ChatGPT plan; plugin contents may be free
maintenance: "help-centre pages read 2026-12-24; custom GPT retirement dated 2026-12-11"
verification: read-readme
jobs: []
grooming_fit: 3
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [agentskills--open-standard-and-npx-skills.md, cluster--gemini-extensions-and-codex-plugins.md, comparison.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Custom GPTs, the GPT Store and ChatGPT / Codex plugins (OpenAI)

## What it is

A custom GPT was OpenAI's packaged assistant: instructions, up to 20 knowledge files (each up to 512 MB), built-in capabilities, and either custom actions (API calls) or connected apps, per the [creation help page](https://help.openai.com/en/articles/8554397-creating-a-gpt). As read on 2026-12-24, that format is being retired and replaced by **plugins** that contain skills and MCP servers.

## What it does

It was the most widely used way for a non-technical person to share a configured assistant by link. Pet-grooming GPTs in the GPT Store are covered, if any survive, in `../pet-specific/`.

## Trigger conditions

A GPT was chosen manually by the user (open it, then chat). That is the key behavioural difference from skills, which the model selects on its own from descriptions. The replacement plugins behave like skills.

## Inputs and outputs

Old format: instructions text plus uploaded files, configured in a web form. New format, per [learn.chatgpt.com/docs/plugins](https://learn.chatgpt.com/docs/plugins): a plugin bundling skills (reusable instructions), MCP servers, browser extensions and hooks, installed from a Plugins tab in ChatGPT (web, desktop, mobile) or `/plugins` in Codex CLI.

## Tools and connectors required

Per OpenAI's creation page, creating and publishing new GPTs is no longer available on personal accounts (Free, Go, Plus, Pro); those users can only use existing GPTs until retirement.

## Method it encodes

The retirement FAQ gives the migration rules, which tell you what was portable all along:

- Instructions become a plugin **skill**; knowledge files are copied as reference files; connected apps are added to the plugin.
- Custom actions, the selected model and public sharing settings do **not** carry over. Drafts do not transfer.
- Dates stated: new-GPT creation ended 2026-10-26 for affected Enterprise workspaces; standard retirement 2026-12-11 at 10 AM Pacific; 2027-02-28 for FedRAMP and approved-deferral workspaces.

The practical reading: the industry converged on the skill-plus-MCP shape. Several community packs already ship `.codex-plugin/plugin.json` beside their Claude manifest (coreyhaines31, alirezarezvani, claude-seo, digital-marketing-pro, notfair), so one repo serves both.

## Quality and depth

GPTs were shallow by design: one instruction block, no progressive disclosure, no scripts beyond Code Interpreter. Plugins close that gap. The help pages read did not describe what happens to the GPT Store listing pages themselves.

## Maintenance, licence and cost

Platform is proprietary. Dates are OpenAI's own and described as varying by account and workspace; check the notice in your own account.

## Fit for a grooming business

For a groomer who already pays for ChatGPT, the plugin route is now equivalent in shape to Claude's. Anything built as a custom GPT (a "salon assistant" GPT with your price list uploaded) needed migrating by the retirement date, and any custom action to booking software has to be rebuilt as a connector or MCP server. Do not buy or build new custom GPTs.

## How a groomer makes money with this

1. If you relied on a custom GPT for client messages, copy its instructions and files into a skill folder now; that asset then works in ChatGPT plugins and in Claude.
2. Choose packs that ship both Claude and Codex manifests so you are not locked to one vendor, and have someone read a pack's instructions and scripts before installing it.
3. Keep the business facts (prices, policies, service area) in a plain file you own, not inside a vendor's builder form.

Example prompt: "Here are the instructions and price list from my old salon GPT. Rewrite them as a SKILL.md with a references/prices.md file."
