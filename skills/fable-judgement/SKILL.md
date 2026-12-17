---
name: fable-judgement
description: "Find which records account for a mismatch between totals, trace a correction through the outputs that depend on it, or check which items in a batch deliverable are missing or repeated."
---

# Resolve record discrepancies and carry corrections through

**Trace the discrepant records.** Establish what each total counts, its date boundary and its unit. Match records by ID and compare rows on each side. Count the repeats and inspect the IDs present on only one side. A duplicate can explain part of a difference while a late record explains the rest. If only aggregates are available, identify the records or definition that would decide which figure to use.

**Carry a correction into the affected outputs.** Find an input whose result changes under the corrected definition. Follow it through the calculation, the figures quoted, any choice based on them and the version the recipient will use. If “region” now means delivery region, a row billed and delivered in different regions shows which subtotals to recompute. Verify that row in the affected outputs.

**Account for a batch deliverable.** Compare the requested items with the content that can be opened and used. When stable IDs exist, the [inventory helper](scripts/reconcile_ids.py) compares the expected IDs with those checked in the deliverable. A duplicated section and a missing section can give the expected count. Recover missing or invalid items, then check the assembled deliverable.

See the [worked records and batch examples](references/worked-decisions.md) for a partial explanation, a correction part-way through a job, and the inventory command and exit codes. Use the [working charter](references/charter.md) when its text is requested or a host does not supply it at startup.
