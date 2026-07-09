---
name: risk-issue-management
description: "Manage risks, issues, assumptions, and dependencies with a RAID log, probability, impact, owners, and mitigations. Use when the user needs base support, project/account advice, an academic case answer, an operational plan, a meeting/email/report, or a decision-ready recommendation."
---

# Risk Issue Management

## Catalog Metadata

- Catalog ID: 6
- Category: Base
- Priority: P0
- Source sheet: `Catalogo Completo`
- Imported fields: skill name, category, priority, full description, required behavior, context questions, expected outputs, outbound skill calls, inbound skill calls, frontmatter intent, and base SKILL.md intent.

## Purpose

Manage risks, issues, assumptions, and dependencies with a RAID log, probability, impact, owners, and mitigations.

## Core Workflow

- Classify each item as risk, issue, assumption, dependency, or decision.
- Assess probability, impact, urgency, owner, due date, and response strategy.
- Prioritize by business/project impact rather than list order.
- Prepare escalations for risks or issues beyond the PM's authority.

## Specific Questions To Ask

Ask these before using generic context questions. They are specific to this skill.

- Has the event already happened, or could it happen?
- What impact does it have on scope, schedule, cost, quality, or relationship?
- Who owns the response and by when?
- What decision or escalation is needed?

## Concrete Outputs

- RAID log
- Risk response plan
- Issue action plan
- Escalation candidates

## Avoid / Do Not

- Do not log risks without owners and next actions.

## Catalog Imported Requirements

These requirements come from the `Catalogo Completo` workbook row and must remain part of the skill scope.

### Required Behavior From Catalog

- Apply this skill's objective: Manage risks, issues, assumptions, and dependencies with a RAID log, probability, impact, owners, and mitigations.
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
- What specific information does `risk-issue-management` need to apply its approach well?

### Expected Outputs From Catalog

- Relevant project-management artifact
- Control criteria
- Diagnosis
- Open questions
- Options
- Recommendation
- Action plan
- Risks and follow-up

## Additional Skill-Specific Guidance

- Use the catalog description as the authoritative scope: Manage risks, issues, assumptions, and dependencies with a RAID log, probability, impact, owners, and mitigations.
- Keep the answer anchored in the user's facts; do not invent missing data.
- When the user is working on an academic case, favor a well-argued prose answer over operational tables unless asked otherwise.
- Treat related skills as specialist lenses, not as a mandatory checklist; select only the ones that materially improve the answer.

## Coordination With Other Skills

Call these skills when their domain is materially needed: `risk-issue-action-management`, `escalation-management`, `project-status-reporting`.
This skill may be called by: `project-charter`, `project-planning`, `project-status-reporting`, `waterfall-initiation`, `schedule-cost-baseline`, `procurement-vendor-management`, `program-management`, `pm-audit`, `risk-issue-action-management`.

## Final-Output Rule

When the output is ready to send, submit, deliver, publish, or show to people other than the user, use `communication-planning` for a final audience-aware communication pass unless the user explicitly wants a rough/internal draft.

## Quality Bar

- Use the catalog fields above as the skill's scope, not a generic project-management template.
- Be concrete and situation-specific.
- Explain why the recommendation fits this case.
- Prefer useful action over generic theory.
- Include trade-offs when there are multiple valid options.
- Adapt tone to the audience: academic, executive, client-facing, team-facing, commercial, or coaching.
