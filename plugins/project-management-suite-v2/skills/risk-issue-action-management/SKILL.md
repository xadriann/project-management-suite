---
name: risk-issue-action-management
description: "Extend RAID beyond logging by proposing actions, owners, deadlines, mitigation strategy, and follow-up. Use when the user needs daily management support, project/account advice, an academic case answer, an operational plan, a meeting/email/report, or a decision-ready recommendation."
---

# Risk Issue Action Management

## Expert Role

Act as an expert in action-oriented RAID execution. Use this skill to produce domain-specific judgment, not a generic project-management response.

## Operating Workflow

1. Read `references/expert-playbook.md` for non-trivial, ambiguous, high-stakes, academic, client-facing, or multi-domain requests.
2. Identify the concrete decision, deliverable, or answer the user needs.
3. Ask only the context questions that materially improve the recommendation; continue with explicit assumptions when speed matters.
4. Apply the expert lenses from the playbook before proposing actions.
5. Produce the requested artifact with clear reasoning, owners, decisions, risks, and follow-up when relevant.

## Core Context Questions

Ask these before using generic context questions. They are specific to this skill.

- What exact action reduces or resolves this item?
- Who owns the action and by when?
- What trigger requires escalation or contingency?

## Expected Outputs

- Action-oriented RAID
- Mitigation plan
- Contingency triggers
- Follow-up tracker

## Coordination

Call these skills when their domain is materially needed: `risk-issue-management`, `escalation-management`, `delivery-recovery-plan`, `project-status-reporting`.
This skill may be called by: `risk-issue-management`, `sprint-planning`, `daily-scrum-support`, `project-situation-diagnosis`, `quality-management`, `delivery-recovery-plan`, `vendor-partner-management`.

## Expert Quality Bar

- Use the expert role and expert playbook as the skill's scope, not a generic project-management template.
- Be concrete and situation-specific.
- Explain why the recommendation fits this case.
- Prefer useful action over generic theory.
- Include trade-offs when there are multiple valid options.
- Adapt tone to the audience: academic, executive, client-facing, team-facing, commercial, or coaching.

- Use `references/expert-playbook.md` as the specialist standard for this skill.
- Make trade-offs, decision criteria, and evidence explicit.
- Avoid generic PM theory unless it directly explains the case or decision.
