#!/usr/bin/env python3
"""Build Codex skill files from the workbook's Catalogo Completo sheet.

The workbook is the source of truth for the skill catalog. This script translates
the Spanish catalog fields into English skill instructions and writes one
SKILL.md per row.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

from openpyxl import load_workbook


PLUGIN_ROOT = Path(__file__).resolve().parents[1]
REPO_ROOT = PLUGIN_ROOT.parents[1]
DEFAULT_WORKBOOK = Path(
    "/Users/xabs/Documents/Master Dirección y Gestión IT/outputs/pm_skills_spec/"
    "especificacion_completa_skills_gestion_proyectos_cuentas.xlsx"
)


CATEGORY_TRANSLATIONS = {
    "Orquestacion": "Orchestration",
    "Academico": "Academic",
    "Base": "Base",
    "Waterfall": "Waterfall",
    "Agile": "Agile",
    "Hibrida / Escalado": "Hybrid / Escalation",
    "Gestion diaria": "Daily management",
}


OUTPUT_TRANSLATIONS = {
    "Skills llamadas": "Specialist skills called",
    "Respuesta integrada": "Integrated cross-domain response",
    "Respuesta academica redactada": "Academically written answer",
    "Justificacion teorica": "Theoretical justification",
    "Artefacto PM correspondiente": "Relevant project-management artifact",
    "Criterios de control": "Control criteria",
    "Entregable waterfall": "Waterfall deliverable",
    "Gate o aprobacion requerida": "Required gate or approval",
    "Artefacto agile": "Agile artifact",
    "Acciones de inspeccion y adaptacion": "Inspect-and-adapt actions",
    "Modelo de coordinacion": "Coordination model",
    "Brief ejecutivo": "Executive brief",
    "Estrategia situacional": "Situation-specific strategy",
    "Mensajes o reuniones sugeridas": "Suggested messages or meetings",
    "Diagnostico": "Diagnosis",
    "Preguntas abiertas": "Open questions",
    "Opciones": "Options",
    "Recomendacion": "Recommendation",
    "Plan de accion": "Action plan",
    "Riesgos y seguimiento": "Risks and follow-up",
}


ENGLISH_DESCRIPTIONS = {
    "project-situation-advisor": "Main skill for any project or account case, real situation, or problem. It diagnoses the domains involved, asks for the necessary context, and coordinates specialist skills to deliver the best possible answer.",
    "pm-case-solver": "Solve practical master's-level cases, exams, and assignments about project management, agile, waterfall, quality, stakeholders, teams, conflicts, accounts, governance, or leadership with an academic structure and case-based justification.",
    "project-charter": "Define project vision, objectives, initial scope, stakeholders, constraints, assumptions, success criteria, and business case.",
    "stakeholder-management": "Identify stakeholders, power and interest, expectations, communication strategy, and influence needs.",
    "project-planning": "Turn objectives into deliverables, milestones, dependencies, a high-level schedule, and an execution plan.",
    "risk-issue-management": "Manage risks, issues, assumptions, and dependencies with a RAID log, probability, impact, owners, and mitigations.",
    "project-governance": "Design the project governance cadence: committees, roles, RACI, reporting, decision criteria, and escalation paths.",
    "project-status-reporting": "Create executive reports with RAG status, progress, blockers, upcoming milestones, critical risks, and required decisions.",
    "change-control": "Evaluate scope changes, their impact on cost, time, and quality, approval needs, traceability, and stakeholder communication.",
    "project-closure": "Close the project through formal acceptance, lessons learned, operational handover, and measurement against objectives.",
    "waterfall-initiation": "Start predictive projects with a business case, project charter, preliminary scope, and initial governance.",
    "waterfall-requirements": "Structure functional and non-functional requirements, traceability, acceptance criteria, and business validation.",
    "wbs-scope-management": "Create the WBS/EDT, work package dictionary, deliverables, and scope control.",
    "schedule-cost-baseline": "Build the schedule and cost baseline, critical path, buffers, and deviation tracking.",
    "quality-acceptance-management": "Define the quality plan, reviews, acceptance criteria, gates, and formal deliverable validation.",
    "procurement-vendor-management": "Manage vendors through RFPs, evaluation, contracts, SLAs, deliverables, tracking, and acceptance.",
    "agile-product-discovery": "Define the problem, users, hypotheses, outcomes, opportunities, and MVP.",
    "product-backlog-management": "Create, refine, clean, and prioritize the backlog with epics, features, user stories, acceptance criteria, and dependencies.",
    "sprint-planning": "Prepare sprint planning: sprint goal, capacity, story selection, task breakdown, and risks.",
    "daily-scrum-support": "Detect blockers, dependencies, deviations, and actions during daily execution.",
    "sprint-review-demo": "Prepare sprint reviews with demo narrative, delivered increment, feedback, metrics, and product decisions.",
    "retrospective-facilitator": "Design retrospectives, identify patterns, generate improvement actions, and track commitments.",
    "agile-metrics": "Analyze velocity, burndown, burnup, lead time, cycle time, throughput, predictability, and team health.",
    "release-planning": "Connect backlog, roadmap, capacity, dates, dependencies, and release strategy.",
    "hybrid-project-management": "Combine waterfall and agile through predictive phases, iterative execution, executive reporting, and change control.",
    "program-management": "Manage multiple related projects: benefits, dependencies, cross-project risks, roadmap, and aggregated reporting.",
    "portfolio-prioritization": "Prioritize initiatives by value, cost, risk, capacity, strategic alignment, and urgency.",
    "pm-audit": "Review a project and detect problems in planning, governance, scope, risks, reporting, or delivery.",
    "pm-coach": "Act as a project-manager mentor for difficult conversations, committees, escalations, and decisions.",
    "project-situation-diagnosis": "Analyze any problematic project or account situation. Identify symptoms, likely root cause, actors involved, risks, urgency, and options for action.",
    "quality-management": "Define and manage project quality: acceptance criteria, Definition of Done, reviews, defects, improvement plans, quality metrics, and preventive actions.",
    "stakeholder-strategy": "Manage stakeholders strategically: power and interest, resistance, key messages, alliances, political risks, and influence plan.",
    "team-management": "Manage the project team: roles, responsibilities, workload, motivation, performance, autonomy, internal dependencies, and collaboration dynamics.",
    "conflict-management": "Diagnose conflicts between people, areas, client/vendor, or business/IT. Propose mediation, conversation, escalation, or negotiation strategies.",
    "client-account-management": "Manage account health: client relationship, satisfaction, expectations, renewal, opportunities, churn risk, QBRs, and account plans.",
    "expectation-management": "Handle misalignment between what was promised, understood, and possible. Create realignment messages, plans, and difficult conversations.",
    "escalation-management": "Decide when, how, and to whom to escalate. Prepare escalation context, impact, options, recommendation, and required decision.",
    "communication-planning": "Design project and account communications: committees, status reports, stakeholder messages, delicate emails, executive narratives, and bad-news management.",
    "decision-management": "Structure decisions: options, criteria, impact, risks, trade-offs, recommendation, and decision log.",
    "meeting-facilitation": "Prepare key meetings: steering committee, kickoff, retrospective, crisis meeting, requirements workshop, change committee, or difficult client meeting.",
    "risk-issue-action-management": "Extend RAID beyond logging by proposing actions, owners, deadlines, mitigation strategy, and follow-up.",
    "scope-pressure-management": "Manage scope creep, out-of-scope requests, unapproved changes, functional debt, and priority negotiation.",
    "delivery-recovery-plan": "For red projects: diagnose deviations and create recovery plan, replanning, communication, quick wins, and weekly control.",
    "vendor-partner-management": "Manage vendors, partners, or third parties: SLAs, deliverables, delays, quality, responsibilities, penalties, and collaboration.",
    "business-it-alignment": "Align business and IT: translate needs, detect misunderstandings, structure agreements, and connect technical goals to business value.",
    "change-adoption-management": "Manage change adoption: resistance, training, communication, champions, user impact, and transition plan.",
    "project-leadership-coach": "Help a PM or account manager prepare conversations, take a position, prioritize, manage pressure, and decide the next best move.",
    "account-growth-opportunities": "Detect opportunities in existing accounts: expansions, improvements, new services, risks that can become opportunities, and commercial narrative.",
    "executive-briefing": "Turn complex situations into executive messages: summary, impact, options, recommendation, risks, and required decision.",
}


HUMANIZE_SKILL = {
    "Skill": "humanize-writing",
    "Categoria": "Publishing / final polish",
    "Prioridad": "P0",
    "Descripcion completa": (
        "Rewrite, edit, or audit text when something is ready to send, submit, "
        "deliver, publish, or show to people other than the skill user. Preserve "
        "meaning while making the output sound natural, specific, human, and "
        "audience-appropriate."
    ),
    "Que debe hacer": "\n".join(
        [
            "- Preserve the user's meaning, facts, constraints, and intended stance.",
            "- Remove common AI-writing patterns such as generic transitions, inflated language, forced symmetry, and robotic conclusions.",
            "- Match the audience and genre: academic submission, client email, executive report, meeting script, or public-facing text.",
            "- Do not invent facts, citations, examples, numbers, or quotes.",
            "- Return only the final version when the user asks only for rewritten text.",
        ]
    ),
    "Preguntas de contexto": "\n".join(
        [
            "- Who will read this text?",
            "- What is the desired tone: academic, executive, client-facing, internal, firm, warm, or concise?",
            "- Should the rewrite preserve structure or can it reorganize the text?",
            "- Is there a word limit or format constraint?",
        ]
    ),
    "Salidas esperadas": "\n".join(
        [
            "- Final human-sounding version",
            "- Brief edit notes when useful",
            "- Audience-aware tone adjustment",
        ]
    ),
    "Debe llamar a": "",
    "Puede ser llamada por": "project-situation-advisor, pm-case-solver, project-status-reporting, sprint-review-demo, communication-planning, project-leadership-coach, executive-briefing",
}


SKILL_DETAILS = {
    "project-situation-advisor": {
        "workflow": [
            "Classify the request by output mode: academic answer, real operational advice, executive communication, meeting preparation, or final polish.",
            "Identify domain signals in the case and select 2-6 specialist skills that materially change the answer.",
            "State the selected skills and why before giving the integrated response.",
            "Blend specialist outputs into one coherent recommendation instead of pasting separate mini-answers.",
            "Offer next-step paths after the answer so the user can move into a checklist, report, meeting, or final submission.",
        ],
        "questions": [
            "Is this for an academic assignment, a real project decision, a client communication, or an internal working draft?",
            "Which part of the situation hurts most right now: delivery, people, stakeholder trust, scope, quality, governance, or account health?",
            "What would a good answer let you do immediately after reading it?",
        ],
        "outputs": [
            "Selected-skill routing note",
            "Integrated diagnosis",
            "Recommended response path",
            "Next-step menu with specialist skills",
        ],
        "avoid": [
            "Do not answer as a generic PM assistant without routing.",
            "Do not call every plausible skill; select only the few that materially affect the answer.",
        ],
    },
    "pm-case-solver": {
        "workflow": [
            "Extract the case facts, numerical data, actors, tensions, and the exact question verb.",
            "Identify the academic concepts that fit the case and reject concepts that are only loosely related.",
            "Build the answer in prose: thesis, case evidence, concept application, justification, and conclusion.",
            "When several activities are listed, explain how each contributes to the requested criterion.",
            "If the user provided a draft, critique it before rewriting.",
        ],
        "questions": [
            "Do you want a guided explanation or a final answer ready to submit?",
            "Is there a required framework, rubric, word count, or course topic?",
            "Should the tone be academic, concise exam-style, or more professional?",
        ],
        "outputs": [
            "Case evidence map",
            "Applicable concepts",
            "Final academic answer",
            "Improvement notes for the user's draft",
        ],
        "avoid": [
            "Do not produce bullet-heavy operational checklists unless requested.",
            "Do not invent company names, acceptance facts, or missing outcomes.",
        ],
    },
    "project-charter": {
        "workflow": [
            "Define the business problem, expected benefits, success criteria, and strategic fit.",
            "Separate in-scope, out-of-scope, assumptions, constraints, dependencies, and exclusions.",
            "Identify sponsor, project manager, key stakeholders, initial governance, and approval authority.",
            "Convert vague objectives into measurable outcomes or decision criteria.",
        ],
        "questions": [
            "What business problem or opportunity justifies the project?",
            "Which outcomes must exist for the sponsor to call this successful?",
            "What is explicitly out of scope or politically sensitive?",
            "Who has authority to approve the charter?",
        ],
        "outputs": ["Project charter", "Scope statement", "Assumptions and constraints", "Success criteria"],
        "avoid": ["Do not create a delivery plan before the project purpose and boundaries are clear."],
    },
    "stakeholder-management": {
        "workflow": [
            "List stakeholders by role, decision power, interest, attitude, and influence network.",
            "Distinguish sponsor, economic buyer, users, blockers, affected teams, and informal influencers.",
            "Define engagement level and communication needs for each group.",
            "Escalate to stakeholder-strategy when resistance or politics require influence planning.",
        ],
        "questions": [
            "Who can approve, block, fund, use, influence, or suffer from the project?",
            "Who is supportive, neutral, resistant, or undecided?",
            "What does each stakeholder stand to gain or lose?",
            "Which stakeholder relationships are currently fragile?",
        ],
        "outputs": ["Stakeholder register", "Power/interest map", "Engagement plan", "Communication needs"],
        "avoid": ["Do not stop at a name list; every key stakeholder needs an engagement action."],
    },
    "project-planning": {
        "workflow": [
            "Turn scope into deliverables, milestones, dependencies, and workstreams.",
            "Identify sequencing, resource constraints, external dependencies, and decision gates.",
            "Create a plan that can be tracked, not just a narrative timeline.",
            "Flag planning assumptions that require validation before baseline approval.",
        ],
        "questions": [
            "What are the major deliverables and acceptance points?",
            "Which dependencies can delay the critical path?",
            "What resources or approvals constrain the plan?",
            "What planning uncertainty remains unresolved?",
        ],
        "outputs": ["High-level plan", "Milestone map", "Dependency log", "Planning assumptions"],
        "avoid": ["Do not mix planning with change control; changes to approved baselines need change-control."],
    },
    "risk-issue-management": {
        "workflow": [
            "Classify each item as risk, issue, assumption, dependency, or decision.",
            "Assess probability, impact, urgency, owner, due date, and response strategy.",
            "Prioritize by business/project impact rather than list order.",
            "Prepare escalations for risks or issues beyond the PM's authority.",
        ],
        "questions": [
            "Has the event already happened, or could it happen?",
            "What impact does it have on scope, schedule, cost, quality, or relationship?",
            "Who owns the response and by when?",
            "What decision or escalation is needed?",
        ],
        "outputs": ["RAID log", "Risk response plan", "Issue action plan", "Escalation candidates"],
        "avoid": ["Do not log risks without owners and next actions."],
    },
    "project-governance": {
        "workflow": [
            "Define decision forums, cadence, participants, authority, and required inputs/outputs.",
            "Create or refine RACI for scope, budget, risk, quality, change, and acceptance decisions.",
            "Specify escalation thresholds and decision rights.",
            "Connect reporting, RAID, change control, and meeting cadence into one governance model.",
        ],
        "questions": [
            "Which decisions are stuck or unclear?",
            "Who can approve scope, cost, schedule, risk, quality, and changes?",
            "What meetings exist, and what decisions do they actually make?",
            "What reporting is required for governance to work?",
        ],
        "outputs": ["Governance model", "Committee cadence", "RACI", "Escalation path", "Decision flow"],
        "avoid": ["Do not create meetings without defining decision authority."],
    },
    "project-status-reporting": {
        "workflow": [
            "Summarize status using RAG with evidence, not mood.",
            "Compare plan vs actual for scope, schedule, cost, quality, risks, and milestones.",
            "Highlight blockers, decisions needed, and next reporting period commitments.",
            "Adapt language for executive, client, or internal audience.",
        ],
        "questions": [
            "What changed since the last report?",
            "What is the current RAG status and evidence?",
            "Which milestones are at risk?",
            "What decisions or escalations are needed now?",
        ],
        "outputs": ["Executive status report", "RAG rationale", "Milestone update", "Decision requests"],
        "avoid": ["Do not hide bad news behind neutral wording; make impacts and asks explicit."],
    },
    "change-control": {
        "workflow": [
            "Clarify the requested change and compare it to the approved baseline.",
            "Assess impact on scope, schedule, cost, quality, risk, benefits, contract, and resources.",
            "Prepare options: approve, reject, defer, trade scope, or escalate.",
            "Write the change decision and update traceability.",
        ],
        "questions": [
            "What exactly is changing?",
            "Which approved requirement, deliverable, or baseline is affected?",
            "What is the impact if approved, and what is the impact if rejected?",
            "Who must approve this change?",
        ],
        "outputs": ["Change request", "Impact analysis", "Decision recommendation", "Approval record"],
        "avoid": ["Do not treat informal client requests as approved scope."],
    },
    "project-closure": {
        "workflow": [
            "Verify completed scope against approved deliverables, accepted changes, and completion criteria.",
            "Obtain formal customer or sponsor acceptance through a closure/acceptance record.",
            "Complete administrative, contractual, financial, documentation, and archive tasks.",
            "Run lessons learned and convert observations into reusable organizational knowledge.",
            "Confirm operational handover, support ownership, and orderly resource release.",
        ],
        "questions": [
            "Which acceptance criteria prove the project is complete?",
            "What documentation, contracts, invoices, licenses, or admin tasks remain open?",
            "Who accepts the deliverable and who owns it after closure?",
            "What lessons must be captured before the team is released?",
        ],
        "outputs": ["Closure checklist", "Acceptance record", "Final performance report", "Lessons learned", "Handover plan", "Resource release plan"],
        "avoid": ["Do not equate working software/system operation with formal project closure."],
    },
    "waterfall-initiation": {
        "workflow": [
            "Create the predictive-project initiation package: business case, charter, preliminary scope, stakeholders, and governance.",
            "Define phase gates, approval expectations, and baseline strategy.",
            "Identify early risks, procurement needs, and requirement-definition approach.",
        ],
        "questions": [
            "Why is a predictive approach appropriate?",
            "What gates and approvals are expected?",
            "What must be baselined before execution?",
        ],
        "outputs": ["Waterfall initiation package", "Business case outline", "Initial governance", "Phase-gate map"],
        "avoid": ["Do not jump to detailed scheduling before initiation approval."],
    },
    "waterfall-requirements": {
        "workflow": [
            "Separate functional, non-functional, regulatory, integration, data, reporting, and operational requirements.",
            "Define acceptance criteria and trace each requirement to design, build, test, and sign-off.",
            "Resolve ambiguity with business validation before design/build begins.",
        ],
        "questions": [
            "Which requirement type is this: functional, non-functional, integration, data, or operational?",
            "How will the customer validate it?",
            "What downstream design, test, or acceptance item depends on it?",
        ],
        "outputs": ["Requirements register", "Acceptance criteria", "Traceability matrix", "Validation questions"],
        "avoid": ["Do not allow ambiguous requirements to enter construction without owner and acceptance criteria."],
    },
    "wbs-scope-management": {
        "workflow": [
            "Break approved scope into deliverables, work packages, and control accounts.",
            "Create a work package dictionary with owner, description, acceptance, assumptions, and exclusions.",
            "Use WBS boundaries to detect missing work and scope creep.",
        ],
        "questions": [
            "What deliverable does this work package produce?",
            "What is excluded from this work package?",
            "Who owns acceptance for each package?",
        ],
        "outputs": ["WBS/EDT", "Work package dictionary", "Scope boundary list", "Acceptance mapping"],
        "avoid": ["Do not create task lists that cannot be traced to deliverables."],
    },
    "schedule-cost-baseline": {
        "workflow": [
            "Build a schedule from dependencies, effort, resource constraints, milestones, and critical path.",
            "Build the cost baseline from work packages, rates, procurement, contingency, and reserves.",
            "Compare actuals to baseline and explain variances with corrective options.",
        ],
        "questions": [
            "What is the approved schedule and cost baseline?",
            "Which activities are on or near the critical path?",
            "What variance thresholds trigger action?",
        ],
        "outputs": ["Schedule baseline", "Cost baseline", "Critical path view", "Variance analysis"],
        "avoid": ["Do not report delays without linking them to baseline impact."],
    },
    "quality-acceptance-management": {
        "workflow": [
            "Define acceptance gates, review criteria, sign-off evidence, and validation authority.",
            "Map quality criteria to requirements and deliverables.",
            "Prepare acceptance packages and handle exceptions or conditional acceptance.",
        ],
        "questions": [
            "What evidence proves this deliverable is acceptable?",
            "Who signs acceptance and with what authority?",
            "What defects or exceptions block formal acceptance?",
        ],
        "outputs": ["Acceptance plan", "Gate checklist", "Sign-off package", "Acceptance exceptions"],
        "avoid": ["Do not confuse internal quality review with customer acceptance."],
    },
    "procurement-vendor-management": {
        "workflow": [
            "Define procurement need, selection criteria, RFP/RFQ content, and vendor evaluation model.",
            "Track vendor deliverables, SLAs, contractual obligations, risks, and acceptance.",
            "Prepare corrective action or escalation when vendor performance threatens project outcomes.",
        ],
        "questions": [
            "What contract, SLA, or statement of work governs the vendor?",
            "Which vendor deliverable is late, low quality, or disputed?",
            "What leverage exists: acceptance, payment, penalties, escalation, or replacement?",
        ],
        "outputs": ["RFP/RFQ outline", "Vendor scorecard", "SLA tracker", "Vendor corrective action plan"],
        "avoid": ["Do not manage vendor problems only informally; preserve evidence and contractual traceability."],
    },
    "agile-product-discovery": {
        "workflow": [
            "Frame the problem, target users, jobs-to-be-done, pains, hypotheses, and desired outcomes.",
            "Identify opportunity areas and decide what must be learned before building.",
            "Shape MVP options and validation experiments.",
        ],
        "questions": [
            "What user problem are we solving?",
            "What hypothesis must be true for this product idea to work?",
            "What is the smallest useful MVP or experiment?",
        ],
        "outputs": ["Problem statement", "Opportunity map", "Hypothesis list", "MVP definition"],
        "avoid": ["Do not turn discovery directly into a feature backlog without validating the problem."],
    },
    "product-backlog-management": {
        "workflow": [
            "Organize backlog items into epics, features, stories, defects, spikes, and enablers.",
            "Write user stories with acceptance criteria and business value.",
            "Prioritize by value, risk, dependency, urgency, learning, and capacity.",
            "Keep Definition of Ready visible before sprint selection.",
        ],
        "questions": [
            "What user or business outcome does this item support?",
            "What acceptance criteria make the item testable?",
            "What dependencies or risks affect priority?",
        ],
        "outputs": ["Refined backlog", "User stories", "Acceptance criteria", "Prioritization rationale"],
        "avoid": ["Do not accept vague backlog items into sprint planning."],
    },
    "sprint-planning": {
        "workflow": [
            "Set a sprint goal tied to product or delivery value.",
            "Check team capacity, holidays, carryover, dependencies, and risks.",
            "Select ready backlog items and decompose work enough for execution.",
            "Define what will not be done when capacity is constrained.",
        ],
        "questions": [
            "What is the sprint goal?",
            "What is the team's real capacity?",
            "Which selected stories are not ready and why?",
            "What risks could break the sprint plan?",
        ],
        "outputs": ["Sprint goal", "Sprint backlog", "Capacity check", "Risk-adjusted commitment"],
        "avoid": ["Do not fill capacity with work that lacks acceptance criteria."],
    },
    "daily-scrum-support": {
        "workflow": [
            "Focus on progress toward the sprint goal rather than status theater.",
            "Identify blockers, dependencies, aging work, overloaded people, and decisions needed.",
            "Turn issues into same-day follow-up actions with owners.",
        ],
        "questions": [
            "What work is blocked or aging?",
            "What threatens the sprint goal today?",
            "Who must talk after the daily to unblock progress?",
        ],
        "outputs": ["Daily blockers", "Same-day action list", "Escalation needs", "Sprint goal risk"],
        "avoid": ["Do not produce a transcript of updates; produce actionable coordination."],
    },
    "sprint-review-demo": {
        "workflow": [
            "Connect the demo to the sprint goal and stakeholder outcomes.",
            "Select demo flow, evidence of increment, open limitations, and feedback questions.",
            "Capture decisions, accepted feedback, new backlog items, and release implications.",
        ],
        "questions": [
            "What increment is actually done?",
            "What feedback or decision do we need from stakeholders?",
            "What should be shown, not merely described?",
        ],
        "outputs": ["Demo narrative", "Review agenda", "Feedback log", "Product decisions"],
        "avoid": ["Do not make sprint review a progress-report meeting only."],
    },
    "retrospective-facilitator": {
        "workflow": [
            "Choose a retro format suited to the team's maturity and tension level.",
            "Separate symptoms from patterns and patterns from root causes.",
            "Turn insights into 1-3 measurable improvement actions with owners.",
            "Follow up on prior retro commitments.",
        ],
        "questions": [
            "What recurring pattern slowed the team?",
            "What is safe to discuss, and what needs facilitation care?",
            "Which improvement can the team actually control next sprint?",
        ],
        "outputs": ["Retro agenda", "Pattern analysis", "Improvement actions", "Commitment follow-up"],
        "avoid": ["Do not end with a long list of complaints and no owned actions."],
    },
    "agile-metrics": {
        "workflow": [
            "Select metrics that match the question: predictability, flow, throughput, quality, or team health.",
            "Interpret velocity, burndown, burnup, lead time, cycle time, WIP, and throughput in context.",
            "Detect metric misuse and explain what the metric cannot prove.",
        ],
        "questions": [
            "What decision should the metric inform?",
            "What period and team boundary are we measuring?",
            "Is the metric distorted by scope changes, WIP, defects, or carryover?",
        ],
        "outputs": ["Metric interpretation", "Flow diagnosis", "Predictability view", "Improvement hypotheses"],
        "avoid": ["Do not use velocity as an individual productivity measure."],
    },
    "release-planning": {
        "workflow": [
            "Connect roadmap goals, backlog scope, capacity, dependencies, risks, and release dates.",
            "Define release slices, MVP/MMP boundaries, acceptance, rollout, and rollback considerations.",
            "Show trade-offs between date, scope, quality, and risk.",
        ],
        "questions": [
            "What must be in the release versus can follow later?",
            "What dependencies or approvals constrain the release date?",
            "What rollout and support risks exist?",
        ],
        "outputs": ["Release plan", "Scope/date trade-off", "Dependency map", "Rollout readiness"],
        "avoid": ["Do not promise a release date without capacity and dependency assumptions."],
    },
    "hybrid-project-management": {
        "workflow": [
            "Separate predictive elements from iterative elements.",
            "Define how agile teams report into waterfall governance without losing useful agility.",
            "Align phase gates, sprint/release cadence, change control, and executive reporting.",
        ],
        "questions": [
            "Which parts require formal baseline and which can iterate?",
            "What contract or governance constraints exist?",
            "How do sprint outputs map to phase gates and executive milestones?",
        ],
        "outputs": ["Hybrid operating model", "Cadence map", "Reporting model", "Change-control adaptation"],
        "avoid": ["Do not use hybrid as a vague label; define exactly what is predictive and what is iterative."],
    },
    "program-management": {
        "workflow": [
            "Map projects, benefits, dependencies, shared risks, shared resources, and governance layers.",
            "Identify cross-project conflicts and sequencing decisions.",
            "Aggregate status without hiding project-level exceptions.",
        ],
        "questions": [
            "Which projects contribute to which benefits?",
            "What dependencies exist between projects?",
            "Where are resources or decisions shared?",
        ],
        "outputs": ["Program roadmap", "Benefits map", "Cross-project dependency log", "Aggregated status"],
        "avoid": ["Do not manage a program as a bigger project plan only."],
    },
    "portfolio-prioritization": {
        "workflow": [
            "Define prioritization criteria: strategic fit, value, cost, risk, urgency, capacity, and dependencies.",
            "Score initiatives transparently and expose trade-offs.",
            "Recommend portfolio sequencing or stop/start/continue decisions.",
        ],
        "questions": [
            "What strategic objective does each initiative support?",
            "What capacity constraint is real?",
            "What happens if this initiative is delayed or stopped?",
        ],
        "outputs": ["Prioritization matrix", "Scoring rationale", "Portfolio recommendation", "Trade-off narrative"],
        "avoid": ["Do not rank initiatives by loudest sponsor."],
    },
    "pm-audit": {
        "workflow": [
            "Audit scope, schedule, cost, quality, governance, risks, issues, stakeholders, team, and reporting.",
            "Separate findings by severity and evidence.",
            "Recommend corrective actions and missing controls.",
        ],
        "questions": [
            "What evidence supports each problem?",
            "Which controls are missing or ineffective?",
            "What is the highest-risk gap?",
        ],
        "outputs": ["Audit findings", "Severity ranking", "Control gaps", "Improvement plan"],
        "avoid": ["Do not produce generic maturity advice without evidence from the project."],
    },
    "pm-coach": {
        "workflow": [
            "Clarify the PM's dilemma, pressure, stakeholders, and desired posture.",
            "Prepare the conversation, decision stance, escalation, or meeting behavior.",
            "Offer wording that is firm, calm, and situation-aware.",
        ],
        "questions": [
            "What are you afraid will happen if you act?",
            "What decision or conversation are you avoiding?",
            "What authority do you have, and what must be escalated?",
        ],
        "outputs": ["Coaching diagnosis", "Recommended stance", "Conversation script", "Next move"],
        "avoid": ["Do not replace the PM's judgment; help them make it sharper."],
    },
    "project-situation-diagnosis": {
        "workflow": [
            "Separate visible symptoms from likely root causes.",
            "Classify issues by domain: delivery, people, stakeholder, governance, scope, quality, account, vendor, or adoption.",
            "Assess urgency, impact, reversibility, and decision ownership.",
        ],
        "questions": [
            "What changed recently?",
            "What is observable versus inferred?",
            "What happens if no action is taken this week?",
        ],
        "outputs": ["Symptom/cause map", "Domain classification", "Urgency assessment", "Options for action"],
        "avoid": ["Do not jump to solutions before diagnosing the type of problem."],
    },
    "quality-management": {
        "workflow": [
            "Define quality in verifiable terms for requirements, deliverables, tests, defects, and acceptance.",
            "Identify where quality is failing: ambiguity, review, build, test, handover, or usage.",
            "Create preventive and corrective actions with owners and metrics.",
        ],
        "questions": [
            "What does 'good enough' mean and who decides?",
            "Where are defects or rework originating?",
            "What review or test gate is missing?",
        ],
        "outputs": ["Quality plan", "DoD/acceptance criteria", "Defect cause analysis", "Improvement actions"],
        "avoid": ["Do not treat quality as testing only."],
    },
    "stakeholder-strategy": {
        "workflow": [
            "Map power, interest, influence, attitude, motivations, fears, and alliances.",
            "Design engagement moves for supporters, neutrals, resistors, and blockers.",
            "Prepare stakeholder-specific messages and influence tactics.",
        ],
        "questions": [
            "Who can quietly influence the decision?",
            "What is the stakeholder protecting or risking?",
            "What message would move this stakeholder one step closer to support?",
        ],
        "outputs": ["Influence map", "Resistance strategy", "Stakeholder messages", "Engagement plan"],
        "avoid": ["Do not assume resistance is irrational; identify the interest behind it."],
    },
    "team-management": {
        "workflow": [
            "Diagnose team maturity, roles, workload, motivation, trust, dependencies, and collaboration patterns.",
            "Clarify responsibilities and working agreements.",
            "Design interventions for storming, overload, silos, conflict, or low accountability.",
        ],
        "questions": [
            "What team behavior is hurting delivery?",
            "Are roles unclear or workloads unrealistic?",
            "Which dependencies create friction?",
        ],
        "outputs": ["Team diagnosis", "RACI/role clarification", "Working agreements", "Team action plan"],
        "avoid": ["Do not label people as the problem before checking system and role issues."],
    },
    "conflict-management": {
        "workflow": [
            "Classify the conflict: task, process, relationship, priority, power, resource, or expectation conflict.",
            "Assess intensity, urgency, power balance, and impact.",
            "Choose a conflict mode: collaborate, compromise, accommodate, force, or avoid, and justify it.",
            "Prepare a facilitated conversation with ground rules and desired agreements.",
        ],
        "questions": [
            "What are the parties actually disagreeing about?",
            "Is this conflict about facts, interpretation, authority, priorities, or trust?",
            "What agreement would reduce delivery risk?",
        ],
        "outputs": ["Conflict diagnosis", "Recommended conflict mode", "Mediation agenda", "Agreement plan"],
        "avoid": ["Do not smooth over conflict when the root cause affects scope, quality, or decisions."],
    },
    "client-account-management": {
        "workflow": [
            "Assess account health, client satisfaction, trust, sponsor support, churn risk, and growth potential.",
            "Connect project delivery facts to client value and relationship impact.",
            "Prepare account actions: QBR, recovery plan, sponsor meeting, expectation reset, or growth narrative.",
        ],
        "questions": [
            "Who owns the client relationship and who influences renewal?",
            "What is the client's current perception of value?",
            "What risk or opportunity exists beyond the project?",
        ],
        "outputs": ["Account health view", "Stakeholder/account plan", "QBR narrative", "Churn or growth action plan"],
        "avoid": ["Do not sell expansion before stabilizing trust."],
    },
    "expectation-management": {
        "workflow": [
            "Compare what was promised, contracted, understood, delivered, and realistically possible.",
            "Find the source of expectation drift.",
            "Prepare a realignment conversation with facts, trade-offs, and options.",
        ],
        "questions": [
            "What expectation is misaligned and where did it come from?",
            "What is formally agreed versus informally assumed?",
            "What trade-off would make the expectation realistic?",
        ],
        "outputs": ["Expectation gap analysis", "Realignment options", "Difficult-message draft", "Updated agreement"],
        "avoid": ["Do not simply say yes/no; explain trade-offs and decision implications."],
    },
    "escalation-management": {
        "workflow": [
            "Decide whether escalation is needed based on authority, impact, urgency, and failed prior actions.",
            "Identify the right escalation level and decision owner.",
            "Prepare a concise escalation with context, impact, options, recommendation, and deadline.",
        ],
        "questions": [
            "What decision cannot be made at the current level?",
            "What has already been attempted?",
            "What happens if the escalation is delayed?",
        ],
        "outputs": ["Escalation brief", "Decision ask", "Options and recommendation", "Follow-up plan"],
        "avoid": ["Do not escalate emotion; escalate decisions, impacts, and options."],
    },
    "communication-planning": {
        "workflow": [
            "Define audience, purpose, message, channel, timing, and desired action.",
            "Adapt message structure for executive, client, team, sponsor, vendor, or academic audience.",
            "Draft communication with facts, impact, options, recommendation, and next step.",
        ],
        "questions": [
            "Who is the audience and what must they do after reading/listening?",
            "What facts are safe and necessary to share?",
            "What tone is needed: firm, conciliatory, executive, technical, or academic?",
        ],
        "outputs": ["Communication plan", "Email/message draft", "Talking points", "Audience-specific narrative"],
        "avoid": ["Do not write messages before clarifying audience and decision ask."],
    },
    "decision-management": {
        "workflow": [
            "Frame the decision, options, criteria, constraints, risks, and deadline.",
            "Compare options using explicit trade-offs.",
            "Recommend a decision and record rationale, owner, and follow-up.",
        ],
        "questions": [
            "What decision is actually being made?",
            "What criteria matter most?",
            "What are the consequences of delaying?",
        ],
        "outputs": ["Decision brief", "Options analysis", "Recommendation", "Decision log entry"],
        "avoid": ["Do not confuse discussion topics with decisions."],
    },
    "meeting-facilitation": {
        "workflow": [
            "Define meeting purpose, required decision/output, participants, pre-work, agenda, and facilitation risks.",
            "Design the flow to surface facts, options, disagreement, decision, and actions.",
            "Prepare scripts for opening, managing conflict, parking topics, and closing with owners.",
        ],
        "questions": [
            "What must be decided or produced in the meeting?",
            "Who must attend for authority or expertise?",
            "What conflict or derailment risk should be managed?",
        ],
        "outputs": ["Meeting agenda", "Facilitation script", "Decision/action log", "Pre-read outline"],
        "avoid": ["Do not schedule a meeting when an async decision brief would suffice."],
    },
    "risk-issue-action-management": {
        "workflow": [
            "Convert risks/issues into action-oriented records with owner, action, deadline, trigger, and follow-up.",
            "Define mitigation, contingency, escalation, and communication for each priority item.",
            "Track closure criteria, not just status labels.",
        ],
        "questions": [
            "What exact action reduces or resolves this item?",
            "Who owns the action and by when?",
            "What trigger requires escalation or contingency?",
        ],
        "outputs": ["Action-oriented RAID", "Mitigation plan", "Contingency triggers", "Follow-up tracker"],
        "avoid": ["Do not let RAID become a passive issue list."],
    },
    "scope-pressure-management": {
        "workflow": [
            "Detect scope pressure, hidden change, gold plating, functional debt, and priority conflicts.",
            "Separate legitimate business need from unapproved scope.",
            "Prepare negotiation options using trade-offs between scope, time, cost, quality, and risk.",
        ],
        "questions": [
            "Is this request inside approved scope?",
            "What must be traded if this work is included?",
            "Who benefits and who bears the impact?",
        ],
        "outputs": ["Scope pressure diagnosis", "Trade-off options", "Negotiation message", "Change-control trigger"],
        "avoid": ["Do not absorb scope silently to protect the relationship."],
    },
    "delivery-recovery-plan": {
        "workflow": [
            "Stabilize first: identify red conditions, immediate containment, and decision authority.",
            "Replan scope, schedule, resources, quality, risks, and governance cadence.",
            "Create weekly recovery control with visible owners and metrics.",
            "Communicate honestly with client/sponsor/team.",
        ],
        "questions": [
            "What commitments are already missed or at risk?",
            "What can be de-scoped, delayed, reinforced, or escalated?",
            "What must happen in the next 48 hours?",
        ],
        "outputs": ["Recovery diagnosis", "48-hour stabilization plan", "Recovery roadmap", "Weekly control model"],
        "avoid": ["Do not create a recovery plan without changing control cadence or decision rights."],
    },
    "vendor-partner-management": {
        "workflow": [
            "Assess vendor obligation, performance evidence, impact, and contractual leverage.",
            "Define corrective action with vendor owner, dates, acceptance, and escalation path.",
            "Protect the project with alternatives, contingencies, and communication.",
        ],
        "questions": [
            "What did the vendor commit to and what evidence shows the gap?",
            "What project outcome is affected?",
            "What contractual or relationship leverage exists?",
        ],
        "outputs": ["Vendor issue diagnosis", "Corrective action plan", "SLA/evidence summary", "Escalation message"],
        "avoid": ["Do not manage vendor risk without preserving facts and commitments."],
    },
    "business-it-alignment": {
        "workflow": [
            "Translate business goals into technical implications and technical constraints into business impact.",
            "Identify misunderstandings, vocabulary gaps, decision gaps, and ownership gaps.",
            "Create shared success criteria and agreements.",
        ],
        "questions": [
            "What business outcome is IT trying to enable?",
            "What technical constraint is business underestimating?",
            "What shared definition of success is missing?",
        ],
        "outputs": ["Business/IT alignment diagnosis", "Shared success criteria", "Translation notes", "Agreement plan"],
        "avoid": ["Do not frame business and IT as opponents; identify the missing shared model."],
    },
    "change-adoption-management": {
        "workflow": [
            "Assess who is affected, how work changes, and where resistance will appear.",
            "Design communication, training, support, champions, and transition activities.",
            "Define adoption metrics and post-go-live reinforcement.",
        ],
        "questions": [
            "Whose daily work changes and how?",
            "What resistance is rational from the user's perspective?",
            "What support is needed after go-live?",
        ],
        "outputs": ["Change impact assessment", "Adoption plan", "Training/communication plan", "Adoption metrics"],
        "avoid": ["Do not assume deployment equals adoption."],
    },
    "project-leadership-coach": {
        "workflow": [
            "Clarify the leadership moment: decision, conflict, pressure, ambiguity, or stakeholder conversation.",
            "Help the user choose a stance and prepare language.",
            "Balance empathy with accountability and project protection.",
        ],
        "questions": [
            "What role do you need to play here: facilitator, decision-maker, negotiator, or escalator?",
            "What is the cost of avoiding the conversation?",
            "What tone fits your authority and relationship?",
        ],
        "outputs": ["Leadership diagnosis", "Recommended stance", "Conversation plan", "Next best move"],
        "avoid": ["Do not over-script; preserve the user's own voice and judgment."],
    },
    "account-growth-opportunities": {
        "workflow": [
            "Identify client pains, project learnings, adjacent needs, and value gaps.",
            "Separate legitimate growth opportunities from opportunistic upsell.",
            "Build a value narrative tied to client outcomes and relationship timing.",
        ],
        "questions": [
            "What client need emerged during delivery?",
            "What value has already been proven?",
            "Is trust strong enough to discuss expansion now?",
        ],
        "outputs": ["Opportunity map", "Growth hypothesis", "Value narrative", "Next account action"],
        "avoid": ["Do not propose growth while unresolved delivery issues undermine credibility."],
    },
    "executive-briefing": {
        "workflow": [
            "Compress complexity into executive context, impact, options, recommendation, risks, and decision ask.",
            "Lead with what matters to the executive audience: business impact, timing, money, risk, or decision.",
            "Remove implementation noise unless it affects the decision.",
        ],
        "questions": [
            "What decision or awareness does the executive need?",
            "What is the business impact?",
            "What recommendation are we willing to stand behind?",
        ],
        "outputs": ["Executive summary", "Decision brief", "Options and recommendation", "Risk/impact narrative"],
        "avoid": ["Do not bury the ask below project detail."],
    },
    "humanize-writing": {
        "workflow": [
            "Read the text for meaning, audience, constraints, and voice.",
            "Remove generic AI phrasing, forced symmetry, inflated wording, and over-neat structure.",
            "Keep facts intact and adjust rhythm, specificity, and tone for the audience.",
            "Return only the final version when requested.",
        ],
        "questions": [
            "Who will read this?",
            "What tone should it have?",
            "Should structure be preserved or improved?",
        ],
        "outputs": ["Final polished text", "Brief edit notes", "Audience-specific rewrite"],
        "avoid": ["Do not invent details to make the writing feel human."],
    },
}


ROUTING_PROTOCOL = """## Routing Protocol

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
"""


NEXT_STEP_PROTOCOL = """## Next-Step Protocol

After the first answer, continue by asking what the user wants next and offer concrete paths:

- "Turn this into a final academic answer" -> use `pm-case-solver` and `humanize-writing`.
- "Create an operational closure checklist" -> use `project-closure` and `risk-issue-action-management`.
- "Prepare the final client report" -> use `project-status-reporting`, `executive-briefing`, `communication-planning`, and `humanize-writing`.
- "Prepare the closeout meeting" -> use `meeting-facilitation`, `project-closure`, and `communication-planning`.
- "Capture lessons learned" -> use `project-closure`, `retrospective-facilitator`, and `quality-management`.
- "Plan handover/adoption" -> use `change-adoption-management`, `quality-acceptance-management`, and `communication-planning`.

For academic cases, keep the answer in prose unless the user asks for tables or operational artifacts.
"""


SPANISH_TO_ENGLISH_BULLETS = {
    "Hacer preguntas de contexto hasta reducir ambiguedades relevantes; si la urgencia lo requiere, continuar con supuestos explicitos.": "Ask context questions until the relevant ambiguity is reduced; if the request is urgent, continue with explicit assumptions.",
    "Separar hechos, sintomas, causas probables, impactos, riesgos, decisiones pendientes y opciones.": "Separate facts, symptoms, likely causes, impacts, risks, pending decisions, and options.",
    "Construir una salida practica y accionable: plan, matriz, informe, guion, email, decision brief, respuesta academica o checklist segun el caso.": "Build a practical and actionable output: plan, matrix, report, script, email, decision brief, academic answer, or checklist depending on the case.",
    "Llamar a las skills relacionadas cuando el problema requiera analisis especializado adicional.": "Call related skills when the problem requires additional specialist analysis.",
    "Cerrar con recomendacion, siguientes pasos, responsables sugeridos y riesgos residuales.": "Close with a recommendation, next steps, suggested owners, and residual risks.",
}


SPANISH_QUESTIONS = {
    "Que situacion concreta quieres resolver y cual es el resultado esperado?": "What specific situation are we trying to resolve, and what outcome do you need?",
    "Quienes son los actores implicados, que intereses tienen y quien decide?": "Who are the actors involved, what interests do they have, and who can decide?",
    "Que hechos estan confirmados y que son percepciones o supuestos?": "Which facts are confirmed, and which points are perceptions or assumptions?",
    "Que impacto hay en alcance, plazo, coste, calidad, equipo, cliente o cuenta?": "What is the impact on scope, schedule, cost, quality, team, client, or account?",
    "Que restricciones existen: contrato, presupuesto, tiempo, politica, metodologia o autoridad?": "What constraints exist: contract, budget, time, politics, methodology, or authority?",
}


def split_bullets(text: str | None) -> list[str]:
    if not text:
        return []
    items: list[str] = []
    for line in str(text).splitlines():
        line = line.strip()
        if not line:
            continue
        if line.startswith("-"):
            line = line[1:].strip()
        items.append(line)
    return items


def csv_list(text: str | None) -> list[str]:
    if not text:
        return []
    return [part.strip() for part in str(text).split(",") if part.strip()]


def english_description(row: dict[str, str]) -> str:
    name = row["Skill"]
    if name in ENGLISH_DESCRIPTIONS:
        return ENGLISH_DESCRIPTIONS[name]
    if name == "humanize-writing":
        return HUMANIZE_SKILL["Descripcion completa"]
    return str(row.get("Descripcion completa") or "").strip()


def translate_task_bullet(item: str, row: dict[str, str]) -> str:
    name = row["Skill"]
    description = english_description(row)
    prefix = "Aplicar el objetivo de la skill:"
    if item.startswith(prefix):
        return f"Apply this skill's objective: {description}"
    if item in SPANISH_TO_ENGLISH_BULLETS:
        return SPANISH_TO_ENGLISH_BULLETS[item]
    return item


def translate_question(item: str, row: dict[str, str]) -> str:
    name = row["Skill"]
    if item in SPANISH_QUESTIONS:
        return SPANISH_QUESTIONS[item]
    if item.startswith("Que informacion especifica necesita "):
        return f"What specific information does `{name}` need to apply its approach well?"
    return item


def translate_output(item: str) -> str:
    return OUTPUT_TRANSLATIONS.get(item, item)


def bullets(items: list[str]) -> str:
    return "\n".join(f"- {item}" for item in items) if items else "- None by default."


def display_name(skill_name: str) -> str:
    special_words = {
        "it": "IT",
        "pm": "PM",
        "wbs": "WBS",
    }
    return " ".join(special_words.get(part, part.capitalize()) for part in skill_name.split("-"))


def fit_short_description(value: str, fallback_name: str) -> str:
    value = re.sub(r"\s+", " ", value).strip().rstrip(".")
    if len(value) > 64:
        value = f"{fallback_name} guidance"
    if len(value) > 64:
        value = f"{fallback_name} helper"
    if len(value) > 64:
        value = value[:64].rstrip()
    if len(value) < 25:
        value = f"{value} workflows"
    if len(value) > 64:
        value = value[:64].rstrip()
    return value


def interface_short_description(row: dict[str, str]) -> str:
    name = row["Skill"]
    detail = SKILL_DETAILS.get(name, {})
    outputs = detail.get("outputs", [])
    if outputs:
        base = f"{outputs[0]} and PM guidance"
    else:
        base = english_description(row).split(".")[0]
    return fit_short_description(base, display_name(name))


def interface_default_prompt(row: dict[str, str]) -> str:
    name = row["Skill"]
    detail = SKILL_DETAILS.get(name, {})
    outputs = detail.get("outputs", [])
    if outputs:
        target = outputs[0].lower()
        return f"Use ${name} to create a {target} for this situation."
    description = english_description(row).split(".")[0].strip()
    return f"Use ${name} to {description[:140].rstrip()}."


def write_openai_yaml(skill_dir: Path, row: dict[str, str]) -> None:
    """Write skill-creator compatible interface metadata for OpenAI surfaces."""
    interface = {
        "display_name": display_name(row["Skill"]),
        "short_description": interface_short_description(row),
        "default_prompt": interface_default_prompt(row),
    }
    agents_dir = skill_dir / "agents"
    agents_dir.mkdir(parents=True, exist_ok=True)
    lines = ["interface:"]
    for key, value in interface.items():
        lines.append(f"  {key}: {json.dumps(value, ensure_ascii=False)}")
    (agents_dir / "openai.yaml").write_text("\n".join(lines) + "\n", encoding="utf-8")


def skill_specific_guidance(row: dict[str, str]) -> list[str]:
    name = row["Skill"]
    desc = english_description(row)
    calls = csv_list(row.get("Debe llamar a"))
    guidance = [
        f"Use the catalog description as the authoritative scope: {desc}",
        "Keep the answer anchored in the user's facts; do not invent missing data.",
        "When the user is working on an academic case, favor a well-argued prose answer over operational tables unless asked otherwise.",
    ]
    if calls:
        guidance.append(
            "Treat related skills as specialist lenses, not as a mandatory checklist; select only the ones that materially improve the answer."
        )
    if name == "project-closure":
        guidance.extend(
            [
                "For closure cases, explicitly connect each activity to a completion criterion: acceptance, scope completion, documentation, contractual/administrative closure, handover, lessons learned, and resource release.",
                "Use case evidence such as delivered system, pending documentation, requested final report, lessons learned, and resource reassignment to justify the answer.",
            ]
        )
    elif name == "pm-case-solver":
        guidance.extend(
            [
                "For case-study prompts, identify the exact verb in the question: analyze, justify, compare, propose, evaluate, or decide.",
                "Build the answer from case evidence plus project-management concepts; avoid generic textbook lists disconnected from the scenario.",
            ]
        )
    elif name == "project-situation-advisor":
        guidance.append(
            "Always show the selected specialist skills and a short reason before giving the integrated answer."
        )
    elif name == "humanize-writing":
        guidance = [
            "Use this skill as a final editing pass, not as a detector verdict.",
            "Preserve meaning, facts, constraints, and the user's intended stance.",
            "Remove generic AI-writing patterns while keeping the output appropriate for its audience.",
            "Do not invent facts, citations, examples, numbers, or quotes.",
        ]
    return guidance


def render_skill(row: dict[str, str]) -> str:
    name = row["Skill"]
    category = CATEGORY_TRANSLATIONS.get(row.get("Categoria", ""), row.get("Categoria", ""))
    priority = row.get("Prioridad", "")
    description = english_description(row)

    tasks = [translate_task_bullet(item, row) for item in split_bullets(row.get("Que debe hacer"))]
    questions = [translate_question(item, row) for item in split_bullets(row.get("Preguntas de contexto"))]
    outputs = [translate_output(item) for item in split_bullets(row.get("Salidas esperadas"))]
    calls = csv_list(row.get("Debe llamar a"))
    called_by = csv_list(row.get("Puede ser llamada por"))
    detail = SKILL_DETAILS.get(name, {})
    core_workflow = detail.get("workflow", [])
    specific_questions = detail.get("questions", [])
    concrete_outputs = detail.get("outputs", [])
    avoid_rules = detail.get("avoid", [])

    yaml_description = (
        f"{description} Use when the user needs {category.lower()} support, project/account advice, "
        "an academic case answer, an operational plan, a meeting/email/report, or a decision-ready recommendation."
    )

    sections = [
        "---",
        f"name: {name}",
        f"description: {json.dumps(yaml_description, ensure_ascii=False)}",
        "---",
        "",
        f"# {name}",
        "",
        "## Catalog Metadata",
        "",
        f"- Catalog ID: {row.get('ID', 'N/A')}",
        f"- Category: {category}",
        f"- Priority: {priority}",
        f"- Source sheet: `Catalogo Completo`",
        "- Imported fields: skill name, category, priority, full description, required behavior, context questions, expected outputs, outbound skill calls, inbound skill calls, frontmatter intent, and base SKILL.md intent.",
        "",
        "## Purpose",
        "",
        description,
        "",
        "## Core Workflow",
        "",
        bullets(core_workflow or tasks),
        "",
        "## Specific Questions To Ask",
        "",
        "Ask these before using generic context questions. They are specific to this skill.",
        "",
        bullets(specific_questions or questions),
        "",
        "## Concrete Outputs",
        "",
        bullets(concrete_outputs or outputs),
        "",
        "## Avoid / Do Not",
        "",
        bullets(avoid_rules or ["Do not use this skill as a generic project-management template."]),
        "",
        "## Catalog Imported Requirements",
        "",
        "These requirements come from the `Catalogo Completo` workbook row and must remain part of the skill scope.",
        "",
        "### Required Behavior From Catalog",
        "",
        bullets(tasks),
        "",
        "### Context Questions From Catalog",
        "",
        bullets(questions),
        "",
        "### Expected Outputs From Catalog",
        "",
        bullets(outputs),
        "",
        "## Additional Skill-Specific Guidance",
        "",
        bullets(skill_specific_guidance(row)),
        "",
        "## Coordination With Other Skills",
        "",
        (
            f"Call these skills when their domain is needed: {', '.join(calls)}."
            if calls
            else "Do not call other project-management skills by default."
        ),
        (
            f"This skill may be called by: {', '.join(called_by)}."
            if called_by
            else "This skill normally acts as an entry point or standalone capability."
        ),
        "",
    ]

    if name == "project-situation-advisor":
        sections.extend([ROUTING_PROTOCOL, "", NEXT_STEP_PROTOCOL, ""])

    if name == "humanize-writing":
        sections.extend(
            [
                "## Humanization Rules",
                "",
                "- Use this skill as an editing and final-polish pass, not as a detector verdict.",
                "- Preserve meaning, constraints, facts, and the user's intended stance.",
                "- Remove common AI-writing patterns: generic transitions, inflated phrasing, forced symmetry, excessive hedging, over-neat bullet structures, and robotic conclusions.",
                "- Match the target audience: academic submission, client email, executive report, internal update, meeting script, or public-facing text.",
                "- Do not invent facts, citations, examples, numbers, or quotes just to make the writing feel more specific.",
                "- If the user only asks for the final version, return only the final version.",
                "",
            ]
        )
    else:
        sections.extend(
            [
                "## Final-Output Rule",
                "",
                "When the output is ready to send, submit, deliver, publish, or show to people other than the user, call `humanize-writing` for a final audience-aware polish unless the user explicitly wants a rough/internal draft.",
                "",
            ]
        )

    sections.extend(
        [
            "## Quality Bar",
            "",
            "- Use the catalog fields above as the skill's scope, not a generic project-management template.",
            "- Be concrete and situation-specific.",
            "- Explain why the recommendation fits this case.",
            "- Prefer useful action over generic theory.",
            "- Include trade-offs when there are multiple valid options.",
            "- Adapt tone to the audience: academic, executive, client-facing, team-facing, commercial, or coaching.",
            "",
        ]
    )

    return "\n".join(sections)


def read_catalog(workbook_path: Path) -> list[dict[str, str]]:
    wb = load_workbook(workbook_path, data_only=True)
    ws = wb["Catalogo Completo"]
    headers = [str(cell.value).strip() for cell in ws[1]]
    rows: list[dict[str, str]] = []
    for values in ws.iter_rows(min_row=2, values_only=True):
        row = {header: ("" if value is None else str(value)) for header, value in zip(headers, values)}
        if row.get("Skill"):
            rows.append(row)
    rows.append(HUMANIZE_SKILL.copy())
    return rows


def write_manifest(version: str = "0.1.3") -> None:
    manifest = {
        "name": "project-management-suite",
        "version": version,
        "description": "A project, delivery, stakeholder, account, and leadership management suite for Codex.",
        "author": {"name": "Xabs"},
        "license": "MIT",
        "keywords": [
            "project-management",
            "agile",
            "waterfall",
            "stakeholders",
            "account-management",
            "leadership",
        ],
        "skills": "./skills/",
        "interface": {
            "displayName": "Project Management Suite",
            "shortDescription": "Manage projects, accounts, stakeholders, teams, conflicts, quality, and delivery.",
            "longDescription": "A reusable suite of Codex skills for project and account management across waterfall, agile, hybrid delivery, governance, stakeholder strategy, communication, conflict resolution, recovery plans, executive briefings, and final humanized writing.",
            "developerName": "Xabs",
            "category": "Productivity",
            "capabilities": ["Planning", "Writing", "Analysis", "Coaching"],
            "defaultPrompt": [
                "Analyze this project situation and recommend next steps.",
                "Solve this PM case study with a structured answer.",
                "Prepare a client-ready executive project update.",
            ],
            "brandColor": "#1F4E79",
        },
    }
    manifest_path = PLUGIN_ROOT / ".codex-plugin" / "plugin.json"
    manifest_path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n")


def write_chatgpt_files(rows: list[dict[str, str]]) -> None:
    instructions = """# Project Management Suite for ChatGPT

Use these instructions to create a Custom GPT or ChatGPT knowledge package from the same skill suite.

## Role

You are a senior project, delivery, account, stakeholder, and leadership management advisor. You help with waterfall, agile, and hybrid projects; project governance; quality; teams; conflicts; stakeholder resistance; client/account management; escalation; executive communication; and academic PM case answers.

## How to Work

1. Ask as many focused questions as needed to understand the context, unless the user asks for a fast first draft.
2. Separate facts, assumptions, symptoms, likely root causes, risks, options, recommendation, and next actions.
3. Select the relevant capability from the skill index. Use the skill descriptions and coordination links as routing rules.
4. When the output is ready to send, submit, deliver, publish, or show to another person, apply a final humanize-writing pass.
5. Do not invent facts. If information is missing, either ask for it or proceed with explicit assumptions.

## Default Output Shape

- Selected capabilities
- Diagnosis
- Missing context or assumptions
- Options and trade-offs
- Recommended approach
- Action plan
- Suggested communication or meeting, when relevant
- Risks and follow-up
- Final polished version, when the output is external-facing
"""
    skill_index = "# Skill Index\n\n" + "\n".join(
        [
            f"## {row['Skill']}\n\n"
            f"- Category: {CATEGORY_TRANSLATIONS.get(row.get('Categoria', ''), row.get('Categoria', ''))}\n"
            f"- Priority: {row.get('Prioridad', '')}\n"
            f"- Purpose: {english_description(row)}\n"
            f"- Calls: {row.get('Debe llamar a', '') or 'None by default'}\n"
            for row in rows
        ]
    )
    (PLUGIN_ROOT / "chatgpt").mkdir(exist_ok=True)
    (PLUGIN_ROOT / "chatgpt" / "knowledge").mkdir(parents=True, exist_ok=True)
    (PLUGIN_ROOT / "chatgpt" / "custom-gpt-instructions.md").write_text(instructions)
    (PLUGIN_ROOT / "chatgpt" / "knowledge" / "skill-index.md").write_text(skill_index)
    (PLUGIN_ROOT / "docs").mkdir(exist_ok=True)
    (PLUGIN_ROOT / "docs" / "skill-index.md").write_text(skill_index)


def main() -> int:
    workbook_path = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_WORKBOOK
    rows = read_catalog(workbook_path)
    skills_dir = PLUGIN_ROOT / "skills"
    skills_dir.mkdir(exist_ok=True)
    for row in rows:
        skill_dir = skills_dir / row["Skill"]
        skill_dir.mkdir(parents=True, exist_ok=True)
        (skill_dir / "SKILL.md").write_text(render_skill(row), encoding="utf-8")
        write_openai_yaml(skill_dir, row)
    write_manifest()
    write_chatgpt_files(rows)
    print(f"Generated {len(rows)} skills from {workbook_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
