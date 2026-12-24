---
title: storybrand-messaging (wondelai/skills)
domain: skills
type: content-and-copy
angle: wondelai--storybrand-messaging
skill_name: storybrand-messaging
publisher: wondelai
source_url: https://github.com/wondelai/skills/tree/main/storybrand-messaging
kind: skill-pack
runs_on: [claude-code, cursor, windsurf, codex, any-agent-skills-client]
requires: [none]
licence: MIT
cost: free
maintenance: "3.8k stars, last push 2026-12-24, skill v1.6.1 (observed 2026-12-24)"
verification: read-skill-text
jobs: [convert-leads, get-found]
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [coreyhaines31--copywriting.md, robpalmer99--direct-response-copy.md, comparison.md, ../../01-marketing/website-conversion-optimization/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# storybrand-messaging (wondelai/skills)

## What it is

One skill in [wondelai/skills](https://github.com/wondelai/skills), a pack that turns well-known business books into agent skills. This one applies Donald Miller's StoryBrand seven-part framework. It is a third-party summary of a published method, not a product of the StoryBrand company. The core file and all six reference files were read.

## What it does

Writes or repairs website copy, a one-line description of the business, or an elevator pitch so a visitor understands the offer immediately. It can also score existing messaging out of 10.

## Trigger conditions

"People don't understand what we do", "rewrite my homepage", "our copy is all about us", a one-liner, or a welcome email series.

## Inputs and outputs

Works from the business description or existing copy. Output is messaging organised by the seven elements, a one-liner, and, when asked for an audit, a score with the specific changes needed to reach 10. When not asked, the score is used only as an internal check.

## Tools and connectors required

None.

## Method it encodes

The customer is the hero; the business is the guide. Seven elements, each with a concept, why it works, application table and fill-in patterns:

1. **A character** who wants one specific thing.
2. **With a problem** at three levels: external (the tangible issue), internal (how it makes them feel) and philosophical (why it is unfair), with a named villain.
3. **Meets a guide** showing both empathy and authority; the origin story is never the centrepiece.
4. **Who gives a plan** of three or four steps.
5. **And calls them to action** with one obvious direct CTA, plus a softer transitional one.
6. **That helps them avoid failure**: name what is at stake.
7. **And ends in success**: paint the after state.

The reference files add:

- **One-liner:** problem first, one or two sentences, with home cleaning, landscaping and HVAC examples close to grooming.
- **Service-page layout:** who it is for, what is included, three steps, testimonials, prices, questions.
- **Emails:** five welcome messages over eight days, then three useful emails for each sales email. Deadlines are allowed only when genuine.
- **Sales calls and webinars:** written for selling to companies; skip.

## Quality and depth

Medium to deep (15 KB plus six reference files). Easy to follow, and one framework applied consistently, which is both the appeal and the limit.

It does have a proof rule: authority must be real, a missing count is left as a labelled gap, and sample figures are illustrative only. The weak spot is that some reference scripts still carry sample client counts and results with no reminder beside them, so repeat "use only my facts" in the prompt. The brand script also asks for measurable results you can promise; a groomer should not promise a coat or behaviour outcome. The villain and failure elements can tip into fear-selling.

## Maintenance, licence and cost

MIT, free, pushed on the day of review.

## Fit for a grooming business

High, and probably the most natural framework here for a local service; the skill's own first example is a dental practice. The mapping is direct:

- Hero: the owner who wants a comfortable, good-looking dog without stress.
- External problem: matting, shedding, overgrown nails. Internal: guilt, embarrassment, worry about how the dog will be treated. Philosophical: a dog should not have to be frightened to be clean.
- Guide: empathy ("we know drop-off is hard") plus authority (years, review count, certifications that exist).
- Plan: book online, drop off, pick up a happy dog, rebook before leaving.
- Direct CTA: book now. Transitional CTA: a brushing guide or a text-us-a-photo quote.
- Failure and success: skin problems and shave-downs versus a dog that enjoys the visit.

The internal problem is the valuable insight, since grooming copy usually lists services and never names the worry. [copy-editing](coreyhaines31--copy-editing.md) is a useful second check on proof.

Two email cautions. The win-back trigger of 60 days without activity is close to one normal grooming cycle, so start later and base it on missed bookings. The email templates also do not mention the postal address that [US commercial email needs](https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business).

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Rewrite the homepage top to bottom in the seven-part order; see [website conversion](../../01-marketing/website-conversion-optimization/_overview.md).
- Produce a one-liner for the Google Business Profile description, the voicemail greeting and the sign.
- Put the three-step plan on every service page to remove first-visit uncertainty.

Example prompt: "Score my salon's homepage (pasted) with the StoryBrand diagnostic, then rewrite it. The hero is a first-time doodle owner worried about matting and about how her dog will be handled. Use only this proof: 9 years, 212 Google reviews, Fear Free certified. Give me a one-liner under 25 words."
