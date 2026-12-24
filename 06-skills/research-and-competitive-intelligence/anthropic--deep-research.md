---
title: deep-research (Anthropic built-in skill)
domain: skills
type: research-and-competitive-intelligence
angle: anthropic--deep-research
skill_name: deep-research
publisher: Anthropic (built-in skills bundle)
source_url: local install — `.../skills-plugin/.../skills/deep-research/SKILL.md` (path in ../_agent-brief.md)
kind: claude-skill
runs_on: [claude-code, cowork]
requires: [a subagent-spawning tool, web search and fetch]
licence: not stated
cost: free with the Claude app (uses plan usage; several subagents per run)
maintenance: "installed built-in; no version in frontmatter (observed 2026-12-24)"
verification: read-skill-text
jobs: [get-found, raise-prices-and-upsell, report-results]
grooming_fit: 3
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [cluster--search-api-connectors.md, firecrawl--firecrawl-plugin.md, comparison.md, ../../03-pet-marketing/_taxonomy.md]
sourcing: mixed
last_updated: 2026-12-24
---

# deep-research (Anthropic built-in skill)

## What it is

A built-in Anthropic skill shipped with the desktop app: a 13 KB coordinator file plus two reference files, one for researcher subagents (4 KB) and one for the report writer (6 KB). I read it from the local install; I did not find a public repository URL for this exact text, so the source is the local path.

## What it does

Turns one broad question into a cited narrative report by splitting the work: a coordinator decomposes the question, several researcher subagents search and read in parallel and write notes to disk, and one writer subagent turns the notes into a report.

## Trigger conditions

When a request needs both multi-source research (comparing options, markets, trends, literature) and a synthesized report. The description restricts it to environments that can spawn subagents; otherwise the agent should research directly.

## Inputs and outputs

Input: the question, and clarifying answers only when a term, place or entity is ambiguous. Output: `research_notes/<title>/` with one notes file per subtopic and `reports/<title>.md`, plus a three-to-five-sentence summary in chat. The report format is a short title, a bottom-line-up-front paragraph, three to five sections whose headers state findings, dense prose with inline source links, and a brief conclusion.

## Tools and connectors required

An Agent/Task tool, web search and web fetch, and file write access. Without subagents the skill tells the agent not to use it.

## Method it encodes

- **Decomposition table:** one researcher for a single fact, three for a focused topic, four for a comparison across criteria, five for separate entities or regions, more for large enumerable sets. Subtopics must not overlap and must cover the question.
- **Strict coordinator role:** it never researches or writes itself, to keep its context clean.
- **Researcher loop:** find gaps, search with short queries, fetch full pages instead of trusting snippets, repeat; about ten tool calls, no more than fifteen.
- **Source evaluation:** separate confirmed fact from speculation, prefer primary sources over aggregators, flag conflicts explicitly, and write "no reliable source found" as a gap instead of filling it.
- **Notes format:** per key question a takeaway, cited findings (every fact with a URL), inferences, and gaps. Uncited claims must be moved to gaps.
- **At most one extra research round**, stated emphatically, to avoid timeouts.
- **Follow-up handling:** new research on the same topic builds on earlier notes in a separately named folder.

## Quality and depth

Deep and tightly engineered as an orchestration pattern, with the strongest anti-fabrication rules of the installed skills. It has no domain content at all: no competitor template, no local-business source list. Its tool budget per researcher is small, so it surveys a topic well but will not exhaustively read 300 reviews.

## Maintenance, licence and cost

Ships with the Claude app. No licence stated in the file. A run spends several subagents' worth of usage.

## Fit for a grooming business

Good for market-level questions with public written sources: "What do US mobile groomers charge per visit by region?", "What are the licensing and zoning rules for home-based grooming in my state?", "How do Scenthound and Woof Gang structure memberships?" (the kind of material planned under competitor-teardowns in [03-pet-marketing](../../03-pet-marketing/_taxonomy.md)). Weak for a street-level teardown: generic web search does not reliably return a competitor's Google review text, GBP categories or live booking availability, and the skill has no notion of a map radius. Use it for the "what is normal in the industry" half and a data connector for the "what are my five neighbours doing" half. Location choice is a reasonable use if the owner names two or three candidate areas and asks for demographics, rents and competitor counts, each as its own subtopic.

## How a groomer makes money with this

- Before a price increase, commission a cited report on regional price ranges and how other salons announced increases, then set the new price with evidence.
- Before signing a lease or adding a mobile route, compare candidate ZIP codes on household income, dog-ownership proxies and number of groomers.
- Check every number in the report against its link before acting; the format makes that quick.

Example prompt: *"Research and write a report: for [city, state], compare [neighborhood A], [neighborhood B] and [suburb C] as locations for a second grooming salon — household income, housing type, existing groomers and their Google ratings, typical retail rents, and any local licensing or zoning rules for pet services. Cite everything and list what you could not find."*
