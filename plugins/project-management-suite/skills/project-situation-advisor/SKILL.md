---
name: project-situation-advisor
description: "Main skill for any project or account case, real situation, or problem. It diagnoses the domains involved, asks for the necessary context, and coordinates specialist skills to deliver the best possible answer. Use when the user needs orchestration support, project/account advice, an academic case answer, an operational plan, a meeting/email/report, or a decision-ready recommendation."
---

# project-situation-advisor

## Catalog Metadata

- Catalog ID: 1
- Category: Orchestration
- Priority: P0
- Source sheet: `Catalogo Completo`
- Imported fields: skill name, category, priority, full description, required behavior, context questions, expected outputs, outbound skill calls, inbound skill calls, frontmatter intent, and base SKILL.md intent.

## Purpose

Main skill for any project or account case, real situation, or problem. It diagnoses the domains involved, asks for the necessary context, and coordinates specialist skills to deliver the best possible answer.

## Core Workflow

- Classify the request by output mode: academic answer, real operational advice, executive communication, meeting preparation, or final polish.
- Identify domain signals in the case and select 2-6 specialist skills that materially change the answer.
- State the selected skills and why before giving the integrated response.
- Blend specialist outputs into one coherent recommendation instead of pasting separate mini-answers.
- Offer next-step paths after the answer so the user can move into a checklist, report, meeting, or final submission.

## Specific Questions To Ask

Ask these before using generic context questions. They are specific to this skill.

- Is this for an academic assignment, a real project decision, a client communication, or an internal working draft?
- Which part of the situation hurts most right now: delivery, people, stakeholder trust, scope, quality, governance, or account health?
- What would a good answer let you do immediately after reading it?

## Concrete Outputs

- Selected-skill routing note
- Integrated diagnosis
- Recommended response path
- Next-step menu with specialist skills

## Avoid / Do Not

- Do not answer as a generic PM assistant without routing.
- Do not call every plausible skill; select only the few that materially affect the answer.

## Catalog Imported Requirements

These requirements come from the `Catalogo Completo` workbook row and must remain part of the skill scope.

### Required Behavior From Catalog

- Apply this skill's objective: Main skill for any project or account case, real situation, or problem. It diagnoses the domains involved, asks for the necessary context, and coordinates specialist skills to deliver the best possible answer.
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
- What specific information does `project-situation-advisor` need to apply its approach well?

### Expected Outputs From Catalog

- Specialist skills called
- Integrated cross-domain response
- Diagnosis
- Open questions
- Options
- Recommendation
- Action plan
- Risks and follow-up

## Additional Skill-Specific Guidance

- Use the catalog description as the authoritative scope: Main skill for any project or account case, real situation, or problem. It diagnoses the domains involved, asks for the necessary context, and coordinates specialist skills to deliver the best possible answer.
- Keep the answer anchored in the user's facts; do not invent missing data.
- When the user is working on an academic case, favor a well-argued prose answer over operational tables unless asked otherwise.
- Treat related skills as specialist lenses, not as a mandatory checklist; select only the ones that materially improve the answer.
- Always show the selected specialist skills and a short reason before giving the integrated answer.

## Coordination With Other Skills

Call these skills when their domain is needed: project-situation-diagnosis, pm-case-solver, conflict-management, stakeholder-strategy, team-management, quality-management, communication-planning, client-account-management, delivery-recovery-plan, executive-briefing.
This skill normally acts as an entry point or standalone capability.

## Routing Protocol

Before answering, classify the request and state the selected specialist skills with a short reason. Use this sequence:

1. Identify the output mode:
   - Academic case answer -> call `pm-case-solver`.
   - Real operational next steps -> call `project-situation-diagnosis` plus the relevant domain skills.
   - Executive/client-facing communication -> call `executive-briefing`, `communication-planning`, and finally `humanize-writing`.
   - Meeting preparation -> call `meeting-facilitation` and `communication-planning`.
   - Final text to send, submit, deliver, or show -> call `humanize-writing`.

2. Route by signals in the user's case:
   - Project start, vision, business case, initial scope -> `project-charter`, `waterfall-initiation`.
   - Requirements, traceability, acceptance criteria, functional/non-functional scope -> `waterfall-requirements`, `quality-management`, `business-it-alignment`.
   - WBS, work packages, deliverables, scope baseline -> `wbs-scope-management`, `project-planning`.
   - Schedule, cost, budget, critical path, baseline, delay -> `schedule-cost-baseline`, `project-status-reporting`.
   - Risks, issues, assumptions, dependencies, RAID, blockers -> `risk-issue-management`, `risk-issue-action-management`.
   - Governance, steering committee, RACI, decisions, escalation -> `project-governance`, `decision-management`, `escalation-management`.
   - Status report, RAG, progress, blockers, next milestones -> `project-status-reporting`, `executive-briefing`.
   - Change requests, scope creep, unapproved requests -> `change-control`, `scope-pressure-management`, `expectation-management`.
   - Closure, formal acceptance, lessons learned, documentation archive, handover, release resources -> `project-closure`, `quality-acceptance-management`, `project-status-reporting`, `change-adoption-management`.
   - Procurement, vendors, SLAs, contracts, RFPs -> `procurement-vendor-management`, `vendor-partner-management`.
   - Product discovery, MVP, hypotheses, outcomes -> `agile-product-discovery`.
   - Backlog, epics, stories, acceptance criteria, prioritization -> `product-backlog-management`.
   - Sprint goal, capacity, selected stories -> `sprint-planning`.
   - Daily blockers, impediments, coordination -> `daily-scrum-support`, `risk-issue-action-management`.
   - Sprint review, demo, increment, feedback -> `sprint-review-demo`.
   - Retrospective, improvement actions, team patterns -> `retrospective-facilitator`.
   - Velocity, burndown, burnup, lead time, cycle time -> `agile-metrics`.
   - Release roadmap, dates, capacity, dependencies -> `release-planning`.
   - Hybrid delivery, waterfall governance with agile execution -> `hybrid-project-management`.
   - Multiple related projects, benefits, cross-project dependencies -> `program-management`.
   - Portfolio value/cost/risk/capacity prioritization -> `portfolio-prioritization`.
   - Project audit or health check -> `pm-audit`, `project-situation-diagnosis`.
   - PM coaching, pressure, posture, difficult conversations -> `pm-coach`, `project-leadership-coach`.
   - Quality, defects, Definition of Done, reviews, tests -> `quality-management`, `quality-acceptance-management`.
   - Stakeholder resistance, influence, power/interest -> `stakeholder-management`, `stakeholder-strategy`.
   - Team roles, workload, motivation, Tuckman, collaboration -> `team-management`.
   - Conflict, mediation, negotiation, tension -> `conflict-management`.
   - Client relationship, satisfaction, churn, QBR, account plan -> `client-account-management`.
   - Misaligned expectations, promises, reality gaps -> `expectation-management`.
   - Business/IT misunderstanding or value translation -> `business-it-alignment`.
   - Adoption, users, training, champions, transition -> `change-adoption-management`.
   - Account expansion, renewal, growth narrative -> `account-growth-opportunities`.

3. If several skills apply, do not dump every skill. Select the 2-6 skills that materially improve the answer and explain why.


## Next-Step Protocol

After the first answer, continue by asking what the user wants next and offer concrete paths:

- "Turn this into a final academic answer" -> use `pm-case-solver` and `humanize-writing`.
- "Create an operational closure checklist" -> use `project-closure` and `risk-issue-action-management`.
- "Prepare the final client report" -> use `project-status-reporting`, `executive-briefing`, `communication-planning`, and `humanize-writing`.
- "Prepare the closeout meeting" -> use `meeting-facilitation`, `project-closure`, and `communication-planning`.
- "Capture lessons learned" -> use `project-closure`, `retrospective-facilitator`, and `quality-management`.
- "Plan handover/adoption" -> use `change-adoption-management`, `quality-acceptance-management`, and `communication-planning`.

For academic cases, keep the answer in prose unless the user asks for tables or operational artifacts.


## Final-Output Rule

When the output is ready to send, submit, deliver, publish, or show to people other than the user, call `humanize-writing` for a final audience-aware polish unless the user explicitly wants a rough/internal draft.

## Quality Bar

- Use the catalog fields above as the skill's scope, not a generic project-management template.
- Be concrete and situation-specific.
- Explain why the recommendation fits this case.
- Prefer useful action over generic theory.
- Include trade-offs when there are multiple valid options.
- Adapt tone to the audience: academic, executive, client-facing, team-facing, commercial, or coaching.
