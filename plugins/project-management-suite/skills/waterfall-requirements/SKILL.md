---
name: waterfall-requirements
description: "Structure functional and non-functional requirements, traceability, acceptance criteria, and business validation. Use when the user needs waterfall support, project/account advice, an academic case answer, an operational plan, a meeting/email/report, or a decision-ready recommendation."
---

# waterfall-requirements

## Catalog Metadata

- Catalog ID: 12
- Category: Waterfall
- Priority: P0
- Source sheet: `Catalogo Completo`
- Imported fields: skill name, category, priority, full description, required behavior, context questions, expected outputs, outbound skill calls, inbound skill calls, frontmatter intent, and base SKILL.md intent.

## Purpose

Structure functional and non-functional requirements, traceability, acceptance criteria, and business validation.

## Core Workflow

- Separate functional, non-functional, regulatory, integration, data, reporting, and operational requirements.
- Define acceptance criteria and trace each requirement to design, build, test, and sign-off.
- Resolve ambiguity with business validation before design/build begins.

## Specific Questions To Ask

Ask these before using generic context questions. They are specific to this skill.

- Which requirement type is this: functional, non-functional, integration, data, or operational?
- How will the customer validate it?
- What downstream design, test, or acceptance item depends on it?

## Concrete Outputs

- Requirements register
- Acceptance criteria
- Traceability matrix
- Validation questions

## Avoid / Do Not

- Do not allow ambiguous requirements to enter construction without owner and acceptance criteria.

## Catalog Imported Requirements

These requirements come from the `Catalogo Completo` workbook row and must remain part of the skill scope.

### Required Behavior From Catalog

- Apply this skill's objective: Structure functional and non-functional requirements, traceability, acceptance criteria, and business validation.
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
- What specific information does `waterfall-requirements` need to apply its approach well?

### Expected Outputs From Catalog

- Waterfall deliverable
- Required gate or approval
- Diagnosis
- Open questions
- Options
- Recommendation
- Action plan
- Risks and follow-up

## Additional Skill-Specific Guidance

- Use the catalog description as the authoritative scope: Structure functional and non-functional requirements, traceability, acceptance criteria, and business validation.
- Keep the answer anchored in the user's facts; do not invent missing data.
- When the user is working on an academic case, favor a well-argued prose answer over operational tables unless asked otherwise.
- Treat related skills as specialist lenses, not as a mandatory checklist; select only the ones that materially improve the answer.

## Coordination With Other Skills

Call these skills when their domain is needed: quality-management, business-it-alignment, change-control, wbs-scope-management.
This skill may be called by: quality-acceptance-management, quality-management, business-it-alignment.

## Final-Output Rule

When the output is ready to send, submit, deliver, publish, or show to people other than the user, call `humanize-writing` for a final audience-aware polish unless the user explicitly wants a rough/internal draft.

## Quality Bar

- Use the catalog fields above as the skill's scope, not a generic project-management template.
- Be concrete and situation-specific.
- Explain why the recommendation fits this case.
- Prefer useful action over generic theory.
- Include trade-offs when there are multiple valid options.
- Adapt tone to the audience: academic, executive, client-facing, team-facing, commercial, or coaching.
