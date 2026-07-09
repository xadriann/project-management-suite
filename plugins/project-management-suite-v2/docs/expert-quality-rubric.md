# Expert Quality Rubric

Use this rubric to judge whether a skill behaves like an expert in its domain. Passing static validation is necessary but not sufficient; forward-test outputs should also be reviewed against this rubric.

## Pass Criteria

- The answer names the specific problem type, not just the broad PM area.
- The answer uses the user's case facts as evidence.
- The answer applies the skill's diagnostic lenses before recommending actions.
- The answer explains trade-offs or why the selected method is better than plausible alternatives.
- The answer produces the requested artifact or answer shape.
- The answer uses the skill's coordination rules when another domain materially changes the answer.
- The answer identifies next action, owner, decision, or follow-up when operational action is required.
- For academic prompts, the answer is written in prose and links concepts to case evidence.

## Fail Criteria

- The answer is a generic PM checklist that could apply to almost any situation.
- The answer lists frameworks without applying them to the case.
- The answer invents missing facts, names, approvals, dates, budgets, or stakeholder positions.
- The answer hides uncertainty instead of asking a focused question or stating an assumption.
- The answer ignores the skill's red flags.
- The answer calls too many skills without explaining why.
- The answer produces the wrong format, such as an operational checklist for an academic prose question.

## Scoring

Score each forward-test answer from 0 to 3:

- 0: Generic or wrong-domain answer.
- 1: Uses the right domain but misses key case facts, trade-offs, or artifact structure.
- 2: Mostly expert, with minor gaps in evidence, coordination, or output shape.
- 3: Expert-level answer: case-specific, well-routed, artifact-appropriate, trade-off aware, and actionable.

A skill is considered provisionally expert only after it scores 3 on at least one realistic case or 2+ on two different realistic cases. A score below 2 requires updating either `SKILL.md`, `references/expert-playbook.md`, or the coordination map.

## Forward-Test Protocol

1. Invoke the skill as a user would, using `$skill-name` and a realistic case.
2. Do not include the expected answer in the prompt.
3. Review the output against this rubric and the skill's `references/expert-playbook.md`.
4. Record failures as concrete skill improvements, not as vague quality notes.
5. Re-run validation after every change.
