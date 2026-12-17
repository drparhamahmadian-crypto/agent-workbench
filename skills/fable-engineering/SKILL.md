---
name: fable-engineering
description: "Use alongside the repository’s coding and build tools when changing a shared interface, debugging a symptom that differs across callers or repeats, backporting a community fix, or repairing partial writes and reconnects."
---

# Engineering

**Find the first difference.** Write down the input, starting state, action, expected result and actual result. For a new feature, start with an accepted example. Trace one input from a real caller through the component that owns the behaviour to the output or stored state. Compare a working neighbour with the failing route. If two explanations imply different repairs, capture the input, order or state that would distinguish them. An intermittent report may require evidence from more than one occurrence.

**Repair the responsible boundary.** Inspect the diff, other callers and existing data before changing a shared component. Preserve existing behaviour outside the requested change. Under maintenance ownership, compare the contracts of apparently duplicated implementations before consolidating them.

**Check the version actually used.** For a community fix, open the diff, resolve each changed interface against the supported dependency and inspect what older versions return on success, failure and missing fields. If only the patch description is available, make the port conditional on that unresolved interface. Compare relevant upstream changes, their release status and dependencies with the installed version. A pinned version constrains the port. Before changing a live script, check which copy active workers use to finish or recover. For changes needed only by future jobs, version the script separately or wait for the current workers to finish.

**Exercise the caller.** Use project checks that could detect the original failure, including a neighbouring caller or historic data format where affected. For a watch, lease or connection that must rearm, run two successive renewals with distinguishable results in the same session. Verify the first result at the normal entry point before starting the second. A clean build leaves the runtime behaviour open. If a dependency blocks a run, identify the affected check. Inspect the final diff for small compatibility changes the operator needs to know about.

For a shared parser with two callers or an importer that fails after storing rows, use the [worked engineering cases](references/engineering-cases.md).
