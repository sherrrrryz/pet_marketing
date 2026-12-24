---
title: inventory-planner and /restock (Anthropic Small Business plugin)
domain: skills
type: ops-and-bookkeeping
angle: anthropic-small-business--inventory-planner
skill_name: inventory-planner
publisher: Anthropic
source_url: https://github.com/anthropics/knowledge-work-plugins/tree/main/small-business/skills/inventory-planner
kind: claude-skill
runs_on: [cowork, claude-code, claude-ai]
requires: [Square or Shopify connector, or a CSV of sales history plus a stock count]
licence: Apache-2.0
cost: free plugin; needs a paid Claude plan
maintenance: "plugin v1.35.4; repo last push 2026-12-18 (observed 2026-12-24)"
verification: read-skill-text
jobs: [raise-prices-and-upsell]
grooming_fit: 4
applies_to: [salon, multi-location, mobile]
revenue_lever: upsell
related: [square--mcp-server.md, anthropic-small-business--ap-processor.md, comparison.md, ../../02-pet-grooming/retail-and-product-sales/_overview.md, ../../02-pet-grooming/retail-and-product-sales/inventory-and-suppliers.md, ../../02-pet-grooming/retail-and-product-sales/what-to-stock.md]
sourcing: web-researched
last_updated: 2026-12-24
---

## What it is

A reorder-planning skill in Anthropic's Small Business plugin ([source](https://github.com/anthropics/knowledge-work-plugins/tree/main/small-business/skills/inventory-planner)). `/restock` chains it with `ap-processor`, which codes the order so the supplier's bill can be matched to it later. The skill text and all five reference files were read in full.

## What it does

From sales history and stock on hand, computes how fast each item sells, projects when it runs out, sizes the reorder, drafts purchase orders and supplier emails, and separately lists stock that is not moving with the cash tied up in it.

## Trigger conditions

Stock questions: what to reorder, whether something will run out, what is not moving, how much cash sits in inventory, drafting a PO.

## Inputs and outputs

Per item: SKU, name, units sold by date, stock on hand with its count date, unit cost, price, vendor, lead time. Outputs: a reorder list with dollar cost per line, stockout dates, a slow-mover list, draft POs and emails.

## Tools and connectors required

Shopify is the stated preferred source; Square works the same way, but its stock tracking is often switched on for only some items, so check that a zero is a real zero. A sales CSV plus a clipboard count is fully supported. The QuickBooks connector cannot write purchase orders, so expect a file to import, not an entry in the books.

## Method it encodes

- Two velocities per item: 7-day (what is happening now) and 28-day (baseline). Disagreement between them is treated as information.
- Days an item was out of stock are left out of its sales rate.
- Stockout date uses the higher of the two velocities, since being early is cheap and being late loses the sale.
- Four states compared with lead time: past the point of no return, order now, order soon, fine.
- Reorder quantity targets 60 days of cover plus lead time, sized on the 28-day rate, minus stock on hand and inbound, rounded to pack size, with dollar cost shown. Vendor minimums are pointed out, never padded in silently.
- Zero-velocity items (no units in 28 days) are never reorder candidates; overstock is more than 120 days of cover; dead stock is no movement in 90 days, with a suggestion to clear, bundle or discount.
- Seasonal adjustment needs over 400 days of history; with less, it asks the owner.
- Nothing is ordered and no vendor is emailed without approval.

## Quality and depth

Deep and opinionated, with clear, adjustable defaults (60, 120, 90 days). Nothing in it handles expiry dates.

## Maintenance, licence and cost

Apache-2.0; maintained with the plugin.

## Fit for a grooming business

Good for any groomer with a retail shelf, and it also works for consumables. Adjustments to make: a small shelf does not need 60 days of cover on everything, so lower the target for bulky items and for treats and chews, and give it their best-before dates; track each scent and size as its own item; back-bar supplies (shampoo, conditioner, ear cleaner, blades) have no sales history, so supply usage per groom or a monthly purchase history instead. Solo home-based groomers with five retail items will find it heavier than needed; a salon or a multi-location chain sharing stock gets real value. Retail strategy itself is in `../../02-pet-grooming/retail-and-product-sales/_overview.md`.

## How a groomer makes money with this

- Never be out of the three or four products groomers recommend at pickup; an empty peg is a lost add-on sale every day it is empty.
- Free cash from dead stock: have the slow-mover list drive a bundle or a clearance bin. Throw out anything expired or recalled; never discount it.
- Order on a schedule, with quantities justified, instead of buying whatever the distributor rep suggests.
- For chains, compare velocity by location and transfer stock before reordering.

Example prompt: "Pull the last 120 days of retail sales and current stock from Square. Tell me what will run out before my distributor's 10-day lead time, what hasn't sold in 90 days and how much cash is tied up in it, and draft a PO for the reorder. Use 30 days of cover for treats and 60 for everything else."
