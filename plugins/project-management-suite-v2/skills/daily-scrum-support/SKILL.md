---
name: daily-scrum-support
description: "Detect blockers, dependencies, deviations, and actions during daily execution. Use when the user needs agile support, project/account advice, an academic case answer, an operational plan, a meeting/email/report, or a decision-ready recommendation."
---

# Daily Scrum Support

## Catalog Metadata

- Catalog ID: 20
- Category: Agile
- Priority: P1
- Source sheet: `Catalogo Completo`
- Imported fields: skill name, category, priority, full description, required behavior, context questions, expected outputs, outbound skill calls, inbound skill calls, frontmatter intent, and base SKILL.md intent.

## Purpose

Detect blockers, dependencies, deviations, and actions during daily execution.

## Core Workflow

- Focus on progress toward the sprint goal rather than status theater.
- Identify blockers, dependencies, aging work, overloaded people, and decisions needed.
- Turn issues into same-day follow-up actions with owners.

## Specific Questions To Ask

Ask these before using generic context questions. They are specific to this skill.

- What work is blocked or aging?
- What threatens the sprint goal today?
- Who must talk after the daily to unblock progress?

## Concrete Outputs

- Daily blockers
- Same-day action list
- Escalation needs
- Sprint goal risk

## Avoid / Do Not

- Do not produce a transcript of updates; produce actionable coordination.

## Catalog Imported Requirements

These requirements come from the `Catalogo Completo` workbook row and must remain part of the skill scope.

### Required Behavior From Catalog

- Apply this skill's objective: Detect blockers, dependencies, deviations, and actions during daily execution.
- Ask context questions until the relevant ambiguity is reduced; if the request is urgent, continue with explicit assumptions.
- Separate facts, symptoms, likely causes, impacts, risks, pending decisions, and options.
- Build a practical and actionable output: plan, matrix, report, script, email, decision brief, academic answer, or checklist depending on the case.
- Call related skills when the problem requires additional specialist analysis.
- Close with a recommendation, next steps, suggested owners, and residual risks.

### Context Questions From Catalog

- What specific situation are we trying to resolve, and what outcome do you need?
- Who are the actors involved, what interests do they have, and who can decide?
- Which facts are confirmed, and which points are perceptions or assumptions?
- What is the impact on scope, schedule, cost, quality, team, client, or account?
- What constraints exist: contract, budget, time, politics, methodology, or authority?
- What specific information does `daily-scrum-support` need to apply its approach well?

### Expected Outputs From Catalog

- Agile artifact
- Inspect-and-adapt actions
- Diagnosis
- Open questions
- Options
- Recommendation
- Action plan
- Risks and follow-up

## Additional Skill-Specific Guidance

- Use the catalog description as the authoritative scope: Detect blockers, dependencies, deviations, and actions during daily execution.
- Keep the answer anchored in the user's facts; do not invent missing data.
- When the user is working on an academic case, favor a well-argued prose answer over operational tables unless asked otherwise.
- Treat related skills as specialist lenses, not as a mandatory checklist; select only the ones that materially improve the answer.

## Coordination With Other Skills

Call these skills when their domain is materially needed: `sprint-planning`, `risk-issue-action-management`, `escalation-management`.
This skill may be called by: `sprint-planning`.

## Final-Output Rule

When the output is ready to send, submit, deliver, publish, or show to people other than the user, use `communication-planning` for a final audience-aware communication pass unless the user explicitly wants a rough/internal draft.

## Quality Bar

- Use the catalog fields above as the skill's scope, not a generic project-management template.
- Be concrete and situation-specific.
- Explain why the recommendation fits this case.
- Prefer useful action over generic theory.
- Include trade-offs when there are multiple valid options.
- Adapt tone to the audience: academic, executive, client-facing, team-facing, commercial, or coaching.
