---
name: business-it-alignment
description: "Align business and IT: translate needs, detect misunderstandings, structure agreements, and connect technical goals to business value. Use when the user needs daily management support, project/account advice, an academic case answer, an operational plan, a meeting/email/report, or a decision-ready recommendation."
---

# business-it-alignment

## Catalog Metadata

- Catalog ID: 45
- Category: Daily management
- Priority: P1
- Source sheet: `Catalogo Completo`
- Imported fields: skill name, category, priority, full description, required behavior, context questions, expected outputs, outbound skill calls, inbound skill calls, frontmatter intent, and base SKILL.md intent.

## Purpose

Align business and IT: translate needs, detect misunderstandings, structure agreements, and connect technical goals to business value.

## Core Workflow

- Translate business goals into technical implications and technical constraints into business impact.
- Identify misunderstandings, vocabulary gaps, decision gaps, and ownership gaps.
- Create shared success criteria and agreements.

## Specific Questions To Ask

Ask these before using generic context questions. They are specific to this skill.

- What business outcome is IT trying to enable?
- What technical constraint is business underestimating?
- What shared definition of success is missing?

## Concrete Outputs

- Business/IT alignment diagnosis
- Shared success criteria
- Translation notes
- Agreement plan

## Avoid / Do Not

- Do not frame business and IT as opponents; identify the missing shared model.

## Catalog Imported Requirements

These requirements come from the `Catalogo Completo` workbook row and must remain part of the skill scope.

### Required Behavior From Catalog

- Apply this skill's objective: Align business and IT: translate needs, detect misunderstandings, structure agreements, and connect technical goals to business value.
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
- What specific information does `business-it-alignment` need to apply its approach well?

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

- Use the catalog description as the authoritative scope: Align business and IT: translate needs, detect misunderstandings, structure agreements, and connect technical goals to business value.
- Keep the answer anchored in the user's facts; do not invent missing data.
- When the user is working on an academic case, favor a well-argued prose answer over operational tables unless asked otherwise.
- Treat related skills as specialist lenses, not as a mandatory checklist; select only the ones that materially improve the answer.

## Coordination With Other Skills

Call these skills when their domain is needed: stakeholder-strategy, waterfall-requirements, agile-product-discovery, communication-planning.
This skill may be called by: waterfall-requirements, agile-product-discovery, portfolio-prioritization, account-growth-opportunities.

## Final-Output Rule

When the output is ready to send, submit, deliver, publish, or show to people other than the user, call `humanize-writing` for a final audience-aware polish unless the user explicitly wants a rough/internal draft.

## Quality Bar

- Use the catalog fields above as the skill's scope, not a generic project-management template.
- Be concrete and situation-specific.
- Explain why the recommendation fits this case.
- Prefer useful action over generic theory.
- Include trade-offs when there are multiple valid options.
- Adapt tone to the audience: academic, executive, client-facing, team-facing, commercial, or coaching.
