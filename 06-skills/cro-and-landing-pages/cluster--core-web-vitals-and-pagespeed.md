---
title: Core Web Vitals and page-speed skills and MCP servers (Chrome DevTools, Cloudflare web-perf, PageSpeed Insights MCP, Lighthouse MCP)
domain: skills
type: cro-and-landing-pages
angle: cluster--core-web-vitals-and-pagespeed
skill_name: debug-optimize-lcp / a11y-debugging (chrome-devtools-mcp); web-perf (cloudflare/skills); pagespeed-insights-mcp; lighthouse-mcp
publisher: Google Chrome DevTools team; Cloudflare; ruslanlap; danielsogl
source_url: https://github.com/ChromeDevTools/chrome-devtools-mcp
kind: mcp-server
runs_on: [claude-code, cursor, codex, any-mcp-client]
requires: [Node.js and a local Chrome for DevTools and Lighthouse servers, "optional free Google API key for PageSpeed Insights MCP"]
licence: BSD-3-Clause (chrome-devtools-mcp); Apache-2.0 (cloudflare/skills, pagespeed-insights-mcp); MIT (lighthouse-mcp)
cost: free
maintenance: "chrome-devtools-mcp 64.4k stars, last push 2026-12-23; cloudflare/skills 3.8k stars, 2026-12-17; ruslanlap/pagespeed-insights-mcp 93 stars, 2026-12-23; danielsogl/lighthouse-mcp-server 78 stars, 2026-12-22 (observed 2026-12-24)"
verification: read-skill-text-partial
unread: "no record of reading its five reference files"
jobs: [convert-leads, get-found]
grooming_fit: 3
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [comparison.md, wix--wix-plugin.md, hostinger--hostinger-plugin.md, anthropic-design--accessibility-review.md, vercel--web-design-guidelines.md, ../seo-and-local-seo/_overview.md, ../../01-marketing/website-conversion-optimization/_overview.md, ../../01-marketing/website-conversion-optimization/benchmarks.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Core Web Vitals and page-speed skills and MCP servers

## What it is

Four tools that let an agent measure how fast a page loads and say why, clustered because they answer the same question with overlapping machinery:

- **Chrome DevTools MCP** ([repo](https://github.com/ChromeDevTools/chrome-devtools-mcp)), in the official Claude Code marketplace as `chrome-devtools-mcp`. It drives a live Chrome and ships skills including `debug-optimize-lcp` (read in most of its length) and `a11y-debugging` (opening read).
- **Cloudflare `web-perf`** ([repo](https://github.com/cloudflare/skills/tree/main/skills/web-perf)), a skill in the marketplace's `cloudflare` plugin that runs an audit using the Chrome DevTools MCP tools (first half read).
- **PageSpeed Insights MCP** by ruslanlap ([repo](https://github.com/ruslanlap/pagespeed-insights-mcp)): Google PageSpeed Insights, Chrome UX Report field data and local Lighthouse (README read).
- **Lighthouse MCP** by danielsogl ([repo](https://github.com/danielsogl/lighthouse-mcp-server)): local Lighthouse audits for performance, accessibility, SEO and security (README read).

The two community servers are `read-readme`. A fifth option, the site-speed recipe inside `wix--wix-plugin.md`, reports real-visitor vitals for Wix sites only.

## What it does

Loads a URL, records how long the main content takes to appear, breaks the delay into causes, and (for the Lighthouse-based servers) scores accessibility and SEO basics at the same time, on mobile or desktop profiles.

## Trigger conditions

`debug-optimize-lcp`: any mention of slow page loads, Largest Contentful Paint, Core Web Vitals, or a slow hero image. `web-perf`: requests to audit, diagnose or optimize loading and interaction performance or Lighthouse scores. The MCP servers are called whenever the agent needs a speed measurement.

## Inputs and outputs

Input: a public URL (or localhost). Output: metric values with ratings, the element that is the largest paint, a network waterfall, a ranked list of causes and fixes. The PageSpeed server can also return Chrome UX Report field data, meaning real-user results where Google has enough traffic for the site, which small local sites often lack (unsourced; general knowledge).

## Tools and connectors required

Node and Chrome on the machine running the agent for the DevTools and Lighthouse servers. The PageSpeed server works without a key up to Google's anonymous quota and accepts a free Google API key. None of this runs inside claude.ai on a phone; it needs a desktop agent.

## Method it encodes

`debug-optimize-lcp` teaches a diagnosis order, not a checklist. Thresholds: 2.5 seconds or less is good, over 4 seconds is poor. It splits the load into four sequential parts (server response, delay before the main resource starts loading, download time, delay before it renders) with target shares of roughly 40%, under 10%, 40% and under 10%, and warns that shrinking an image is wasted if render delay is the real bottleneck. Steps: record a trace with reload, analyse the breakdown, identify the element, inspect the waterfall, check the HTML for common faults. It notes the main element is an image on most mobile pages.

`web-perf` adds working rules: retrieve current thresholds from web.dev instead of trusting memory, verify before recommending removal, quantify each fix in estimated milliseconds, skip zero-impact items, be specific (name the file and its size), and say so when a site is already fast.

## Quality and depth

The DevTools skill is authoritative and well taught; the Cloudflare skill is the best-written audit procedure. All four speak to developers and report causes an owner on a hosted builder often cannot change (server response time, render-blocking scripts from the platform).

## Maintenance, licence and cost

All free and open source, all pushed in December 2026. The DevTools server is by far the most widely adopted.

## Fit for a grooming business

Moderate. Speed matters for a groomer because visitors arrive on phones from Maps, often on mobile data; the conversion and ranking effects are covered in `../../01-marketing/website-conversion-optimization/benchmarks.md`. The measurement is easy; acting on it is where owners stall. What a groomer can usually fix alone: oversized hero and gallery photos, an auto-playing video or slideshow at the top, too many third-party widgets (chat, popups, social feeds), and a booking widget loaded on every page instead of only where needed. What needs the platform or a developer: server response and script architecture.

## How a groomer makes money with this

- Have an agent measure the homepage and booking page on a mobile profile and list only the fixes available in your site builder.
- Compress and resize the top image first; re-measure.
- Remove one third-party widget at a time and re-measure; keep what earns bookings.
- Re-run quarterly and after adding any plugin.

Example prompt: "Using the Chrome DevTools tools, measure mysalon.example on a mobile profile. Tell me the LCP, which element it is, and which of the four parts is the bottleneck. I use a hosted site builder, so list only fixes I can make by changing images, removing widgets or changing settings."
