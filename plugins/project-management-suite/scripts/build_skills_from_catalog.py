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
        "## What This Skill Must Do",
        "",
        bullets(tasks),
        "",
        "## Skill-Specific Guidance",
        "",
        bullets(skill_specific_guidance(row)),
        "",
        "## Context Questions",
        "",
        "Ask as many of these as needed. If the user needs a fast answer, continue with explicit assumptions.",
        "",
        bullets(questions),
        "",
        "## Expected Outputs",
        "",
        bullets(outputs),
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


def write_manifest(version: str = "0.1.2") -> None:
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
    write_manifest()
    write_chatgpt_files(rows)
    print(f"Generated {len(rows)} skills from {workbook_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
