---
name: expectation-management
description: "Handle misalignment between what was promised, understood, and possible. Create realignment messages, plans, and difficult conversations. Use when the user needs daily management support, project/account advice, an academic case answer, an operational plan, a meeting/email/report, or a decision-ready recommendation."
---

# Expectation Management

## Catalog Metadata

- Catalog ID: 36
- Category: Daily management
- Priority: P0
- Source sheet: `Catalogo Completo`
- Imported fields: skill name, category, priority, full description, required behavior, context questions, expected outputs, outbound skill calls, inbound skill calls, frontmatter intent, and base SKILL.md intent.

## Purpose

Handle misalignment between what was promised, understood, and possible. Create realignment messages, plans, and difficult conversations.

## Core Workflow

- Compare what was promised, contracted, understood, delivered, and realistically possible.
- Find the source of expectation drift.
- Prepare a realignment conversation with facts, trade-offs, and options.

## Specific Questions To Ask

Ask these before using generic context questions. They are specific to this skill.

- What expectation is misaligned and where did it come from?
- What is formally agreed versus informally assumed?
- What trade-off would make the expectation realistic?

## Concrete Outputs

- Expectation gap analysis
- Realignment options
- Difficult-message draft
- Updated agreement

## Avoid / Do Not

- Do not simply say yes/no; explain trade-offs and decision implications.

## Catalog Imported Requirements

These requirements come from the `Catalogo Completo` workbook row and must remain part of the skill scope.

### Required Behavior From Catalog

- Apply this skill's objective: Handle misalignment between what was promised, understood, and possible. Create realignment messages, plans, and difficult conversations.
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
- What specific information does `expectation-management` need to apply its approach well?

### Expected Outputs From Catalog

- Situation-specific strategy
- Suggested messages or meetings
- Diagnosis
- Open questions
- Options
- Recommendation
- Action plan
- Risks and follow-up

## Additional Skill-Specific Guidance

- Use the catalog description as the authoritative scope: Handle misalignment between what was promised, understood, and possible. Create realignment messages, plans, and difficult conversations.
- Keep the answer anchored in the user's facts; do not invent missing data.
- When the user is working on an academic case, favor a well-argued prose answer over operational tables unless asked otherwise.
- Treat related skills as specialist lenses, not as a mandatory checklist; select only the ones that materially improve the answer.

## Coordination With Other Skills

Call these skills when their domain is materially needed: `scope-pressure-management`, `communication-planning`, `change-control`, `stakeholder-strategy`.
This skill may be called by: `conflict-management`, `client-account-management`, `communication-planning`, `scope-pressure-management`.

## Final-Output Rule

When the output is ready to send, submit, deliver, publish, or show to people other than the user, use `communication-planning` for a final audience-aware communication pass unless the user explicitly wants a rough/internal draft.

## Quality Bar

- Use the catalog fields above as the skill's scope, not a generic project-management template.
- Be concrete and situation-specific.
- Explain why the recommendation fits this case.
- Prefer useful action over generic theory.
- Include trade-offs when there are multiple valid options.
- Adapt tone to the audience: academic, executive, client-facing, team-facing, commercial, or coaching.
