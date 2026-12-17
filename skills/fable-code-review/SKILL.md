---
name: fable-code-review
description: "Use with Codex’s review workflow when asked to review a patch, pull request or technical design, or to adjudicate a reported defect. Trace each finding to a real caller, supported input or design requirement."
---

# Code and design review

Identify the base and proposed version, the actual diff or design section, and the behaviour the change promises. Read the affected callers, tests and contract. If the request covers the whole repository, keep that wider scope.

1. Trace a specific input, state or event sequence from an entry point. Identify what should happen, what the implementation would do and who would notice.
2. Try to defeat the finding. Look for an upstream guard, caller guarantee, test or documented exception. If only one caller is protected, locate one that reaches the defect. Compare the base before calling a defect a regression. A patch may make an older fault reachable for the first time.
3. Choose the check that can settle the dispute. A deterministic branch may be settled by a source trace. Timing, retries and integration may need a disposable run. Identify a missing deployment condition if it decides whether the finding holds. For an unimplemented design, trace a concrete use and its recovery path, then compare viable designs against the requirement.
4. Report surviving findings in order of consequence. Give the line or design section, trigger, observed or deduced outcome, affected callers and proposed correction. Group repeated symptoms by cause. Attach native inline comments when supported. If a reporting limit hides other verified findings, say so. If none survives, give that verdict and identify any significant untested path.

On a challenged finding, reopen the evidence and amend any dependent release recommendation. A review-only request ends with findings and proposed repairs. See the [worked reviews](references/review-cases.md) for a real failure beside its plausible false alarm, an unimplemented cache and a disputed concurrency claim.
