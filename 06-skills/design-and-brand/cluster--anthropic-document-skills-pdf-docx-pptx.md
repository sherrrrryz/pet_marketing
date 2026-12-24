---
title: pdf, docx and pptx document skills (Anthropic)
domain: skills
type: design-and-brand
angle: cluster--anthropic-document-skills-pdf-docx-pptx
skill_name: pdf, docx, pptx
publisher: Anthropic
source_url: https://github.com/anthropics/skills/tree/main/skills
kind: claude-skill
runs_on: [claude-ai, cowork, claude-code]
requires: [code execution (Python, Node, LibreOffice in the sandbox)]
licence: Apache-2.0
cost: free with a Claude plan
maintenance: "built-in copies installed; anthropics/skills 211k stars, last push 2026-12-22"
verification: read-skill-text-partial
unread: "no record of reading its two reference files or 40 scripts"
jobs: [raise-prices-and-upsell, rebook-and-retain, reviews-and-referrals, fill-the-book]
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: pricing
related: [cluster--canva-autofill-and-bulk-create.md, cluster--anthropic-brand-guidelines-and-theme-factory.md, anthropic-skills--canvas-design.md, comparison.md, ../ops-and-bookkeeping/_overview.md, ../../03-pet-marketing/_taxonomy.md]
sourcing: mixed
last_updated: 2026-12-24
---

# pdf, docx and pptx document skills (Anthropic)

## What it is

The three file-making skills that sit behind Claude's ability to create documents. Built-in copies are installed on this machine, and the same skills are published in [anthropics/skills](https://github.com/anthropics/skills/tree/main/skills). They are grouped here because for a groomer they do one job: turn text into a printable or sendable file without a design tool.

## What it does

- `pdf`: create PDFs with reportlab; merge, split, rotate, watermark, password-protect; extract text and tables; OCR scans; fill PDF forms (a separate FORMS guide and eight helper scripts).
- `docx`: create Word files with the `docx` JavaScript library, edit existing ones by unpacking the XML, handle tracked changes and comments.
- `pptx`: create decks with pptxgenjs, edit existing decks and templates, render thumbnails, and run a required content, file and visual QA pass.

## Trigger conditions

Any mention of a .pdf, .docx or .pptx file as input or output. The docx and pptx skills both defer to Claude's own document or slide artifact types when the user has not named a file format; they are for when a real Office file is wanted.

## Inputs and outputs

Input: content in chat, an existing file, or a template. Output: a real .pdf, .docx or .pptx file to download, print or email.

## Tools and connectors required

A code-execution sandbox with the bundled scripts and standard libraries. No account or connector. Without code execution the skills cannot produce files.

## Method it encodes

Mostly engineering guardrails. docx lists the library's traps: page size defaults to A4, so US Letter must be set explicitly; tables need widths set twice; never type bullet characters. When a document runs over a page limit it says to cut words, not shrink type or margins, and to keep fees and contract terms complete.

pptx is the only one with real design opinions: pick a palette specific to the topic, let one color dominate, repeat a single visual motif, put a visual on every slide, use fonts that render the same in Office and in the QA renderer, and never ship without looking at rendered thumbnails.

pdf is a cookbook of code recipes by library.

## Quality and depth

Deep on file correctness (schemas, validators, scripts), thin on layout taste outside pptx. Output is clean and plain, not designed. There is no template for any small-business document.

## Maintenance, licence and cost

Apache-2.0 (the installed LICENSE and the repo README agree). Maintained by Anthropic. No extra cost.

## Fit for a grooming business

High for text-heavy documents where accuracy beats beauty: service policies, matting and no-show waivers, new-client intake forms, a price list, a price-increase letter, an employee handbook, a fillable vaccination form. Lower for anything meant to look branded on a wall; use Canva for that. A groomer must supply the policy content and have waivers checked against state law.

## How a groomer makes money with this

- A signed no-show and late-cancel policy PDF is the precondition for charging deposits and fees.
- A one-page price-increase letter, mail-merged per client as Word files, makes the raise feel considered. First remove clients who have moved or left and any pet that has died.
- A fillable intake form captures coat condition, behavior and vet details before the first visit, which supports matting and handling surcharges.

Example prompt: "Create a one-page US Letter PDF of my salon policies: 24-hour cancellation, $25 no-show fee, matting surcharge from $15, late pick-up fee, vaccination requirement. Add a signature and date line. Plain, readable, 11-point type."
