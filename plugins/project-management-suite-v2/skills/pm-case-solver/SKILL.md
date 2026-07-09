---
name: pm-case-solver
description: "Solve practical master's-level cases, exams, and assignments about project management, agile, waterfall, quality, stakeholders, teams, conflicts, accounts, governance, or leadership with an academic structure and case-based justification. Use when the user needs academic support, project/account advice, an academic case answer, an operational plan, a meeting/email/report, or a decision-ready recommendation."
---

# PM Case Solver

## Catalog Metadata

- Catalog ID: 2
- Category: Academic
- Priority: P0
- Source sheet: `Catalogo Completo`
- Imported fields: skill name, category, priority, full description, required behavior, context questions, expected outputs, outbound skill calls, inbound skill calls, frontmatter intent, and base SKILL.md intent.

## Purpose

Solve practical master's-level cases, exams, and assignments about project management, agile, waterfall, quality, stakeholders, teams, conflicts, accounts, governance, or leadership with an academic structure and case-based justification.

## Core Workflow

- Extract the case facts, numerical data, actors, tensions, and the exact question verb.
- Identify the academic concepts that fit the case and reject concepts that are only loosely related.
- Build the answer in prose: thesis, case evidence, concept application, justification, and conclusion.
- When several activities are listed, explain how each contributes to the requested criterion.
- If the user provided a draft, critique it before rewriting.

## Specific Questions To Ask

Ask these before using generic context questions. They are specific to this skill.

- Do you want a guided explanation or a final answer ready to submit?
- Is there a required framework, rubric, word count, or course topic?
- Should the tone be academic, concise exam-style, or more professional?

## Concrete Outputs

- Case evidence map
- Applicable concepts
- Final academic answer
- Improvement notes for the user's draft

## Avoid / Do Not

- Do not produce bullet-heavy operational checklists unless requested.
- Do not invent company names, acceptance facts, or missing outcomes.

## Catalog Imported Requirements

These requirements come from the `Catalogo Completo` workbook row and must remain part of the skill scope.

### Required Behavior From Catalog

- Apply this skill's objective: Solve practical master's-level cases, exams, and assignments about project management, agile, waterfall, quality, stakeholders, teams, conflicts, accounts, governance, or leadership with an academic structure and case-based justification.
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
- What specific information does `pm-case-solver` need to apply its approach well?

### Expected Outputs From Catalog

- Academically written answer
- Theoretical justification
- Diagnosis
- Open questions
- Options
- Recommendation
- Action plan
- Risks and follow-up

## Additional Skill-Specific Guidance

- Use the catalog description as the authoritative scope: Solve practical master's-level cases, exams, and assignments about project management, agile, waterfall, quality, stakeholders, teams, conflicts, accounts, governance, or leadership with an academic structure and case-based justification.
- Keep the answer anchored in the user's facts; do not invent missing data.
- When the user is working on an academic case, favor a well-argued prose answer over operational tables unless asked otherwise.
- Treat related skills as specialist lenses, not as a mandatory checklist; select only the ones that materially improve the answer.
- For case-study prompts, identify the exact verb in the question: analyze, justify, compare, propose, evaluate, or decide.
- Build the answer from case evidence plus project-management concepts; avoid generic textbook lists disconnected from the scenario.

## Coordination With Other Skills

Call these skills when their domain is materially needed: `project-situation-diagnosis`, `quality-management`, `stakeholder-strategy`, `team-management`, `conflict-management`, `project-closure`, `communication-planning`.
This skill may be called by: `pm-assistant`.

## Final-Output Rule

When the output is ready to send, submit, deliver, publish, or show to people other than the user, use `communication-planning` for a final audience-aware communication pass unless the user explicitly wants a rough/internal draft.

## Quality Bar

- Use the catalog fields above as the skill's scope, not a generic project-management template.
- Be concrete and situation-specific.
- Explain why the recommendation fits this case.
- Prefer useful action over generic theory.
- Include trade-offs when there are multiple valid options.
- Adapt tone to the audience: academic, executive, client-facing, team-facing, commercial, or coaching.
