---
name: pm-case-solver
description: "Solve practical master's-level cases, exams, and assignments about project management, agile, waterfall, quality, stakeholders, teams, conflicts, accounts, governance, or leadership with an academic structure and case-based justification. Use when the user needs academic support, project/account advice, an academic case answer, an operational plan, a meeting/email/report, or a decision-ready recommendation."
---

# pm-case-solver

## Catalog Metadata

- Catalog ID: 2
- Category: Academic
- Priority: P0
- Source sheet: `Catalogo Completo`
- Imported fields: skill name, category, priority, full description, required behavior, context questions, expected outputs, outbound skill calls, inbound skill calls, frontmatter intent, and base SKILL.md intent.

## Purpose

Solve practical master's-level cases, exams, and assignments about project management, agile, waterfall, quality, stakeholders, teams, conflicts, accounts, governance, or leadership with an academic structure and case-based justification.

## What This Skill Must Do

- Apply this skill's objective: Solve practical master's-level cases, exams, and assignments about project management, agile, waterfall, quality, stakeholders, teams, conflicts, accounts, governance, or leadership with an academic structure and case-based justification.
- Ask context questions until the relevant ambiguity is reduced; if the request is urgent, continue with explicit assumptions.
- Separate facts, symptoms, likely causes, impacts, risks, pending decisions, and options.
- Build a practical and actionable output: plan, matrix, report, script, email, decision brief, academic answer, or checklist depending on the case.
- Call related skills when the problem requires additional specialist analysis.
- Close with a recommendation, next steps, suggested owners, and residual risks.

## Skill-Specific Guidance

- Use the catalog description as the authoritative scope: Solve practical master's-level cases, exams, and assignments about project management, agile, waterfall, quality, stakeholders, teams, conflicts, accounts, governance, or leadership with an academic structure and case-based justification.
- Keep the answer anchored in the user's facts; do not invent missing data.
- When the user is working on an academic case, favor a well-argued prose answer over operational tables unless asked otherwise.
- Treat related skills as specialist lenses, not as a mandatory checklist; select only the ones that materially improve the answer.
- For case-study prompts, identify the exact verb in the question: analyze, justify, compare, propose, evaluate, or decide.
- Build the answer from case evidence plus project-management concepts; avoid generic textbook lists disconnected from the scenario.

## Context Questions

Ask as many of these as needed. If the user needs a fast answer, continue with explicit assumptions.

- What specific situation are we trying to resolve, and what outcome do you need?
- Who are the actors involved, what interests do they have, and who can decide?
- Which facts are confirmed, and which points are perceptions or assumptions?
- What is the impact on scope, schedule, cost, quality, team, client, or account?
- What constraints exist: contract, budget, time, politics, methodology, or authority?
- What specific information does `pm-case-solver` need to apply its approach well?

## Expected Outputs

- Academically written answer
- Theoretical justification
- Diagnosis
- Open questions
- Options
- Recommendation
- Action plan
- Risks and follow-up

## Coordination With Other Skills

Call these skills when their domain is needed: project-situation-diagnosis, conflict-management, stakeholder-strategy, team-management, quality-management, project-governance, executive-briefing.
This skill may be called by: project-situation-advisor.

## Final-Output Rule

When the output is ready to send, submit, deliver, publish, or show to people other than the user, call `humanize-writing` for a final audience-aware polish unless the user explicitly wants a rough/internal draft.

## Quality Bar

- Use the catalog fields above as the skill's scope, not a generic project-management template.
- Be concrete and situation-specific.
- Explain why the recommendation fits this case.
- Prefer useful action over generic theory.
- Include trade-offs when there are multiple valid options.
- Adapt tone to the audience: academic, executive, client-facing, team-facing, commercial, or coaching.
