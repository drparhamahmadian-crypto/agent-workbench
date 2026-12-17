# Agent Workbench

Agent Workbench packages ten installable workflows for tasks where a strong model’s method matters: checking evidence, carrying decisions across sessions, and spotting incomplete work. The goal is to write the important decision steps down once, then test whether a lower-cost model can apply them without a separate high-cost planning pass.

## What to test

The collection grew out of comparing model approaches and refining the resulting workflows with AI assistance. The public examples are evaluation cases, not evidence that one named model beats another. To test the idea, run the same model on the same fictional task with and without the skill, then score both against the same expected result. Record model version, errors, completion and cost. The cases could also seed an evaluation or training dataset after separate review; this repository does not report a training run.

| Skill | Use it for |
| --- | --- |
| [context-handoff](skills/context-handoff/SKILL.md) | Resume an interrupted task or hand work to another agent without losing changed requirements, unchecked results or decisions still open. |
| [evidence-review](skills/evidence-review/SKILL.md) | Review claims against supplied sources, especially conflicting numbers, missing qualifications or comparisons drawn from unlike groups. |
| [record-reconciliation](skills/record-reconciliation/SKILL.md) | Reconcile mismatched totals or validate a batch by comparing expected and delivered record IDs, not just row counts. |
| [decision-brief](skills/decision-brief/SKILL.md) | Recommend an option when trade-offs matter or uncertain inputs might reverse the choice, using the person's actual constraints. |
| [quantity-check](skills/quantity-check/SKILL.md) | Check break-even points, rates and rounded totals when a small arithmetic or scope change could alter a decision. |
| [teaching-feedback](skills/teaching-feedback/SKILL.md) | Explain a worked attempt or give a targeted hint without replacing the learner's own reasoning. |
| [review-findings](skills/review-findings/SKILL.md) | Review a code or design change by tying each finding to a requirement, affected caller and observable consequence. |
| [document-qa](skills/document-qa/SKILL.md) | Verify a revised document or export for missing content, broken formatting and unintended changes before delivery. |
| [artifact-design](skills/artifact-design/SKILL.md) | Design a visual deliverable around what its reader must notice, compare or do, with checks for the final format. |
| [revision-fidelity](skills/revision-fidelity/SKILL.md) | Revise a message or document without silently changing the sender's decisions, promises or uncertainty. |

## Try one

Copy the selected skill directory, including its `SKILL.md`, into your project's skill directory. For Codex, use `.agents/skills/`; for Claude Code, use `.claude/skills/`. Select or invoke the skill in your host, then try the example. These files use the shared skill format; live loading and model behaviour were not tested in either host for this release.

## Verify the files

Run `python3 scripts/check_skills.py` from this repository. It checks that every skill is listed, that the frontmatter name matches its folder, and that there is a fictional check. It does not score model answers or prove automatic skill selection. Try an example manually with and without the skill to measure a behavioural difference.

## Provenance

These are newly written public editions of workflows developed and iterated with AI assistance. The repository does not include vendor instructions, archived conversations, local configuration, or third-party casebooks.

[MIT licence](LICENSE)
