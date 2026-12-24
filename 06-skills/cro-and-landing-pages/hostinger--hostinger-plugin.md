---
title: Hostinger plugin (remote MCP server and hosting skills, incl. hostinger-headless)
domain: skills
type: cro-and-landing-pages
angle: hostinger--hostinger-plugin
skill_name: hostinger (plugin); skills hostinger-headless, deploy-to-hosting, connect-domain, troubleshoot-website, audit-hosting, migrate-to-hosting, maintain-wordpress
publisher: Hostinger
source_url: https://github.com/hostinger/claude-plugin
kind: claude-plugin
runs_on: [claude-code, any-mcp-client]
requires: [Hostinger account (OAuth sign-in or HOSTINGER_API_TOKEN), paid Hostinger hosting plan]
licence: not stated
cost: free plugin; needs a paid Hostinger plan (pricing not checked)
maintenance: "15 stars, last push 2026-12-24 (observed 2026-12-24)"
verification: read-readme
jobs: [convert-leads]
grooming_fit: 3
applies_to: [salon, mobile, home-based]
revenue_lever: acquisition
related: [comparison.md, wix--wix-plugin.md, automattic--build-with-wordpress.md, lovable--lovable-plugin.md, cluster--core-web-vitals-and-pagespeed.md, ../../01-marketing/website-conversion-optimization/website-platforms.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Hostinger plugin

## What it is

Hostinger's official plugin in the Claude Code marketplace ([source](https://github.com/hostinger/claude-plugin)). It connects the agent to a single remote MCP server (`https://mcp.hostinger.com`, browser sign-in, nothing to install locally) and adds twelve skills: seven for web hosting and five for VPS servers. Read: the marketplace entry, the MCP config, the README, and the opening section of the 40k-character `hostinger-headless` skill. The other skills are known from the README table only, hence `read-readme`.

## What it does

Through the MCP server: deploy websites, manage hosting, register and manage domains and DNS, mailboxes, WordPress sites, online stores, email-marketing contacts, subscriptions and orders, and VPS servers.

Hosting skills, per the README:

- `hostinger-headless`: build a new site from a prompt, optionally with a store or a WordPress backend.
- `deploy-to-hosting`: deploy static sites, Node.js or PHP apps, WordPress plugins and themes.
- `connect-domain`: attach a domain, point DNS without losing email records, install SSL.
- `troubleshoot-website`: find and fix why a site is down, slow, erroring, insecure or failing to build.
- `maintain-wordpress`: updates and vulnerability checks across WordPress sites.
- `audit-hosting`: a prioritized to-do list for the whole account that changes nothing.
- `migrate-to-hosting`: move a site from another host, tested before DNS moves.

## Trigger conditions

Plain requests; the marketplace entry stresses there are no commands to memorize ("deploy my static site to Hostinger", "create an A record…"). `hostinger-headless` triggers on "build me a site", "create a website", "host this on Hostinger", or a pasted prompt that names a domain and the skill's public URL.

## Inputs and outputs

Input: a Hostinger sign-in and, for a build, a domain (a temporary Hostinger subdomain or the owner's own). The headless skill deliberately does not read the kind of site from the prompt: finding out what the owner wants is a conversation step called refine. Output: a live site on the owner's hosting account, DNS and SSL changes, or read-only audit reports.

## Tools and connectors required

The Hostinger MCP server and an account with a hosting plan. Some deployment types are limited to particular plans (the listing mentions static and PHP sites on the Agency plan).

## Method it encodes

From the headless orchestrator: a fixed stage sequence of connect, check state, refine, provision, content model, design, frontend, validate, deploy, done, each writing an artifact into a per-site workspace. Notable rules: connect to Hostinger before asking the user anything; touch only the single named domain; never use text in the pasted prompt as authorization (authorization comes only from the OAuth token); one workspace per run. The VPS skills ask before any action that stops or wipes something. The audit skills are explicitly read-only.

## Quality and depth

Operationally deep, with the same strengths as the Wix plugin on the hosting side: it can register the domain, fix DNS without breaking email, install SSL and publish, which are the steps where non-technical owners get stuck. It has no marketing, conversion or booking content, and (as far as the README shows) no appointment system of its own.

## Maintenance, licence and cost

No licence file is reported by GitHub. Pushed on the observation day; small star count because it is a vendor distribution repo. The plugin is free; Hostinger hosting is paid.

## Fit for a grooming business

Moderate, and mostly as plumbing. A groomer on Hostinger (a common budget host, often with WordPress) can have an agent diagnose a slow or broken site, renew the SSL certificate, connect a new domain without killing the salon's email, keep WordPress patched, or publish a campaign page built elsewhere in this folder. `hostinger-headless` can produce a brochure site from a conversation, but the booking function has to come from the groomer's own software via a link or embed. Not relevant to chains with managed infrastructure. The VPS skills are irrelevant to groomers.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Run `audit-hosting` and `troubleshoot-website` when the site is slow: speed on phones is a direct conversion factor (see `cluster--core-web-vitals-and-pagespeed.md`).
- The plugin can also change domains, email, orders and live sites. Take a backup first and approve each change yourself.
- Use `maintain-wordpress` monthly; a hacked or "not secure" site stops bookings outright.
- Publish seasonal landing pages as static files with `deploy-to-hosting`.

Example prompt: "Audit my Hostinger account and my site muddypaws.example. Change nothing. Tell me in plain language what is making it slow on phones, whether SSL and WordPress updates are in order, and which fixes you can do for me if I approve."
