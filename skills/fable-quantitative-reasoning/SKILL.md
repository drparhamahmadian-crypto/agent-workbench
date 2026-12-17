---
name: fable-quantitative-reasoning
description: "Calculate a break-even point, rate, forecast or date interval, compare groups, or determine how a rounding convention changes the result. Use `spreadsheets:Spreadsheets` for workbook files and formulas."
---

# Quantitative reasoning

**Define the quantity.** Record the count, denominator, units, population, period and comparison the decision needs. Separate measured inputs, estimates and user-specified assumptions. Check currency, tax year and time zone when they govern the calculation. Resolve material missing values from the supplied records or give the plausible range.

**Calculate and check the meaning.** Write the relationship in words or a formula. Apply a fixed fee once and variable rates to the correct units and period. Use an available computation tool, or show human-checkable arithmetic if execution is unavailable. Use a timezone-aware calculation for calendar boundaries. Retain precision until the rounding stage that governs the result. Check a representative case and the relevant boundary with independent arithmetic. See the [worked cost and rounding cases](references/costs-and-rounding.md) when a fee has already been paid or per-line rounding changes the total.

**Find the reversal point.** Plan A costs AUD 0.32 per unit. Plan B costs AUD 250 plus AUD 0.20 per unit in the same period. Recovering AUD 250 at AUD 0.12 per unit makes B cheaper from 2,084 whole units. At 2,000 units A costs AUD 640 and B costs AUD 650. At 2,200 units they cost AUD 704 and AUD 690. A forecast spanning that threshold needs both outcomes. For a recommendation, pass the unrounded values, period, threshold and unresolved inputs to `fable-decision-advice`.

**Groups and late returns.** Show the actual counts for the cases as assigned. When reports arrive in waves, compare early and recovered outcomes within each group before pooling. Check whether a recorded factor, such as route length, affected assignment and outcome. Compare within its levels where possible. Timing can reveal that the early reports were unrepresentative. Establishing why requires further evidence. For inference about comparable future cases, use an interval whose sampling assumptions are defensible. State what it covers. It cannot correct non-random assignment or missing outcomes by itself. Give the interim choice when a decision is due.
