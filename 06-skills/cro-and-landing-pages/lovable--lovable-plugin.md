---
title: Lovable plugin (MCP server, build command, launch skill) and Lovable booking templates
domain: skills
type: cro-and-landing-pages
angle: lovable--lovable-plugin
skill_name: lovable (plugin); commands build, iterate, db; skills launch, know-my-business and 11 others; Lovable template gallery
publisher: Lovable
source_url: https://github.com/lovablelabs/mcp
kind: claude-plugin
runs_on: [claude-code, claude-ai, cowork, any-mcp-client]
requires: [Lovable account (OAuth to mcp.lovable.dev), Lovable credits]
licence: Apache-2.0
cost: free plugin; builds spend Lovable credits (about 2 for a static page, 7 to 11 for an app with database and sign-in, per the build command)
maintenance: "16 stars, last push 2026-11-16 (observed 2026-12-24)"
verification: read-skill-text-partial
unread: "no record of reading its two reference files"
jobs: [convert-leads]
grooming_fit: 3
applies_to: [salon, mobile, home-based]
revenue_lever: acquisition
related: [comparison.md, wix--wix-plugin.md, hostinger--hostinger-plugin.md, anthropic--frontend-design.md, cluster--developer-platform-plugins.md, ../../01-marketing/website-conversion-optimization/website-platforms.md, ../../01-marketing/booking-funnel/online-booking-ux.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Lovable plugin and booking templates

## What it is

Lovable is a prompt-to-app builder that hosts what it builds. Its official plugin ([source](https://github.com/lovablelabs/mcp)) bundles the remote Lovable MCP server with thirteen skills and three commands for Claude, Claude Code and Cowork. Read: README, MCP config, the `build` command, and the frontmatter of `launch`, `first-customers` and `know-my-business`. Separately, two pages of Lovable's own template gallery were opened as the nearest thing to a ready-made local-booking site: a [pet-sitter booking platform template](https://lovable.dev/templates/websites/services/pet-sitter-booking-platform-template) and a [barbershop booking template](https://lovable.dev/templates/websites/local-business/trimsync-premium-barbershop-booking-template). The templates are listing-only: their code was not inspected.

## What it does

- `/build <description>`: creates a Lovable project from a prompt, follows the build, reports cost, returns editor and preview URLs, and asks before publishing.
- `/iterate`, `/db`: change an existing app; inspect its database.
- `launch`: builds and publishes a launch page plus a dated changelog entry, then drafts three posts pointing at it.
- `know-my-business`: writes a short business profile into the workspace so other skills stop re-asking.
- Other skills are startup-flavoured (CRM of lookalike companies, interview and hiring trackers, workspace security review, querying an app's data).

## Trigger conditions

Requests to build, change or publish an app or page on Lovable; "we're launching", "launch page", or a named launch date for `launch`; first use of the plugin for `know-my-business`.

## Inputs and outputs

Input: a description and a signed-in Lovable workspace. Output: a hosted project with a URL. The templates are used by pressing "Use template" / remix in Lovable and then editing in its visual editor.

## Tools and connectors required

The Lovable MCP server and credits. No local tooling.

## Method it encodes

The plugin's distinguishing feature is caution about money and exposure. Every skill reads the business profile first, asks before spending credits, reports what each call cost, stops before publishing, and claims only what a tool result shows. The build command spells out a risk most owners would never spot: by default anyone can create an account and every signed-in user can read, change and delete every row, so for any app with sign-in the agent must request row-level security and then read the actual database policies back before describing who can see what. It also says a deploy call's "pending" result does not prove the new version is live: open the URL and check.

## Quality and depth

The plugin is carefully written and tested against the live server according to its README. It is aimed at startup founders. The templates are attractive but partial by their own description: the pet-sitter template has a four-step booking wizard (service, date and time, pet details, review), a client dashboard and a login page described as ready for authentication set-up, with payment and the contact form left to be connected; the barbershop template has a six-step flow, a sticky mobile "Book Appointment" bar and an embedded map, and its page does not say that bookings are stored anywhere.

## Maintenance, licence and cost

Apache-2.0. Last pushed 2026-11-16. Credits are the cost driver; Lovable plan prices were not checked.

## Fit for a grooming business

Moderate, with a clear warning. A static landing or campaign page costs about two credits and is a reasonable use. A custom booking app is a trap for a groomer: it must store client phone numbers and pet records securely, prevent double-booking, send reminders, take deposits and keep working on a Saturday morning. Established grooming software already does this; a remixed template does not, and the security default described above is a real liability for client data. The templates are best used as **layout references** for what a phone-first local booking page looks like (sticky book bar, service cards with price and duration, map), with the Book button pointed at the groomer's real booking system.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Build a one-page site or seasonal offer page, link its button to your existing booking URL, publish, and use it as the destination for ads and Google Business Profile posts.
- Borrow the barbershop template's mobile pattern for your own site in any builder.
- Do not collect client data in a self-built app unless someone qualified has checked its access rules.

Example prompt: "/lovable:build A static one-page site for a mobile dog groomer serving north Austin: hero with a van photo, three service cards with price and duration, service-area list, six reviews, and a sticky bar on phones with Book (links to my booking URL) and Call (tel: link). No database, no sign-in. Tell me the credit cost before you start and ask before publishing."
