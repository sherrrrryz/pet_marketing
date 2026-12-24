---
title: Wix plugin and skills (wix-manage, wix-headless-kit, Wix MCP)
domain: skills
type: cro-and-landing-pages
angle: wix--wix-plugin
skill_name: wix (plugin); key skills wix-manage, wix-headless-kit, wix-headless-templates, wix-harmony-editor
publisher: Wix
source_url: https://github.com/wix/skills
kind: claude-plugin
runs_on: [claude-code, codex, cursor, gemini-cli, any-mcp-client]
requires: [Wix account (OAuth sign-in to the Wix MCP server at mcp.wix.com), "Wix CLI / Node for headless builds"]
licence: MIT
cost: free plugin; needs a Wix site (Wix plan pricing not checked)
maintenance: "43 stars (read-only mirror of a private repo), last push 2026-12-24 (observed 2026-12-24); plugin version 1.44.0; README labels it experimental"
verification: read-skill-text-partial
unread: "most of the plugin: over 200 reference files and its scripts"
jobs: [convert-leads, get-found, reviews-and-referrals, report-results]
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [comparison.md, automattic--build-with-wordpress.md, hostinger--hostinger-plugin.md, lovable--lovable-plugin.md, cluster--core-web-vitals-and-pagespeed.md, ../../01-marketing/website-conversion-optimization/website-platforms.md, ../../01-marketing/booking-funnel/online-booking-ux.md, ../../01-marketing/booking-funnel/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Wix plugin and skills

## What it is

Wix's official agent plugin, listed in the Claude Code marketplace as `wix` and published at [wix/skills](https://github.com/wix/skills). It bundles the remote Wix MCP server (`https://mcp.wix.com/mcp`, sign-in on first use) with a large set of skills. Read: the plugin manifest, README opening, `wix-manage` (index of a 94k-character file plus four recipe files), `wix-headless-kit` opening, `wix-headless-templates`, `wix-headless-cold-start`, and the `wix-harmony-editor` opening. The replatforming and app-development skills were seen in the listing only.

## What it does

- **Run an existing Wix site by chat** (`wix-manage`): REST "recipes" for Bookings (create and update services, staff, policies, availability diagnosis, external calendar sync, payment links for bookings), Forms, Contacts, CMS, Blog, Domains, SEO tags and redirects, Search Console, Google Business Profile (connect, manage locations, reply to reviews, add photos), Google Ads, social posts, analytics, an accessibility scan, and a site-speed / Core Web Vitals report from real-visitor data.
- **Build a new site** (`wix-headless-kit` + `wix-headless-templates`): pages as code in any web technology with Wix as the backend, using shipped, pre-verified code per business solution. Bookings is one of fourteen solutions (alongside store, forms, members, pricing plans, FAQ and others).
- **Publish plain HTML** as a live Wix site, with or without an account; an unclaimed site lasts one hour unless the user claims it.
- **Edit in the Wix Harmony editor** through a local browser session (`wix-harmony-editor`).
- **Migrate** from WordPress, Shopify and others (`wix-replatform`).

## Trigger conditions

The manifest keywords include "booking website", "service business website", "appointments", "contact form", "landing page" and "custom domain", so any request to build, publish or manage such a site can load it. `wix-manage` is for configuring an existing site's business data; `wix-headless-kit` for a new site or putting the user's own pages online.

## Inputs and outputs

Input: a plain request ("a 60-minute consultation for $75" is the recipe's own style of example) and a signed-in Wix account. Output: real changes on the site (services, forms, domains, published pages) plus dashboard links, or read-only reports.

## Tools and connectors required

The Wix MCP server or a Wix API key for management; the Wix CLI and Node for headless builds; a local Chrome for the Harmony editor skill. Without an account only the one-hour anonymous publish works.

## Method it encodes

- Never guess a Wix API or dashboard URL: open the matching recipe first.
- Shipped code is the implementation; the agent's job narrows to brand, layout, copy and wiring.
- Publishing and public-facing changes need explicit owner approval; the Harmony skill says never publish unless asked, and the Google bookings plan gives each public reply, photo or campaign its own yes.
- The "Google Bookings Plan" recipe is a small growth playbook for a bookings business that can already be booked from its Google listing: reply to Google reviews, send a review-request email after each session, add photos of the owner's work to the profile, run a local Google ad. It states plainly that no public API can turn on or verify the Google booking channel.

## Quality and depth

Very deep and operational; the only item in this folder that can actually create a bookable service, connect a domain and read real-visitor speed data in one place. Caveats: labelled experimental, a mirror of a private repo, written as developer recipes, and enormous (context cost).

## Maintenance, licence and cost

MIT, free, pushed on the observation day. Useful only with a Wix site; Wix's own plan pricing was not checked.

## Fit for a grooming business

The strongest fit of the site-builder plugins, but only for groomers on Wix or willing to move there. Wix Bookings is a generic appointment system (services, staff, classes, courses); nothing in the recipes read covers pet records, breed- or coat-based pricing or vaccination tracking, so a salon already running grooming software should keep that as the booking engine and use Wix only for the pages. Home-based and mobile solo groomers with no dedicated software are the best match.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Ask the agent to create each service with duration and price, set a cancellation policy, and sync the calendar, then test the booking flow on a phone.
- Pull the Core Web Vitals report for mobile and fix the slowest page.
- Use the Google Business Profile recipes to draft review replies and upload fresh groom photos monthly, approving each one. Use only photos whose owners gave written permission, and call your insurer before answering a review about an injury.

Example prompt: "On my Wix site, create three Bookings services: Small dog full groom (90 min, $75), Large dog full groom (150 min, $110), Nail trim (15 min, $20). Add a 24-hour cancellation policy. Show me each change before you make it, and do not publish anything without asking."
