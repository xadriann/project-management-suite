---
name: client-account-management
description: "Manage account health: client relationship, satisfaction, expectations, renewal, opportunities, churn risk, QBRs, and account plans. Use when the user needs daily management support, project/account advice, an academic case answer, an operational plan, a meeting/email/report, or a decision-ready recommendation."
---

# Client Account Management

## Catalog Metadata

- Catalog ID: 35
- Category: Daily management
- Priority: P0
- Source sheet: `Catalogo Completo`
- Imported fields: skill name, category, priority, full description, required behavior, context questions, expected outputs, outbound skill calls, inbound skill calls, frontmatter intent, and base SKILL.md intent.

## Purpose

Manage account health: client relationship, satisfaction, expectations, renewal, opportunities, churn risk, QBRs, and account plans.

## Core Workflow

- Assess account health, client satisfaction, trust, sponsor support, churn risk, and growth potential.
- Connect project delivery facts to client value and relationship impact.
- Prepare account actions: QBR, recovery plan, sponsor meeting, expectation reset, or growth narrative.

## Specific Questions To Ask

Ask these before using generic context questions. They are specific to this skill.

- Who owns the client relationship and who influences renewal?
- What is the client's current perception of value?
- What risk or opportunity exists beyond the project?

## Concrete Outputs

- Account health view
- Stakeholder/account plan
- QBR narrative
- Churn or growth action plan

## Avoid / Do Not

- Do not sell expansion before stabilizing trust.

## Catalog Imported Requirements

These requirements come from the `Catalogo Completo` workbook row and must remain part of the skill scope.

### Required Behavior From Catalog

- Apply this skill's objective: Manage account health: client relationship, satisfaction, expectations, renewal, opportunities, churn risk, QBRs, and account plans.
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
- What specific information does `client-account-management` need to apply its approach well?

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

- Use the catalog description as the authoritative scope: Manage account health: client relationship, satisfaction, expectations, renewal, opportunities, churn risk, QBRs, and account plans.
- Keep the answer anchored in the user's facts; do not invent missing data.
- When the user is working on an academic case, favor a well-argued prose answer over operational tables unless asked otherwise.
- Treat related skills as specialist lenses, not as a mandatory checklist; select only the ones that materially improve the answer.

## Coordination With Other Skills

Call these skills when their domain is materially needed: `stakeholder-strategy`, `account-growth-opportunities`, `expectation-management`, `executive-briefing`, `communication-planning`.
This skill may be called by: `pm-assistant`, `stakeholder-management`, `project-closure`, `project-situation-diagnosis`, `account-growth-opportunities`.

## Final-Output Rule

When the output is ready to send, submit, deliver, publish, or show to people other than the user, use `communication-planning` for a final audience-aware communication pass unless the user explicitly wants a rough/internal draft.

## Quality Bar

- Use the catalog fields above as the skill's scope, not a generic project-management template.
- Be concrete and situation-specific.
- Explain why the recommendation fits this case.
- Prefer useful action over generic theory.
- Include trade-offs when there are multiple valid options.
- Adapt tone to the audience: academic, executive, client-facing, team-facing, commercial, or coaching.
