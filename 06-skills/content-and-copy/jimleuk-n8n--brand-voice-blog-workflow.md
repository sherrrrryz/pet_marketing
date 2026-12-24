---
title: "Automate blog creation in brand voice with AI" (n8n template by Jimleuk)
domain: skills
type: content-and-copy
angle: jimleuk-n8n--brand-voice-blog-workflow
skill_name: Automate blog creation in brand voice with AI (n8n workflow 2648)
publisher: Jimleuk (n8n community template)
source_url: https://n8n.io/workflows/2648-automate-blog-creation-in-brand-voice-with-ai
kind: agent-template
runs_on: [n8n]
requires: [n8n instance, OpenAI API key (or another LLM), WordPress credentials]
licence: not stated
cost: template free; needs n8n (self-hosted or paid cloud) and pay-per-use LLM API
maintenance: "listing shows last updated about 10 months before 2026-12-24; no view count shown"
verification: listing-only
jobs: [get-found]
grooming_fit: 2
applies_to: [salon, multi-location]
revenue_lever: acquisition
related: [cluster--alirezarezvani-content-skills.md, tribe-ai--brand-voice.md, cluster--custom-gpts-copywriting.md, comparison.md, ../../04-ai/_taxonomy.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# "Automate blog creation in brand voice with AI" (n8n template)

## What it is

A free community workflow template on n8n's template library, by the creator listed as Jimleuk ([n8n.io/workflows/2648](https://n8n.io/workflows/2648-automate-blog-creation-in-brand-voice-with-ai)). It is included as the non-Claude equivalent of a "draft in my voice" skill: a fixed automation instead of an instruction file. Only the listing page was read; the workflow JSON was not opened, so node-level detail below is as the listing describes it.

## What it does

Reads a business's recent published articles, has a language model describe their structure, style and brand voice, then writes a new article to those guidelines and saves it as a draft in WordPress for a person to review.

## Trigger conditions

Not a conversational skill. It runs when the workflow is executed in n8n (manually or on whatever trigger the owner adds).

## Inputs and outputs

Input: a source of existing long-form content (the template ships pointed at n8n's own blog and expects the user to change it) and a topic instruction set inside the workflow. Output: a WordPress draft post.

## Tools and connectors required

An n8n instance, an OpenAI credential (the listing suggests other models can be substituted) and WordPress credentials. The listing shows HTTP Request, Merge and Edit Fields nodes plus eleven more that are not itemised on the page, and its description mentions an HTML extraction step and several LLM steps. There is no degraded mode: without the credentials it does not run.

## Method it encodes

As described on the listing:

1. Fetch the five most recent articles.
2. Extract the article bodies and convert them to markdown.
3. One model call analyses structure and writing style.
4. A second identifies brand-voice characteristics.
5. A final call writes a new article using both sets of guidelines.
6. Save as a draft for human editing.

Two pieces of advice on the page are worth keeping: run the voice extraction once and cache it instead of repeating it on every run, and learn the voice from content in the same format as the intended output (blog posts for blog posts, not social captions).

## Quality and depth

Shallow as a writing method: it has voice imitation and nothing else. No keyword or local research, no fact-checking, no claim rules, no AI-tell pass, no SEO checklist. Its value is the plumbing (scrape, analyse, generate, post) and the human-review stop at the end. Compared with the skills in this folder it trades judgment for repeatability.

## Maintenance, licence and cost

The listing is free to use and shows an update roughly ten months before this review; no licence is stated on the page. Running costs are the n8n plan or hosting plus model usage per article. Other n8n blog templates were surfaced by search (keyword-to-WordPress pipelines with SERP research and SEO scoring) but were not opened, so they are not catalogued.

## Fit for a grooming business

Weak for most groomers. It assumes three things a typical salon lacks: a WordPress site (many small salons use a hosted site builder or their booking platform's page instead; unsourced estimate), five existing articles to learn from, and someone to run n8n. Automated article generation without local facts also produces exactly the generic pet-care posts that do not help a local business rank or convert, and unreviewed pet-health statements are a liability.

It becomes reasonable for a multi-location operator or a marketing freelancer serving several salons, with changes: point the voice step at the owner's real writing (review replies and the About page work if there are no posts), replace the fixed topic with a short brief containing the town, service and a real client question, and keep the draft-only ending. A groomer already using Claude gets the same result with less setup from a voice guide plus a drafting skill.

## How a groomer makes money with this

- Before importing it, have someone technical read every step of the workflow file, which was not opened here. Give it a WordPress login that can only save drafts.
- For a chain: a monthly draft per location in a consistent voice, queued for a manager to localise and approve, keeps location pages fresh at low labour cost.
- Take the idea, not the template: capture the owner's voice once, store it, reuse it.

Example brief to set as the topic instruction: "Write a 600-word post for our [town] salon answering 'Do short-haired dogs need professional grooming?' Mention our 15-minute walk-in nail trims and link to the booking page. Do not state medical facts; say when to ask a vet."
