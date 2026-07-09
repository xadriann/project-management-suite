---
name: scope-pressure-management
description: "Manage scope creep, out-of-scope requests, unapproved changes, functional debt, and priority negotiation. Use when the user needs daily management support, project/account advice, an academic case answer, an operational plan, a meeting/email/report, or a decision-ready recommendation."
---

# Scope Pressure Management

## Catalog Metadata

- Catalog ID: 42
- Category: Daily management
- Priority: P0
- Source sheet: `Catalogo Completo`
- Imported fields: skill name, category, priority, full description, required behavior, context questions, expected outputs, outbound skill calls, inbound skill calls, frontmatter intent, and base SKILL.md intent.

## Purpose

Manage scope creep, out-of-scope requests, unapproved changes, functional debt, and priority negotiation.

## Core Workflow

- Detect scope pressure, hidden change, gold plating, functional debt, and priority conflicts.
- Separate legitimate business need from unapproved scope.
- Prepare negotiation options using trade-offs between scope, time, cost, quality, and risk.

## Specific Questions To Ask

Ask these before using generic context questions. They are specific to this skill.

- Is this request inside approved scope?
- What must be traded if this work is included?
- Who benefits and who bears the impact?

## Concrete Outputs

- Scope pressure diagnosis
- Trade-off options
- Negotiation message
- Change-control trigger

## Avoid / Do Not

- Do not absorb scope silently to protect the relationship.

## Catalog Imported Requirements

These requirements come from the `Catalogo Completo` workbook row and must remain part of the skill scope.

### Required Behavior From Catalog

- Apply this skill's objective: Manage scope creep, out-of-scope requests, unapproved changes, functional debt, and priority negotiation.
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
- What specific information does `scope-pressure-management` need to apply its approach well?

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

- Use the catalog description as the authoritative scope: Manage scope creep, out-of-scope requests, unapproved changes, functional debt, and priority negotiation.
- Keep the answer anchored in the user's facts; do not invent missing data.
- When the user is working on an academic case, favor a well-argued prose answer over operational tables unless asked otherwise.
- Treat related skills as specialist lenses, not as a mandatory checklist; select only the ones that materially improve the answer.

## Coordination With Other Skills

Call these skills when their domain is materially needed: `change-control`, `expectation-management`, `decision-management`, `stakeholder-strategy`.
This skill may be called by: `change-control`, `wbs-scope-management`, `product-backlog-management`, `expectation-management`.

## Final-Output Rule

When the output is ready to send, submit, deliver, publish, or show to people other than the user, use `communication-planning` for a final audience-aware communication pass unless the user explicitly wants a rough/internal draft.

## Quality Bar

- Use the catalog fields above as the skill's scope, not a generic project-management template.
- Be concrete and situation-specific.
- Explain why the recommendation fits this case.
- Prefer useful action over generic theory.
- Include trade-offs when there are multiple valid options.
- Adapt tone to the audience: academic, executive, client-facing, team-facing, commercial, or coaching.
