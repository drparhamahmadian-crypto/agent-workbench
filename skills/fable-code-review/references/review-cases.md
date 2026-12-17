# Worked reviews

## A real failure beside a plausible false alarm

A weekly export takes the first ten characters of a UTC timestamp. It promises the user’s local calendar week. For UTC+10, Sunday 14:30 UTC is Monday 00:30 locally. Follow that row through both the dashboard and the background export job. If both callers convert to the user’s local time before the filter, discard the finding. If only the dashboard converts it, the job places the row in the previous week. Name the job, date boundary, affected time zone, changed line and why the dashboard test passes. State whether you traced the source or observed an exported row.

## Reviewing a design before implementation

A catalogue promises immediate withdrawal of an item. Its proposed cache refreshes hourly. Trace a withdrawal followed by a read at another replica. If the read can use old data for almost an hour, identify the conflicting requirement and design section. Pushing invalidations to replicas or consulting current state on read could both meet the requirement. Compare traffic, replica count and acceptable delay. If prompt withdrawal is optional, that choice belongs to the product owner.

## Reopening a disputed finding

A reviewer claims every caller uses one serial worker. Inspect its queue configuration and the alternate entry point. Concurrent execution matters if the two callers can reach the same shared state. If both enter the same serial queue, withdraw the finding and correct the release recommendation it supported. If one deployment setting is decisive and unavailable, identify the value that would settle the question.

For an independent reviewer or a first-time reader of a maintainer handover, use `fable-delegation`.
