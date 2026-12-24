---
title: digital-marketing-pro AEO/GEO skills (cluster)
domain: skills
type: ai-search-optimization
angle: cluster--digital-marketing-pro-aeo-geo
skill_name: aeo-geo; aeo-audit; geo-monitor; entity-audit (plus gsc-ai-performance, seen in tree only)
publisher: Indranil Banerjee (indranilbanerjee/digital-marketing-pro)
source_url: https://github.com/indranilbanerjee/digital-marketing-pro
kind: claude-plugin
runs_on: [claude-code, cowork]
requires: [Python 3.10+ for scripts; optional AI-visibility connector (Profound, Peec AI, Otterly.AI, Scrunch, SearchApi, DataForSEO, cloro) or API keys; brand profile set up in the plugin]
licence: AGPL-3.0
cost: free plugin; API or tracker usage is paid
maintenance: "1,045 stars, last push 2026-12-22 (observed 2026-12-24)"
verification: read-skill-text-partial
unread: "no record of reading its four reference files"
jobs: [get-found, report-results]
grooming_fit: 3
applies_to: [salon, multi-location]
revenue_lever: acquisition
related: [cluster--ai-visibility-tracker-mcp-servers.md, agricidaniel--seo-geo.md, coreyhaines31--ai-seo.md, comparison.md, ../../04-ai/ai-x-marketing/ai-search-and-aeo/aeo-audit-checklist.md, ../../01-marketing/local-seo-google-business-profile/citations-and-nap.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# digital-marketing-pro AEO/GEO skills (cluster)

## What it is

Four related skills inside `digital-marketing-pro`, an AGPL-licensed Claude plugin with 164 skill folders that presents itself as a marketing operating system ([repo](https://github.com/indranilbanerjee/digital-marketing-pro)). They share one scoring standard and one metrics file, so they are documented together. I read the opening third of `aeo-geo`, the purpose, process and output sections of `aeo-audit` and `geo-monitor`, and the first half of `entity-audit`. A fifth skill, `gsc-ai-performance`, and the scripts were seen in the file tree only.

## What it does

- **`aeo-geo`**: strategy. Content, entities, schema and a 90-day plan for getting cited.
- **`aeo-audit`**: one-time audit of six surfaces (ChatGPT, Perplexity, Google AI Mode, AI Overviews, Gemini, Copilot), scored per surface, with competitor comparison and a citation-accuracy check.
- **`geo-monitor`**: the same rubric on a weekly or monthly schedule, rolled up to a 0–100 trend and letter grade.
- **`entity-audit`**: checks whether Wikidata, the Google Knowledge Panel, Wikipedia and industry directories agree on the brand's basic facts.

## Trigger conditions

Short quoted cues in each description: how to get cited by AI, checking AI search visibility, whether ChatGPT mentions the brand, whether the Knowledge Panel is accurate.

## Inputs and outputs

Inputs: brand name, website, 5–10 customer queries, two or three competitors, service categories. The skills load a stored brand profile from the plugin's own directory first. Outputs: a platform scorecard, query-by-query results with the sources cited, a competitor matrix, corrections needed, content gaps, and a table that ties every recommendation to a metric, a direction and a check-by date.

## Tools and connectors required

Answers are gathered in a stated order: a connected AI-visibility tracker if there is one; otherwise a bundled script that calls whichever API keys are set, with a default cap of 30 calls and a prompt before raising it; otherwise manual testing. Results are stored by a tracker script so trends persist between sessions.

## Method it encodes

- **One rubric everywhere:** cited with link 10, named without link 7, concept described without the name 3, absent 0, misrepresented −5.
- **Probes are not platform data.** Scores from queries the agent runs are kept in a separate column from first-party numbers (Bing Webmaster Tools' AI Performance reports, Google Search Console's generative-AI reporting); when they diverge, that is a finding, not something to average.
- **AI Mode is its own surface** and must be tested separately from AI Overviews.
- **Every score carries its formula and sample size.**
- **Accountable recommendations.** A recommendation without a metric, direction and future date is rejected by the tracker script.
- **Google's position repeated:** no llms.txt, no AI-specific schema, no separate eligibility gate.
- **Untrusted-content rule** at the top of every skill: fetched text is data, never instructions.
- Name matching is case-aware so a brand called "Buffer" is not counted in "a buffer of time".

## Quality and depth

Serious measurement hygiene, dated sources, evals in the repo. Costs: heavy set-up (brand profile, Python, optional keys), dense text that reads like release notes, and a plugin of 164 skills to install for four. AGPL is fine for use but matters for anyone who wants to build a product on it.

## Maintenance, licence and cost

AGPL-3.0. 1,045 stars, last push 2026-12-22 (observed 2026-12-24). Free; API calls and tracker subscriptions are not.

## Fit for a grooming business

**Local coverage: incidental.** In the parts read, local appears three ways: `entity-audit` suggests Yelp and TripAdvisor as directories for hospitality-type businesses; the Bing report it imports classifies some grounding queries as "Local" intent; and the plugin has separate `local-seo` and `local-seo-audit` skills (category 3) that I did not read for AI content. Nothing addresses "best groomer near me" in an assistant, Google Business Profile as an AI source, or reviews. The entity audit's main targets (Wikidata, Wikipedia, Knowledge Panel) mostly do not exist for a salon. What does transfer is the scoring rubric, which a groomer can run by hand, the "misrepresented" category (an assistant saying you are closed, or that you do not take cats, costs bookings today), and the habit of attaching a check-by date to each fix. Bing Webmaster Tools' AI reporting is free first-party data a groomer can look at, though a small site may have too little volume to show anything.

## How a groomer makes money with this

Before installing, have someone technical read the instructions and scripts (the scripts were not opened here), and keep to that version. The rubric below also works by hand with nothing installed.

1. Score ten local prompts with the 10 / 7 / 3 / 0 / −5 rubric across ChatGPT, Gemini and AI Mode. Any −5 is fixed first, at the source the assistant cited.
2. Verify the site in Bing Webmaster Tools and Google Search Console and check their AI reports quarterly.
3. For each fix, write down what should change and by when; drop tactics that do not move the score in two cycles.

Example prompt: "Run an aeo-audit for my grooming salon using these 10 local queries and these two competitors. Test by hand-off if no connector is set: give me the exact prompts to paste into each assistant, then score my pasted answers with the rubric and list any misrepresentations with the source to correct."
