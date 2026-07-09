---
name: procurement-vendor-management
description: "Manage vendors through RFPs, evaluation, contracts, SLAs, deliverables, tracking, and acceptance. Use when the user needs waterfall support, project/account advice, an academic case answer, an operational plan, a meeting/email/report, or a decision-ready recommendation."
---

# Procurement Vendor Management

## Catalog Metadata

- Catalog ID: 16
- Category: Waterfall
- Priority: P1
- Source sheet: `Catalogo Completo`
- Imported fields: skill name, category, priority, full description, required behavior, context questions, expected outputs, outbound skill calls, inbound skill calls, frontmatter intent, and base SKILL.md intent.

## Purpose

Manage vendors through RFPs, evaluation, contracts, SLAs, deliverables, tracking, and acceptance.

## Core Workflow

- Define procurement need, selection criteria, RFP/RFQ content, and vendor evaluation model.
- Track vendor deliverables, SLAs, contractual obligations, risks, and acceptance.
- Prepare corrective action or escalation when vendor performance threatens project outcomes.

## Specific Questions To Ask

Ask these before using generic context questions. They are specific to this skill.

- What contract, SLA, or statement of work governs the vendor?
- Which vendor deliverable is late, low quality, or disputed?
- What leverage exists: acceptance, payment, penalties, escalation, or replacement?

## Concrete Outputs

- RFP/RFQ outline
- Vendor scorecard
- SLA tracker
- Vendor corrective action plan

## Avoid / Do Not

- Do not manage vendor problems only informally; preserve evidence and contractual traceability.

## Catalog Imported Requirements

These requirements come from the `Catalogo Completo` workbook row and must remain part of the skill scope.

### Required Behavior From Catalog

- Apply this skill's objective: Manage vendors through RFPs, evaluation, contracts, SLAs, deliverables, tracking, and acceptance.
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
- What specific information does `procurement-vendor-management` need to apply its approach well?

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

- Use the catalog description as the authoritative scope: Manage vendors through RFPs, evaluation, contracts, SLAs, deliverables, tracking, and acceptance.
- Keep the answer anchored in the user's facts; do not invent missing data.
- When the user is working on an academic case, favor a well-argued prose answer over operational tables unless asked otherwise.
- Treat related skills as specialist lenses, not as a mandatory checklist; select only the ones that materially improve the answer.

## Coordination With Other Skills

Call these skills when their domain is materially needed: `vendor-partner-management`, `risk-issue-management`, `project-governance`.
This skill may be called by: `vendor-partner-management`.

## Final-Output Rule

When the output is ready to send, submit, deliver, publish, or show to people other than the user, use `communication-planning` for a final audience-aware communication pass unless the user explicitly wants a rough/internal draft.

## Quality Bar

- Use the catalog fields above as the skill's scope, not a generic project-management template.
- Be concrete and situation-specific.
- Explain why the recommendation fits this case.
- Prefer useful action over generic theory.
- Include trade-offs when there are multiple valid options.
- Adapt tone to the audience: academic, executive, client-facing, team-facing, commercial, or coaching.
