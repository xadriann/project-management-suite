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

The V2 core is the canonical skill list requested by the user. The main orchestrator is `pm-assistant`.

## First Test Cases

- ERP project with senior developers, functional analysts, CFO resistance, and team storming.
- InventoryMax project closure with pending documentation, lessons learned, client final report, and resource release.
- Red project recovery with scope creep, delayed legacy integration, low client trust, and budget pressure.
- Agile team with unstable sprint commitments, unclear Definition of Ready, and poor stakeholder feedback loops.

## Build Order

1. Replaced the experimental V2 skill set with the canonical list.
2. Renamed the main orchestrator to `pm-assistant`.
3. Initialized every canonical skill with `skill-creator/init_skill.py`.
4. Added `agents/openai.yaml` and `references/coordination.md` to every skill.
5. Added the canonical relationship map in `docs/skill-call-map.md`.
6. Validate every skill and the plugin before pushing.

## Current V2 Canonical Skill Set

- `pm-assistant`
- `pm-case-solver`
- `project-charter`
- `stakeholder-management`
- `project-planning`
- `risk-issue-management`
- `project-governance`
- `project-status-reporting`
- `change-control`
- `project-closure`
- `waterfall-initiation`
- `waterfall-requirements`
- `wbs-scope-management`
- `schedule-cost-baseline`
- `quality-acceptance-management`
- `procurement-vendor-management`
- `agile-product-discovery`
- `product-backlog-management`
- `sprint-planning`
- `daily-scrum-support`
- `sprint-review-demo`
- `retrospective-facilitator`
- `agile-metrics`
- `release-planning`
- `hybrid-project-management`
- `program-management`
- `portfolio-prioritization`
- `pm-audit`
- `pm-coach`
- `project-situation-diagnosis`
- `quality-management`
- `stakeholder-strategy`
- `team-management`
- `conflict-management`
- `client-account-management`
- `expectation-management`
- `escalation-management`
- `communication-planning`
- `decision-management`
- `meeting-facilitation`
- `risk-issue-action-management`
- `scope-pressure-management`
- `delivery-recovery-plan`
- `vendor-partner-management`
- `business-it-alignment`
- `change-adoption-management`
- `project-leadership-coach`
- `account-growth-opportunities`
- `executive-briefing`
## Expert Playbook Pass

- Added `references/expert-playbook.md` to every canonical skill.
- Rewrote every `SKILL.md` around expert role, operating workflow, context questions, outputs, coordination, and expert quality bar.
- Bumped plugin version to `0.4.0`.

## Expert Validation Pass

- Added `scripts/validate_expert_skills.py` to enforce expert structure, playbook depth, metadata, canonical names, and valid skill references.
- Added `docs/expert-evaluation-cases.md` with forward-test prompts for orchestration, academic cases, project closure, recovery, account risk, agile metrics, and escalation.
- Bumped plugin version to `0.4.1`.

## Expert Rubric Pass

- Added `docs/expert-quality-rubric.md` to score whether outputs behave like expert answers.
- Added `## Expert Answer Rubric` to every skill playbook.
- Hardened `scripts/validate_expert_skills.py` to require the global rubric, evaluation cases, and per-skill expert-answer rubrics.
- Bumped plugin version to `0.4.2`.

## Expert Response Pattern Pass

- Added `## Default Expert Response Pattern` to every skill playbook.
- Hardened `scripts/validate_expert_skills.py` to require at least four response-pattern steps per skill.
- Bumped plugin version to `0.4.3`.
