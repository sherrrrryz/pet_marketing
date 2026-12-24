---
title: popups (coreyhaines31/marketingskills)
domain: skills
type: cro-and-landing-pages
angle: coreyhaines31--popups
skill_name: popups
publisher: Corey Haines (coreyhaines31/marketingskills)
source_url: https://github.com/coreyhaines31/marketingskills/tree/main/skills/popups
kind: skill-pack
runs_on: [claude-code, claude-ai, cowork, codex, cursor, gemini-cli]
requires: [none]
licence: MIT
cost: free
maintenance: "68.2k stars, last push 2026-12-22 (observed 2026-12-24); skill metadata version 2.0.4"
verification: read-skill-text
jobs: [convert-leads, fill-the-book]
grooming_fit: 3
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [comparison.md, coreyhaines31--cro.md, cluster--alirezarezvani-cro-suite.md, ../../01-marketing/website-conversion-optimization/_overview.md, ../../01-marketing/booking-funnel/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# popups (coreyhaines31/marketingskills)

## What it is

The popup, modal, slide-in, sticky-bar and banner skill in Corey Haines's `marketingskills` pack ([source](https://github.com/coreyhaines31/marketingskills/tree/main/skills/popups)). A single `SKILL.md` (about 11.5k characters) with an evals file; no references or scripts. Runs anywhere Agent Skills run.

## What it does

Designs or reviews an on-site interruption: which type, when it fires, what it offers, what it says, how often it shows, to whom, and how to measure it. It also answers the prior question of whether a popup will help or annoy.

## Trigger conditions

Loads when the user wants to create or improve popups, modals, slide-ins, sticky bars or banners, or asks whether one will help and when to show it (exit intent, email capture, scroll or time triggers, announcements). Forms and pages outside popups go to `cro`.

## Inputs and outputs

Inputs: the popup's purpose (email capture, lead magnet, discount, announcement, exit save, feedback), current performance and triggers, traffic sources, new vs returning mix, and the pages it shows on. Output: a popup specification in prose: type, trigger, audience and page rules, frequency cap, headline, subhead, button and decline copy, plus metrics to track.

## Tools and connectors required

None. The owner implements the result in whatever the site builder or a popup tool offers.

## Method it encodes

Three principles: timing, obvious value, respect for the visitor. Specific positions:

- Time triggers at five seconds are discouraged; 30 to 60 seconds or 25 to 50 percent scroll are the suggested defaults. Click-triggered popups are rated as having no annoyance cost.
- Exit intent does not exist on phones; the skill tells the agent to use alternatives there and to prefer bottom slide-ups over full-screen overlays.
- Frequency: at most once per session, remember dismissals, wait 7 to 30 days, exclude people who already converted and exclude the checkout or conversion flow itself.
- Decline links must be polite; guilt-trip wording is ruled out.
- Compliance and accessibility are in scope: consent language, keyboard and focus handling, and Google's intrusive-interstitial rule on mobile.
- Sticky bars and announcement banners are treated as first-class formats with their own rules (single message, dismissable, time-limited).

## Quality and depth

Medium. Clear rules and sensible defaults, but list-style, with no worked example and no data. The audience assumed is a content or e-commerce site collecting emails.

## Maintenance, licence and cost

MIT, free; same repository signals as the rest of the pack.

## Fit for a grooming business

Partly useful. The email-capture popup that the skill is built around is rarely the right move on a groomer's site: the visitor wants an appointment, and an overlay between them and the Book button costs bookings. What transfers:

- **Sticky mobile bar** with "Book" and "Call" (the skill's banner and slide-in rules apply: one message, does not cover content, large tap targets).
- **Announcement banner** for a time-limited fact: holiday hours, "new clients: next opening Thursday", price-change notice.
- **Click-triggered modal** for the booking widget or a new-client intake form.
- **Waitlist capture** when the book is full, which is the one case where collecting a phone number in a popup is worth an interruption.

The "exclude the conversion flow" rule matters: never fire anything on the booking page. Suits all four business types; mobile groomers benefit most from a service-area check banner.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Replace any timed newsletter popup with a sticky two-button bar on phones.
- When fully booked, switch the banner to a waitlist offer. Beside the phone field, put an unticked box agreeing to texts about openings, with "Reply STOP to opt out". Text only people who ticked it. Then feed those sign-ups into gap-filling (see `../../01-marketing/booking-funnel/waitlist-and-gap-filling.md`).
- Use a banner for slow-week offers and remove it when the week fills.

Example prompt: "Use the popups skill. I run a two-groomer salon and I am booked three weeks out. Design a non-intrusive mobile sticky bar and a waitlist slide-in that collects name, phone, dog breed and an unticked box agreeing to texts about openings (reply STOP to opt out), never shows on the booking page, and shows at most once a week. Write the copy."
