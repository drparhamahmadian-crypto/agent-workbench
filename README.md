# Agent Workbench

**Reusable decision checkpoints for agents.** Inspired by the approaches observed while working with Fable 5.2 across different tasks, and refined with Astra’s input.

Install the skill for the job at hand to carry over the checks and decision steps, without asking for a separate high-cost planning pass each time. These are the original reviewed skill files, not summaries or shorter rewrites. The worked cases and checked-in supporting files are part of the release.

## A check you can run

A batch requests IDs A, B and C. The output contains A, A and C. A row count passes; the original Judgement skill’s inventory script catches both the duplicate and the missing item.

```sh
printf 'A\nB\nC\n' > expected.txt
printf 'A\nA\nC\n' > observed.txt
python3 skills/fable-judgement/scripts/reconcile_ids.py expected.txt observed.txt
```

## Original skills

- [artifact-design](skills/fable-artifact-design/SKILL.md): Design around the task and verify the finished medium.
- [code-review](skills/fable-code-review/SKILL.md): Trace a review finding through real callers and requirements.
- [decision-advice](skills/fable-decision-advice/SKILL.md): Compare alternatives and say what would reverse the choice.
- [engineering](skills/fable-engineering/SKILL.md): Diagnose the first divergence and test the affected caller.
- [judgement](skills/fable-judgement/SKILL.md): Reconcile conflicting totals and check batch completeness.
- [quantitative-reasoning](skills/fable-quantitative-reasoning/SKILL.md): Check denominators, break-even points and rounding.
- [service-operations](skills/fable-service-operations/SKILL.md): Verify that a transaction matches the authorised outcome.
- [teaching-dialogue](skills/fable-teaching-dialogue/SKILL.md): Choose between explanation, feedback and coaching.
- [writing-editing](skills/fable-writing-editing/SKILL.md): Revise wording without changing the author’s commitments.

## Install and verify

Copy a reviewed skill directory into the project’s skill directory: `.agents/skills/` for Codex or `.claude/skills/` for Claude Code. Some originals refer to optional tools or companion skills from their source environment. Those aren’t bundled unless listed above.

Run `python3 scripts/check_skills.py` to verify the published package against its checksums. The release includes worked cases and a deterministic runnable check; it does not publish private earlier evaluation records or claim head-to-head model results. To compare model behaviour, run the same cases with and without a skill and record the model, settings, outcome and cost.

[MIT licence](LICENSE)
