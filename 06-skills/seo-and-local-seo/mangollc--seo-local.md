---
title: seo-local and /gbp-calendar (mangollc/claude-seo-skill, "seo-aeo-pro")
domain: skills
type: seo-and-local-seo
angle: mangollc--seo-local
skill_name: seo-local (with the gbp-calendar command)
publisher: mangollc (plugin name seo-aeo-pro; README sponsor PublishAnswers.com)
source_url: https://github.com/mangollc/claude-seo-skill
kind: claude-plugin
runs_on: [claude-code]
requires: [Firecrawl CLI (account needed); optional DataForSEO account; client config file with a gbp section]
licence: not stated (no licence detected by GitHub)
cost: free plugin; Firecrawl and optional DataForSEO usage billed by those vendors
maintenance: "48 stars, last push 2026-12-24 (observed 2026-12-24); plugin version 1.4.2"
verification: read-skill-text
jobs: [get-found, fill-the-book, reviews-and-referrals]
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [garrettjsmith--gbp-posts.md, cluster--n8n-gbp-post-templates.md, comparison.md, ../../03-pet-marketing/google-business-profile-local-seo/photos-and-posts.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# seo-local and /gbp-calendar (mangollc/claude-seo-skill)

## What it is

The local skill and its companion command in a small agency-oriented Claude Code plugin whose README describes it as a search-visibility toolkit for agencies, usable without SEO experience. The plugin has 14 skills and 18 slash commands and keeps one folder per client. I read the first 6.5 KB of `seo-local` (competitor research, post types, calendar rules, start of the NAP audit), the whole `gbp-calendar` command and the README's set-up section.

## What it does

Its centre of gravity is **Google Business Profile content**: a 30-day posting calendar of ready-to-publish posts. Around that it does competitor profile research, a NAP consistency audit, a citation audit, review-response templates and local keywords.

## Trigger conditions

"Google Business Profile", "GBP posts", "posting calendar", "NAP consistency", "citations", "review responses", "near me keywords". The command is `/gbp-calendar [client-name]`.

## Inputs and outputs

Requires a client config with a `gbp` section (business name, services) and client-level `service_areas`, created through `/new-client`. Outputs are files under `.seo/clients/{client}/local/`: a `calendar-{month}-{year}.json`, one markdown file per post, `nap-audit.json`, `citations.json`, `competitor-gbp-analysis.json`, `review-templates.md`.

## Tools and connectors required

Firecrawl is used for local SERP discovery and reading public pages; DataForSEO is optional for metrics. It publishes nothing: the command ends with the calendar staying in draft.

## Method it encodes

- **Research before writing:** search the service-plus-city results, then inspect competitors' actual public posts or an authorized export; search hits only identify candidates. Note post types, frequency, calls to action, photo styles.
- **Five post types:** what's new, offer (with terms and expiry), event, service highlight, educational tip.
- **Calendar rules:** 12–16 posts a month on a Monday / Wednesday / Friday rhythm; never the same type twice running; rotate through every service in the config; rotate service areas; tie to season, holidays and weather; include service-plus-city phrasing naturally; a specific photo suggestion per post.
- **Each post record:** date, type, title, 150–250 word body, CTA text and URL, photo suggestion, target keyword, service, service area.
- **Guardrails:** resolve required business facts before drafting; verify events and offers before referencing them; check the platform's current character limit and count the finished draft; no hashtags; use reviews only from an observed or authorized source.
- **NAP audit:** check a dozen directories; treat normal formatting differences as acceptable; document intended tracking numbers rather than flagging them.

## Quality and depth

Medium depth, strong on output discipline — structured JSON, provenance labels, draft-only. It is the most production-ready GBP post generator among the skills reviewed, and more careful about evidence than the garrettjsmith posts skill. Three to four posts a week is more than other skills recommend and more than most owners can photograph. The directory list leans home services (Angi, Thumbtack, HomeAdvisor). No licence file was detected, which matters for anyone redistributing it.

## Maintenance, licence and cost

Pushed the day of review; small audience (48 stars); licence not stated. Free apart from Firecrawl and optional DataForSEO.

## Fit for a grooming business

Strong for the posting job, with two caveats: it is Claude Code-only and built around an agency's client folders, and it needs a Firecrawl login. A salon owner with a technical helper, or a freelancer serving several groomers, gets a month of posts in one command. The rotate-services and rotate-areas rules suit a groomer with six to ten services and a mobile route. The owner must feed it real offers, real events and real photos.

## How a groomer makes money with this

- Before installing, have someone technical read the plugin's instructions and any scripts, and keep to that version.
- Generate next month's calendar on the 25th, cut it to eight posts, and assign each a photo to take during normal appointments. Get the pet owner's written permission before posting it.
- Make the offer posts carry the slow-day promotion and the add-on of the month (teeth brushing, de-shed, paw balm) so posts sell upsells, not only first visits.
- Point every CTA at the booking page with a UTM tag and count bookings from posts monthly.
- Reuse the same drafts on Facebook, Instagram and Nextdoor.

Example prompt: "/gbp-calendar happy-paws — plan January. Services in the config: full groom, bath & brush, nail trim, de-shed, puppy intro, cat groom. Slow days are Tue/Wed. Real offers I can honour: $10 off de-shed in January; free nail grind with any full groom booked on a Tuesday. Give me 8 posts, not 16."
