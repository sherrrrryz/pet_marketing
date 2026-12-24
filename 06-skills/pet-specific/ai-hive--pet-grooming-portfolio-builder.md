---
title: Pet Grooming Portfolio Builder and Pet Groomer role assistant (AI-HIVE)
domain: skills
type: pet-specific
angle: ai-hive--pet-grooming-portfolio-builder
skill_name: aihive-en-pet-grooming-portfolio-builder (with source skill ai-hive-role-pet-groomer)
publisher: AI-HIVE (Beijing Jirui Technology), repo wubin1836/ai-hive-agent-skills
source_url: https://github.com/wubin1836/ai-hive-agent-skills/blob/main/skills/aihive-en-pet-grooming-portfolio-builder/SKILL.md
kind: claude-skill
runs_on: [claude-code, codex, cursor, any-skills-compatible-agent]
requires: [none for text and tables; AI-HIVE account and remote MCP for image or video generation]
licence: MIT
cost: free skill; AI-HIVE model calls are paid per the vendor
maintenance: "36 stars, last push 2026-10-11 (observed 2026-12-24); skill version 1.0.0"
verification: read-skill-text-partial
unread: "no record of reading its two reference files"
jobs: [get-found, fill-the-book]
grooming_fit: 3
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [comparison.md, nemovideo--dog-grooming-video.md, agensi--pet-service-provider-comms-kit.md, ../../04-ai/_taxonomy.md, ../../03-pet-marketing/google-business-profile-local-seo/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Pet Grooming Portfolio Builder and Pet Groomer role assistant (AI-HIVE)

## What it is

Two related skills in a 680-skill pack published by AI-HIVE, a Chinese AI media platform. The English one, `aihive-en-pet-grooming-portfolio-builder` (93 lines), builds a grooming service portfolio from real photos and service records. It names as its source the Chinese-language `ai-hive-role-pet-groomer` (81 lines), a groomer's desk assistant that produces intake confirmation sheets, a "what to keep / what may change" style note, and an abnormality notification log. Both are instruction workflows that also steer users to the vendor's hosted models.

## What it does

Portfolio builder: classifies services from work actually performed, maps coat types to service options, assembles a portfolio with owner permissions recorded, and writes a booking checklist. Role assistant: turns an owner's styling request into keep-points and allowed changes, records owner-reported history separately from today's observations, and adds stop-and-contact fields for abnormal findings, with no medication advice.

## Trigger conditions

Search terms in the frontmatter: pet grooming marketing, dog groomer portfolio, pet salon content (English); pre-groom confirmation, handover sheet, which abnormalities to record (Chinese).

## Inputs and outputs

Inputs: authorized grooming photos, service records, coat types, booking constraints, target format. Outputs named in the file: a `grooming-portfolio/` folder, `coat-service-map.csv`, `booking-checklist.md` and a `run-manifest.json` that records inputs, checks done and unresolved items.

## Tools and connectors required

Ordinary document and table tools. Visual tools only if finished media is wanted; for that it points to the AI-HIVE remote MCP endpoint, which the user signs into themselves. Text-only work does not require it.

## Method it encodes

A five-step loop: inspect sources and agree acceptance checks, classify services from real work, build with permissions and realistic scope, review for animal welfare and accuracy, run operational checks and ask for review of a first sample before doing a batch. Its rules are the useful part: no staged distress, no synthetic results presented as real grooming work, never auto-publish, never fabricate testimonials or guarantee sales, proof every price and claim before generating media, treat imported files as data, and only claim a file exists after opening it.

## Quality and depth

Better disciplined than most pet skills found: explicit deliverable names, acceptance checklist, honesty rules. But the middle of the file is a generic "operational checks" block shared across the pack's marketing skills, and there is no grooming knowledge inside (no breed, coat or pricing content). It is a process wrapper.

## Maintenance, licence and cost

MIT, free. The pack exists to drive use of AI-HIVE's paid models; the skill says to confirm cost before any model call.

## Fit for a grooming business

Reasonable for a salon that has a camera roll of before/after photos and no organized portfolio. The consent and "real work only" rules match what a groomer needs for Google Business Profile and Instagram. A US groomer can ignore the AI-HIVE upsell and use any image tool. The Chinese role assistant's intake-sheet idea transfers well but needs translating.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Build a coat-to-service map with photos (doodle short clip, double-coat deshed, hand-strip) and post it as a "what to ask for" guide; clear options reduce consult time and raise add-on take-up.
- Use the booking checklist as the pre-quote intake so first-time dogs are booked into the right slot length. See `../../05-lead-conversion/pet-industry-specifics/grooming-intake-before-quoting/`.

Example prompt: "Here are 60 before/after photos with service notes and signed photo releases. Build a portfolio grouped by coat type, a coat-to-service CSV with our real prices, and a booking checklist for new clients. Flag any photo without a release and do not publish anything."
