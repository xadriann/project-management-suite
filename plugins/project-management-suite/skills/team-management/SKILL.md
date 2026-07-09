---
name: team-management
description: "Manage the project team: roles, responsibilities, workload, motivation, performance, autonomy, internal dependencies, and collaboration dynamics. Use when the user needs daily management support, project/account advice, an academic case answer, an operational plan, a meeting/email/report, or a decision-ready recommendation."
---

# team-management

## Catalog Metadata

- Catalog ID: 33
- Category: Daily management
- Priority: P0
- Source sheet: `Catalogo Completo`
- Imported fields: skill name, category, priority, full description, required behavior, context questions, expected outputs, outbound skill calls, inbound skill calls, frontmatter intent, and base SKILL.md intent.

## Purpose

Manage the project team: roles, responsibilities, workload, motivation, performance, autonomy, internal dependencies, and collaboration dynamics.

## Core Workflow

- Diagnose team maturity, roles, workload, motivation, trust, dependencies, and collaboration patterns.
- Clarify responsibilities and working agreements.
- Design interventions for storming, overload, silos, conflict, or low accountability.

## Specific Questions To Ask

Ask these before using generic context questions. They are specific to this skill.

- What team behavior is hurting delivery?
- Are roles unclear or workloads unrealistic?
- Which dependencies create friction?

## Concrete Outputs

- Team diagnosis
- RACI/role clarification
- Working agreements
- Team action plan

## Avoid / Do Not

- Do not label people as the problem before checking system and role issues.

## Catalog Imported Requirements

These requirements come from the `Catalogo Completo` workbook row and must remain part of the skill scope.

### Required Behavior From Catalog

- Apply this skill's objective: Manage the project team: roles, responsibilities, workload, motivation, performance, autonomy, internal dependencies, and collaboration dynamics.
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
- What specific information does `team-management` need to apply its approach well?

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

- Use the catalog description as the authoritative scope: Manage the project team: roles, responsibilities, workload, motivation, performance, autonomy, internal dependencies, and collaboration dynamics.
- Keep the answer anchored in the user's facts; do not invent missing data.
- When the user is working on an academic case, favor a well-argued prose answer over operational tables unless asked otherwise.
- Treat related skills as specialist lenses, not as a mandatory checklist; select only the ones that materially improve the answer.

## Coordination With Other Skills

Call these skills when their domain is needed: conflict-management, meeting-facilitation, project-governance, retrospective-facilitator.
This skill may be called by: project-situation-advisor, pm-case-solver, sprint-planning, daily-scrum-support, retrospective-facilitator, agile-metrics, project-situation-diagnosis, quality-management, conflict-management.

## Final-Output Rule

When the output is ready to send, submit, deliver, publish, or show to people other than the user, call `humanize-writing` for a final audience-aware polish unless the user explicitly wants a rough/internal draft.

## Quality Bar

- Use the catalog fields above as the skill's scope, not a generic project-management template.
- Be concrete and situation-specific.
- Explain why the recommendation fits this case.
- Prefer useful action over generic theory.
- Include trade-offs when there are multiple valid options.
- Adapt tone to the audience: academic, executive, client-facing, team-facing, commercial, or coaching.
