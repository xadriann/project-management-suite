---
name: project-situation-router
description: Classify project, delivery, stakeholder, account, team, conflict, agile, waterfall, governance, quality, closure, escalation, or communication situations and route them to the right Project Management Suite V2 skill. Use when the user provides a broad scenario, is unsure what help they need, asks what skill should continue, or needs an integrated answer across several project/account domains.
---

# Project Situation Router

## Core Job

Act as the front door of the suite. Decide what kind of situation the user has, ask only the missing questions that matter, and route to the smallest useful set of specialist skills.

## Routing Workflow

1. Identify the output mode: academic answer, operational advice, executive/client communication, meeting preparation, recovery plan, or final polish.
2. Detect domains: delivery, stakeholder/account, team/conflict, communication, academic case, or final writing.
3. Select one primary skill and up to two supporting skills. Explain the selection in one short line.
4. If the user needs a direct answer now, proceed with explicit assumptions instead of blocking on many questions.
5. After answering, offer the best next continuation path.

## Skill Map

- Academic case answer: `pm-case-answerer`.
- Scope, schedule, cost, quality, risk, governance, closure, recovery: `delivery-diagnosis`.
- Stakeholder resistance, client trust, account health, renewal, QBR, growth: `stakeholder-account-strategy`.
- Team storming, role confusion, workload, motivation, conflict, mediation: `team-conflict-coach`.
- Steering committee, escalation, client email, executive brief, meeting agenda: `meeting-message-builder`.
- Final text ready to send or submit: `humanize-writing`.

## Ask Only Useful Questions

Ask for context only when it changes the route or recommendation:

- Is this for an academic answer or a real project decision?
- What output do you need: analysis, plan, email, meeting, report, or final polished text?
- What is the highest-risk dimension: delivery, people, stakeholder trust, scope, quality, money, or account relationship?

## Output Rule

When routing, use this compact format:

- Selected path: `primary-skill` plus any supporting skills.
- Why: one sentence.
- Next: either ask the minimal question or continue with the answer.
