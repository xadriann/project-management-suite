# Project Management Suite V2 Build Plan

## Goal

Rebuild the suite from scratch instead of regenerating many similar skills. V2 should feel like a practical senior project/account advisor that can also produce strong academic case answers.

## Principles

- Start from realistic use cases before creating skills.
- Keep each skill narrow, opinionated, and testable.
- Prefer fewer high-quality skills over a large catalog.
- Use `skill-creator` for every new skill scaffold and validation.
- Give each skill its own `agents/openai.yaml`.
- Put detailed examples, rubrics, and templates in `references/` instead of bloating `SKILL.md`.
- Forward-test important skills with realistic prompts before treating them as ready.

## Proposed V2 Core

1. `project-situation-router`: classify the user's situation, ask only useful context questions, and route to the right specialist skill.
2. `pm-case-answerer`: produce academic case-study answers with theory, case evidence, justification, and polished prose.
3. `delivery-diagnosis`: diagnose delivery, scope, schedule, cost, quality, risk, and governance problems.
4. `stakeholder-account-strategy`: handle stakeholder resistance, executive influence, client/account health, churn, QBRs, and growth opportunities.
5. `team-conflict-coach`: handle team dynamics, Tuckman stages, role clarity, workload, motivation, conflict, and mediation.
6. `meeting-message-builder`: prepare steering committees, difficult conversations, escalations, emails, executive briefs, and client updates.
7. `humanize-writing`: final pass for anything that will be sent, submitted, delivered, or shown to someone else.

## First Test Cases

- ERP project with senior developers, functional analysts, CFO resistance, and team storming.
- InventoryMax project closure with pending documentation, lessons learned, client final report, and resource release.
- Red project recovery with scope creep, delayed legacy integration, low client trust, and budget pressure.
- Agile team with unstable sprint commitments, unclear Definition of Ready, and poor stakeholder feedback loops.

## Build Order

1. Created `humanize-writing` because other skills will call it.
2. Created `pm-case-answerer` with case-answer reference patterns.
3. Created `project-situation-router` with explicit routing rules.
4. Created the four operational specialist skills: `delivery-diagnosis`, `stakeholder-account-strategy`, `team-conflict-coach`, and `meeting-message-builder`.
5. Added references/templates only where repeated output needs consistency.
6. Validated every skill and the plugin before pushing.

## Current V2 Skill Set

- `project-situation-router`
- `pm-case-answerer`
- `delivery-diagnosis`
- `stakeholder-account-strategy`
- `team-conflict-coach`
- `meeting-message-builder`
- `humanize-writing`
