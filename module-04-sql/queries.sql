-- Module 4, part B: answer each business question with ONE query.
-- Keep the '-- name:' lines exactly as they are. Column names must match the ones asked for.

-- name: items_per_category
-- How many menu items are in each category? Columns: category, items. Sort by category A-Z.
-- TODO: write your answer here

-- name: units_per_branch
-- Total units sold per branch name in 2026, biggest first. Columns: branch_name, units.
-- TODO: write your answer here

-- name: top5_mall
-- The 5 best-selling menu items (by units) at branch BR-MAL. Columns: name, units.
-- TODO: write your answer here

-- name: spend_per_supplier
-- Purchase spend (packs * pack_price_usd) per supplier, rounded to 2 places, biggest first.
-- Columns: supplier, spend_usd.
-- TODO: write your answer here

-- name: halloumi_price_by_month
-- Average pack price of halloumi (ING-017) per month, rounded to 2 places.
-- Columns: month (like '2026-01'), avg_price. Sort by month. Can you see when it jumped?
-- TODO: write your answer here

-- name: recipe_cost
-- Theoretical cost of each menu item: SUM(qty * pack_price / pack_size / (yield_pct / 100)),
-- rounded to 2 places. Columns: code, name, cost_usd. Sort by cost_usd biggest first.
-- TODO: write your answer here

-- name: unused_ingredients
-- Ingredients that no recipe uses (dead stock risk). Columns: code, name. Sort by code.
-- TODO: write your answer here

-- name: weekend_share
-- Share of each branch's 2026 units sold on Saturday or Sunday, as a percent with 1 decimal.
-- Columns: branch, weekend_pct. Sort by weekend_pct biggest first.
-- Hint: strftime('%w', date) gives '0' for Sunday and '6' for Saturday.
-- TODO: write your answer here
