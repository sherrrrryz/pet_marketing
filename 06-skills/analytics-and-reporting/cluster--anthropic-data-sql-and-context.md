---
title: sql-queries, write-query, data-context-extractor (Anthropic data plugin cluster)
domain: skills
type: analytics-and-reporting
angle: cluster--anthropic-data-sql-and-context
skill_name: sql-queries, write-query, data-context-extractor
publisher: Anthropic
source_url: https://github.com/anthropics/knowledge-work-plugins
kind: claude-skill
runs_on: [claude-code, cowork, claude-ai]
requires: [a SQL database or data warehouse to be useful]
licence: Apache-2.0
cost: free
maintenance: "installed data plugin v1.1.1; parent repo 38.6k stars, last push 2026-12-18 (observed 2026-12-24)"
verification: read-skill-text-partial
unread: "the two SQL skills beyond their descriptions and outlines, plus the reference files"
jobs: [report-results]
grooming_fit: 2
applies_to: [multi-location]
revenue_lever: other
related: [comparison.md, anthropic-data--analyze.md, anthropic--xlsx.md, ../../01-marketing/customer-lifetime-value-unit-economics/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# sql-queries, write-query, data-context-extractor (Anthropic data plugin cluster)

## What it is

The three warehouse-facing skills in Anthropic's `data` plugin (installed v1.1.1; [anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins)). `write-query` (about 720 words) is the command that turns a plain-language need into SQL; `sql-queries` (about 1,370 words) is its dialect reference; `data-context-extractor` (about 1,050 words plus four reference files and a packaging script) builds a company-specific data skill by interviewing the people who know the data. Verification note: the two SQL skills were read at description and section-outline level; the extractor's interview section was read in full.

## What it does

- **write-query**: works out the dialect, discovers the schema if a warehouse is connected, writes a readable query with common table expressions, explains it and offers to run it.
- **sql-queries**: syntax and performance notes for PostgreSQL, Snowflake, BigQuery, Redshift and Databricks, and reusable patterns: window functions, cohort retention, funnel analysis, de-duplication, plus an error-debugging section.
- **data-context-extractor**: in bootstrap mode it inspects the schema, asks a fixed set of questions and generates a new skill with reference files for tables, metrics and entities; in iteration mode it adds a domain to an existing one.

## Trigger conditions

`/write-query`, any request to write, optimize or translate SQL, and phrases like "create a data context skill" or "add context about our metrics" for the extractor.

## Inputs and outputs

Input: a question and a database, or analysts willing to answer questions. Output: SQL text; or a packaged skill folder documenting the organisation's tables and metric definitions.

## Tools and connectors required

A SQL database. The plugin pre-configures BigQuery and others. Without one, `write-query` can only hand the user a query to run elsewhere, which presumes the user has somewhere to run it.

## Method it encodes

The SQL skills are conventional: readable queries, filter early, name the dialect, use the cohort and funnel templates rather than improvising.

The extractor is the interesting one. Its interview has five fixed topics: what "customer" actually means and whether there are several kinds; which identifier is primary and whether one entity has several IDs; the two or three most-asked metrics and their exact formulas and time conventions; what must always be filtered out (test records, internal accounts); and the mistakes newcomers make with the data. The answers become reference files the agent reads on every later analysis.

## Quality and depth

Solid for the audience it was built for (a data team). Irrelevant infrastructure for a business with no database.

## Maintenance, licence and cost

Apache-2.0, free, Anthropic-maintained.

## Fit for a grooming business

Low, and it is worth saying so plainly: no independent groomer has a data warehouse, and grooming software vendors do not give customers SQL access to their data (not verified per vendor; check with yours). A spreadsheet export handled by [xlsx](anthropic--xlsx.md) and [analyze](anthropic-data--analyze.md) does the same job with no setup.

Two things do transfer:

1. **The extractor's five questions are the right onboarding interview for a grooming analytics agent.** Translate them: Is a "client" the owner or the pet? Is a household with three dogs one client or three? What is the exact formula for rebook rate and over what window? Which rows are always excluded (staff pets, redo appointments, test bookings)? What do people get wrong with this export? Writing the answers into a small reference file, once, makes every later monthly report consistent. This is a pattern to copy rather than a skill to run as shipped.
2. **A chain with 10 or more locations** that has paid a developer to load point-of-sale data into a database (for example Supabase or BigQuery) can use these skills as written.

The cohort-retention SQL pattern is the same calculation described in prose in [cohort analysis](../../01-marketing/customer-lifetime-value-unit-economics/cohort-analysis.md).

## How a groomer makes money with this

Before sharing an export, delete card details, addresses and anything the job does not need, and use a client number instead of names and phones where you can.

- Do the five-question interview with an agent once and save the answers as a one-page "how we count" note. The payoff is indirect but real: KPIs that mean the same thing every month are the only ones worth managing to.
- Multi-location owners: ask a developer to stand up a small database from nightly exports only after the spreadsheet workflow has proven which five numbers you look at; then these skills let any manager ask questions without a BI licence.

Example prompt (for the transferable pattern):

> Interview me, one question at a time, to write a "how we count" reference for my grooming business data: what counts as a client versus a pet, how I define new client, rebooked, no-show and average ticket, which rows to always exclude, and the mistakes someone would make reading my appointment export. Save the result as a short reference file you will read before any future report.
