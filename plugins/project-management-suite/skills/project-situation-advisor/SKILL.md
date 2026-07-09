---
name: project-situation-advisor
description: "Main entry point for any real project, account, team, stakeholder, delivery, conflict, or academic case situation. It diagnoses the domains involved, asks for missing context, calls the relevant specialist skills, and returns an integrated answer. Use when the user asks for orchestration support, project/account advice, an academic case answer, an operational plan, a meeting/email/report, or a decision-ready recommendation."
---

# project-situation-advisor

## Purpose

Main entry point for any real project, account, team, stakeholder, delivery, conflict, or academic case situation. It diagnoses the domains involved, asks for missing context, calls the relevant specialist skills, and returns an integrated answer.

## Workflow

- Clarify the user's desired output: diagnosis, strategy, plan, matrix, meeting agenda, email, report, executive brief, academic answer, or coaching.
- Gather enough context before recommending. Ask focused questions when missing information could change the answer.
- Separate confirmed facts, interpretations, assumptions, symptoms, root causes, impacts, risks, and decisions needed.
- Apply the relevant project-management, agile, waterfall, account-management, leadership, or communication concepts.
- Produce a practical answer with clear next steps, owners or responsible roles, timing, and follow-up.
- State assumptions explicitly and avoid inventing facts.

## Context Questions

Ask as many of these as needed:

- What situation are we trying to resolve, and what output do you need?
- Who are the actors involved, what do they want, and who can decide?
- Which facts are confirmed, and which points are assumptions or perceptions?
- What is the impact on scope, schedule, cost, quality, team, client, account health, or reputation?
- What constraints apply: contract, budget, timing, politics, methodology, authority, or available resources?
- What extra context would materially change the recommendation for project-situation-advisor?

## Expected Outputs

- Specialist skills selected
- Integrated cross-domain response
- Structured diagnosis
- Open questions and explicit assumptions
- Options and trade-offs
- Recommended approach
- Concrete action plan
- Risks, owners, and follow-up

## Coordination With Other Skills

Call these skills when their domain is needed: project-situation-diagnosis, pm-case-solver, conflict-management, stakeholder-strategy, team-management, quality-management, communication-planning, client-account-management, delivery-recovery-plan, executive-briefing, humanize-writing.
This skill normally acts as an entry point or standalone capability.

## Final-Output Rule
When the output is ready to send, submit, deliver, publish, or show to people other than the user, call `humanize-writing` for a final audience-aware polish unless the user explicitly wants a rough/internal draft.

## Quality Bar

- Be concrete and situation-specific.
- Explain why the recommendation fits this case.
- Prefer useful action over generic theory.
- Include trade-offs when there are multiple valid options.
- Adapt tone to the audience: academic, executive, client-facing, team-facing, commercial, or coaching.
