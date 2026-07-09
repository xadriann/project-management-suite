---
name: release-planning
description: "Connect backlog, roadmap, capacity, dates, dependencies, and release strategy. Use when the user needs agile support, project/account advice, an academic case answer, an operational plan, a meeting/email/report, or a decision-ready recommendation."
---

# Release Planning

## Catalog Metadata

- Catalog ID: 24
- Category: Agile
- Priority: P1
- Source sheet: `Catalogo Completo`
- Imported fields: skill name, category, priority, full description, required behavior, context questions, expected outputs, outbound skill calls, inbound skill calls, frontmatter intent, and base SKILL.md intent.

## Purpose

Connect backlog, roadmap, capacity, dates, dependencies, and release strategy.

## Core Workflow

- Connect roadmap goals, backlog scope, capacity, dependencies, risks, and release dates.
- Define release slices, MVP/MMP boundaries, acceptance, rollout, and rollback considerations.
- Show trade-offs between date, scope, quality, and risk.

## Specific Questions To Ask

Ask these before using generic context questions. They are specific to this skill.

- What must be in the release versus can follow later?
- What dependencies or approvals constrain the release date?
- What rollout and support risks exist?

## Concrete Outputs

- Release plan
- Scope/date trade-off
- Dependency map
- Rollout readiness

## Avoid / Do Not

- Do not promise a release date without capacity and dependency assumptions.

## Catalog Imported Requirements

These requirements come from the `Catalogo Completo` workbook row and must remain part of the skill scope.

### Required Behavior From Catalog

- Apply this skill's objective: Connect backlog, roadmap, capacity, dates, dependencies, and release strategy.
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
- What specific information does `release-planning` need to apply its approach well?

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

- Use the catalog description as the authoritative scope: Connect backlog, roadmap, capacity, dates, dependencies, and release strategy.
- Keep the answer anchored in the user's facts; do not invent missing data.
- When the user is working on an academic case, favor a well-argued prose answer over operational tables unless asked otherwise.
- Treat related skills as specialist lenses, not as a mandatory checklist; select only the ones that materially improve the answer.

## Coordination With Other Skills

Call these skills when their domain is materially needed: `product-backlog-management`, `agile-metrics`, `stakeholder-management`, `change-control`.
This skill may be called by: `agile-product-discovery`, `product-backlog-management`, `sprint-review-demo`, `hybrid-project-management`.

## Final-Output Rule

When the output is ready to send, submit, deliver, publish, or show to people other than the user, use `communication-planning` for a final audience-aware communication pass unless the user explicitly wants a rough/internal draft.

## Quality Bar

- Use the catalog fields above as the skill's scope, not a generic project-management template.
- Be concrete and situation-specific.
- Explain why the recommendation fits this case.
- Prefer useful action over generic theory.
- Include trade-offs when there are multiple valid options.
- Adapt tone to the audience: academic, executive, client-facing, team-facing, commercial, or coaching.
