# Worked engineering cases

## A shared parser behaves differently from two entry points

A command-line importer rejects a blank optional tag. The settings screen accepts the same row. Follow the row through both entry points. If one passes an empty string and the other requests a default, check the supported contract. If both callers accept blank tags, repair the conversion or parser boundary that owns that contract and verify both entry points with blank and non-empty tags. If the CLI deliberately distinguishes blank from omitted, preserve the distinction.

## An importer writes rows before recording completion

Two causes can explain duplicate rows after a reported failure. Use two matched disposable runs with the same fixture and completion key.

1. Complete the first import normally, then retry it. Compare both the stored rows and the completion record.
2. Interrupt the second import after the rows are persisted but before the completion record is written. Retry it and compare the same two outputs.

Duplicates only in the interrupted run point to a recovery fault. Duplicates in both runs also implicate the normal replay path. Check whether a separate, legitimate import can contain identical data before choosing a deduplication key. A unique constraint on the row values could discard valid imports.
