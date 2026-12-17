---
name: review-findings
description: "Review a code or design change by tying each finding to a requirement, affected caller and observable consequence."
---

# Review Findings

Trace the changed path to a supported input and confirm why the old and new behaviour differ. Prioritise introduced defects over speculation or style disagreements. Name the narrowest regression check and identify any finding that cannot be verified. Never generate exploit steps or payloads.

## Fictional check

A routine returns only the first page after a refactor. Identify a caller expecting all records and a normal two-page test that shows the missing records.
