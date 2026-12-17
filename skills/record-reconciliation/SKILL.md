---
name: record-reconciliation
description: "Reconcile mismatched totals or validate a batch by comparing expected and delivered record IDs, not just row counts."
---

# Record Reconciliation

Set the counting unit and cutoff before comparing both sides. Identify missing, repeated and unexpected IDs separately. If a definition changes, recompute each output that uses it and trace one affected record through the final result. Do not let an equal row count mask an incomplete delivery.

## Fictional check

Expected A, B, C; delivered A, A, C. Both lists have three rows, but the result must show missing B and duplicate A.
