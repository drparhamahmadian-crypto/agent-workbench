# Worked decisions

## A report has six more entries than a dashboard

The report counts 120 enrolments and the dashboard counts 114 people. “Different definitions” and “one feed is missing six” call for different fixes. Get the metric definition on both sides and one shared period. Compare unique IDs as well as rows. If those six are legitimate repeat enrolments, decide which unit the user asked for. If the counts still diverge after deduplication, compare the missing IDs, timestamps and filters. A late-arriving record can explain the residual even if duplication explained most of the difference.

If the user asked which number to publish, report the figure under their definition, the date boundary and any residual. If they asked for the dashboard repaired, trace the implementation and verify a normal user sees the right number. If only aggregates are available by the deadline, give the figure conditional on its definition. Identify which row-level IDs or filter would distinguish an omitted record from a repeat enrolment.

## A phrase changes halfway through an expensive batch

“Group by region” could mean billing region or delivery region. If the two agree on all records, the ambiguity has no effect on this result. If they differ, prepare the input and identify an actual discrepant row. Show how each definition changes that row. When the definition affects the requested total, leave the choice with the person and prepare any work common to both readings. If a later correction chooses delivery region, fix the affected reports and their totals. Wording already approved in other sections stays intact.

## A job reports failure with output on disk

Recover (1) the expected deliverables, (2) what was written and (3) the failure point. If all files open, contain all requested IDs and include the completion record, an error sending the final acknowledgement need not trigger another run. If one file contains only its header, retry that item or recover its missing content. Record which case occurred. A local report can be complete while its delivery to an external recipient is still unconfirmed.

## Reconcile a real batch

Run the included checker from the skill folder with the installed skill Python or another Python 3.8+ interpreter.

```sh
~/.local/share/skill-python/bin/python scripts/reconcile_ids.py requested.txt checked-output.txt
```

If five labelled sections were requested and the output has five headings, a simple count passes even when one ID appears twice and another is absent. Obtain the observed IDs from the deliverable using a format-aware reader. Count a section as checked only when its required content is present. The script compares case-sensitive IDs after trimming surrounding whitespace, ignores blank lines and preserves input order in its missing list. Exit 0 means the inventories agree, 1 means inspect the differences, and 2 means the inputs cannot define a reliable comparison. If repetition is legitimate, choose a compound ID such as order plus line number. Keep these files in a temporary workspace unless they are requested deliverables.
