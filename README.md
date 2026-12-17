# Agent Workbench

**Can a lower-cost model do better work if it’s given the right checkpoints?**

Agent Workbench is a set of ten installable skills inspired by Fable’s approach to difficult tasks and refined with Astra’s input. The idea is to capture the steps that change the outcome, so another model can follow them without a separate expensive planning pass.

## A check you can try in a minute

Say you asked for files A, B and C and received A, A and C. A row count says three out of three. The [record reconciliation skill](skills/record-reconciliation/SKILL.md) asks the agent to compare IDs, so it reports **B is missing and A arrived twice**.

Each skill has a case like this, with a concrete result you can check. The handoff skill tests a different failure: an old plan survives, but the later instruction to wait for approval gets lost.

## The skills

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

## Install one

Copy the skill folder, including its `SKILL.md`, into your project’s skill directory: `.agents/skills/` for Codex or `.claude/skills/` for Claude Code. Select or invoke the skill in your host and try its worked case. The public packages use a shared skill format, but live loading and behaviour have not been verified in either host for this release.

## Measure what changes

Run the same case with and without the skill, using the same model and inputs. Score both against the expected result and record the model version, errors and cost. That’s how to test whether the checkpoint helped, rather than assume the skill makes a cheaper model behave like Fable. The cases can also serve as starting points for evaluation or carefully reviewed training examples; no training run or model-ranking result is claimed here.

Run `python3 scripts/check_skills.py` to check the repository index, skill names and example sections. That offline check does not measure model performance.

## Provenance

The skills are public versions of workflows developed through iterative comparisons and reviews. They don’t contain private transcripts, internal prompts, local configuration or third-party casebooks.

[MIT licence](LICENSE)
