# V2 Canonical Skill Call Map

The V2 orchestrator is `pm-assistant`.

## pm-assistant

- Calls: `pm-case-solver`, `project-situation-diagnosis`, `delivery-recovery-plan`, `stakeholder-strategy`, `team-management`, `conflict-management`, `client-account-management`, `communication-planning`, `executive-briefing`
- Called by: Entry point / standalone

## pm-case-solver

- Calls: `project-situation-diagnosis`, `quality-management`, `stakeholder-strategy`, `team-management`, `conflict-management`, `project-closure`, `communication-planning`
- Called by: `pm-assistant`

## project-charter

- Calls: `stakeholder-management`, `project-governance`, `project-planning`, `risk-issue-management`
- Called by: `waterfall-initiation`

## stakeholder-management

- Calls: `stakeholder-strategy`, `communication-planning`, `client-account-management`
- Called by: `project-charter`, `change-control`, `waterfall-initiation`, `quality-acceptance-management`, `agile-product-discovery`, `sprint-review-demo`, `release-planning`, `stakeholder-strategy`

## project-planning

- Calls: `wbs-scope-management`, `schedule-cost-baseline`, `risk-issue-management`, `project-governance`
- Called by: `project-charter`, `wbs-scope-management`

## risk-issue-management

- Calls: `risk-issue-action-management`, `escalation-management`, `project-status-reporting`
- Called by: `project-charter`, `project-planning`, `project-status-reporting`, `waterfall-initiation`, `schedule-cost-baseline`, `procurement-vendor-management`, `program-management`, `pm-audit`, `risk-issue-action-management`

## project-governance

- Calls: `decision-management`, `meeting-facilitation`, `project-status-reporting`, `escalation-management`
- Called by: `project-charter`, `project-planning`, `waterfall-initiation`, `procurement-vendor-management`, `hybrid-project-management`, `program-management`, `pm-audit`, `escalation-management`, `decision-management`

## project-status-reporting

- Calls: `risk-issue-management`, `executive-briefing`, `communication-planning`
- Called by: `risk-issue-management`, `project-governance`, `project-closure`, `schedule-cost-baseline`, `agile-metrics`, `hybrid-project-management`, `program-management`, `quality-management`, `risk-issue-action-management`, `executive-briefing`

## change-control

- Calls: `scope-pressure-management`, `decision-management`, `stakeholder-management`, `communication-planning`
- Called by: `waterfall-requirements`, `release-planning`, `hybrid-project-management`, `expectation-management`, `scope-pressure-management`

## project-closure

- Calls: `quality-acceptance-management`, `project-status-reporting`, `change-adoption-management`, `client-account-management`
- Called by: `pm-case-solver`, `quality-acceptance-management`, `change-adoption-management`

## waterfall-initiation

- Calls: `project-charter`, `project-governance`, `stakeholder-management`, `risk-issue-management`
- Called by: Entry point / standalone

## waterfall-requirements

- Calls: `business-it-alignment`, `quality-management`, `change-control`, `wbs-scope-management`
- Called by: `business-it-alignment`

## wbs-scope-management

- Calls: `project-planning`, `scope-pressure-management`, `schedule-cost-baseline`, `quality-acceptance-management`
- Called by: `project-planning`, `waterfall-requirements`

## schedule-cost-baseline

- Calls: `risk-issue-management`, `project-status-reporting`, `delivery-recovery-plan`
- Called by: `project-planning`, `wbs-scope-management`, `hybrid-project-management`, `delivery-recovery-plan`

## quality-acceptance-management

- Calls: `quality-management`, `project-closure`, `stakeholder-management`
- Called by: `project-closure`, `wbs-scope-management`, `quality-management`, `change-adoption-management`

## procurement-vendor-management

- Calls: `vendor-partner-management`, `risk-issue-management`, `project-governance`
- Called by: `vendor-partner-management`

## agile-product-discovery

- Calls: `stakeholder-management`, `product-backlog-management`, `release-planning`
- Called by: `product-backlog-management`

## product-backlog-management

- Calls: `agile-product-discovery`, `scope-pressure-management`, `release-planning`
- Called by: `agile-product-discovery`, `sprint-planning`, `sprint-review-demo`, `release-planning`

## sprint-planning

- Calls: `product-backlog-management`, `daily-scrum-support`, `risk-issue-action-management`
- Called by: `daily-scrum-support`

## daily-scrum-support

- Calls: `sprint-planning`, `risk-issue-action-management`, `escalation-management`
- Called by: `sprint-planning`

## sprint-review-demo

- Calls: `product-backlog-management`, `stakeholder-management`, `release-planning`, `communication-planning`
- Called by: Entry point / standalone

## retrospective-facilitator

- Calls: `team-management`, `conflict-management`, `agile-metrics`
- Called by: `agile-metrics`

## agile-metrics

- Calls: `retrospective-facilitator`, `delivery-recovery-plan`, `project-status-reporting`
- Called by: `retrospective-facilitator`, `release-planning`

## release-planning

- Calls: `product-backlog-management`, `agile-metrics`, `stakeholder-management`, `change-control`
- Called by: `agile-product-discovery`, `product-backlog-management`, `sprint-review-demo`, `hybrid-project-management`

## hybrid-project-management

- Calls: `project-governance`, `change-control`, `release-planning`, `project-status-reporting`, `schedule-cost-baseline`
- Called by: Entry point / standalone

## program-management

- Calls: `portfolio-prioritization`, `project-governance`, `risk-issue-management`, `project-status-reporting`
- Called by: `portfolio-prioritization`

## portfolio-prioritization

- Calls: `program-management`, `executive-briefing`, `decision-management`
- Called by: `program-management`

## pm-audit

- Calls: `project-situation-diagnosis`, `delivery-recovery-plan`, `project-governance`, `risk-issue-management`, `quality-management`, `stakeholder-strategy`
- Called by: Entry point / standalone

## pm-coach

- Calls: `project-leadership-coach`, `communication-planning`, `escalation-management`, `conflict-management`
- Called by: `project-leadership-coach`

## project-situation-diagnosis

- Calls: `delivery-recovery-plan`, `risk-issue-action-management`, `stakeholder-strategy`, `team-management`, `conflict-management`, `client-account-management`
- Called by: `pm-assistant`, `pm-case-solver`, `pm-audit`, `delivery-recovery-plan`

## quality-management

- Calls: `quality-acceptance-management`, `risk-issue-action-management`, `project-status-reporting`
- Called by: `pm-case-solver`, `waterfall-requirements`, `quality-acceptance-management`, `pm-audit`

## stakeholder-strategy

- Calls: `stakeholder-management`, `communication-planning`, `escalation-management`, `executive-briefing`
- Called by: `pm-assistant`, `pm-case-solver`, `stakeholder-management`, `pm-audit`, `project-situation-diagnosis`, `client-account-management`, `expectation-management`, `communication-planning`, `meeting-facilitation`, `scope-pressure-management`, `delivery-recovery-plan`, `business-it-alignment`, `change-adoption-management`, `account-growth-opportunities`

## team-management

- Calls: `conflict-management`, `meeting-facilitation`, `project-leadership-coach`, `communication-planning`
- Called by: `pm-assistant`, `pm-case-solver`, `retrospective-facilitator`, `project-situation-diagnosis`, `conflict-management`

## conflict-management

- Calls: `team-management`, `expectation-management`, `communication-planning`, `escalation-management`
- Called by: `pm-assistant`, `pm-case-solver`, `retrospective-facilitator`, `pm-coach`, `project-situation-diagnosis`, `team-management`, `meeting-facilitation`, `business-it-alignment`, `project-leadership-coach`

## client-account-management

- Calls: `stakeholder-strategy`, `account-growth-opportunities`, `expectation-management`, `executive-briefing`, `communication-planning`
- Called by: `pm-assistant`, `stakeholder-management`, `project-closure`, `project-situation-diagnosis`, `account-growth-opportunities`

## expectation-management

- Calls: `scope-pressure-management`, `communication-planning`, `change-control`, `stakeholder-strategy`
- Called by: `conflict-management`, `client-account-management`, `communication-planning`, `scope-pressure-management`

## escalation-management

- Calls: `executive-briefing`, `decision-management`, `communication-planning`, `project-governance`
- Called by: `risk-issue-management`, `project-governance`, `daily-scrum-support`, `pm-coach`, `stakeholder-strategy`, `conflict-management`, `decision-management`, `risk-issue-action-management`, `delivery-recovery-plan`, `vendor-partner-management`, `project-leadership-coach`, `executive-briefing`

## communication-planning

- Calls: `executive-briefing`, `meeting-facilitation`, `stakeholder-strategy`, `expectation-management`
- Called by: `pm-assistant`, `pm-case-solver`, `stakeholder-management`, `project-status-reporting`, `change-control`, `sprint-review-demo`, `pm-coach`, `stakeholder-strategy`, `team-management`, `conflict-management`, `client-account-management`, `expectation-management`, `escalation-management`, `meeting-facilitation`, `delivery-recovery-plan`, `vendor-partner-management`, `business-it-alignment`, `change-adoption-management`, `executive-briefing`

## decision-management

- Calls: `project-governance`, `escalation-management`, `executive-briefing`
- Called by: `project-governance`, `change-control`, `portfolio-prioritization`, `escalation-management`, `meeting-facilitation`, `scope-pressure-management`, `project-leadership-coach`, `executive-briefing`

## meeting-facilitation

- Calls: `communication-planning`, `decision-management`, `stakeholder-strategy`, `conflict-management`
- Called by: `project-governance`, `team-management`, `communication-planning`

## risk-issue-action-management

- Calls: `risk-issue-management`, `escalation-management`, `delivery-recovery-plan`, `project-status-reporting`
- Called by: `risk-issue-management`, `sprint-planning`, `daily-scrum-support`, `project-situation-diagnosis`, `quality-management`, `delivery-recovery-plan`, `vendor-partner-management`

## scope-pressure-management

- Calls: `change-control`, `expectation-management`, `decision-management`, `stakeholder-strategy`
- Called by: `change-control`, `wbs-scope-management`, `product-backlog-management`, `expectation-management`

## delivery-recovery-plan

- Calls: `project-situation-diagnosis`, `schedule-cost-baseline`, `risk-issue-action-management`, `stakeholder-strategy`, `communication-planning`, `escalation-management`
- Called by: `pm-assistant`, `schedule-cost-baseline`, `agile-metrics`, `pm-audit`, `project-situation-diagnosis`, `risk-issue-action-management`

## vendor-partner-management

- Calls: `procurement-vendor-management`, `risk-issue-action-management`, `escalation-management`, `communication-planning`
- Called by: `procurement-vendor-management`

## business-it-alignment

- Calls: `waterfall-requirements`, `stakeholder-strategy`, `conflict-management`, `communication-planning`
- Called by: `waterfall-requirements`

## change-adoption-management

- Calls: `stakeholder-strategy`, `communication-planning`, `quality-acceptance-management`, `project-closure`
- Called by: `project-closure`

## project-leadership-coach

- Calls: `pm-coach`, `conflict-management`, `escalation-management`, `decision-management`
- Called by: `pm-coach`, `team-management`

## account-growth-opportunities

- Calls: `client-account-management`, `stakeholder-strategy`, `executive-briefing`
- Called by: `client-account-management`

## executive-briefing

- Calls: `project-status-reporting`, `escalation-management`, `decision-management`, `communication-planning`
- Called by: `pm-assistant`, `project-status-reporting`, `portfolio-prioritization`, `stakeholder-strategy`, `client-account-management`, `escalation-management`, `communication-planning`, `decision-management`, `account-growth-opportunities`
