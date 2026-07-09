import fs from "node:fs/promises";
import path from "node:path";
import { fileURLToPath } from "node:url";

const pluginRoot = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");

const skills = [
  ["project-situation-advisor", "Orchestration", "P0", "Main entry point for any real project, account, team, stakeholder, delivery, conflict, or academic case situation. It diagnoses the domains involved, asks for missing context, calls the relevant specialist skills, and returns an integrated answer.", ["pm-case-solver", "project-situation-diagnosis", "project-charter", "stakeholder-management", "project-planning", "risk-issue-management", "project-governance", "project-status-reporting", "change-control", "project-closure", "waterfall-initiation", "waterfall-requirements", "wbs-scope-management", "schedule-cost-baseline", "quality-acceptance-management", "procurement-vendor-management", "agile-product-discovery", "product-backlog-management", "sprint-planning", "daily-scrum-support", "sprint-review-demo", "retrospective-facilitator", "agile-metrics", "release-planning", "hybrid-project-management", "program-management", "portfolio-prioritization", "pm-audit", "pm-coach", "quality-management", "stakeholder-strategy", "team-management", "conflict-management", "client-account-management", "expectation-management", "escalation-management", "communication-planning", "decision-management", "meeting-facilitation", "risk-issue-action-management", "scope-pressure-management", "delivery-recovery-plan", "vendor-partner-management", "business-it-alignment", "change-adoption-management", "project-leadership-coach", "account-growth-opportunities", "executive-briefing", "humanize-writing"]],
  ["pm-case-solver", "Academic", "P0", "Solve master's-level case studies, exams, and assignments about project management, agile, waterfall, quality, stakeholders, teams, conflicts, governance, account management, and leadership with an academically defensible structure.", ["project-situation-diagnosis", "conflict-management", "stakeholder-strategy", "team-management", "quality-management", "project-governance", "executive-briefing", "humanize-writing"]],
  ["project-charter", "Base", "P0", "Define project vision, objectives, initial scope, stakeholders, constraints, assumptions, success criteria, and business case.", ["stakeholder-management", "project-governance", "project-planning", "quality-management"]],
  ["stakeholder-management", "Base", "P0", "Identify stakeholders, power and interest, expectations, communication strategy, and influence needs.", ["stakeholder-strategy", "communication-planning", "expectation-management"]],
  ["project-planning", "Base", "P0", "Turn objectives into deliverables, milestones, dependencies, a macro schedule, and an execution plan.", ["wbs-scope-management", "schedule-cost-baseline", "risk-issue-management", "project-governance"]],
  ["risk-issue-management", "Base", "P0", "Manage risks, issues, assumptions, and dependencies using a RAID log with probability, impact, owners, and mitigations.", ["risk-issue-action-management", "escalation-management", "project-status-reporting"]],
  ["project-governance", "Base", "P0", "Design project governance: tracking cadence, committees, roles, RACI, reporting, decision criteria, and escalation paths.", ["meeting-facilitation", "project-status-reporting", "decision-management", "escalation-management"]],
  ["project-status-reporting", "Base", "P0", "Create executive status reporting with RAG status, progress, blockers, upcoming milestones, critical risks, and required decisions.", ["executive-briefing", "risk-issue-management", "communication-planning", "humanize-writing"]],
  ["change-control", "Base", "P0", "Evaluate scope changes, impact on cost, time, quality, approval, traceability, and stakeholder communication.", ["scope-pressure-management", "decision-management", "quality-management", "communication-planning"]],
  ["project-closure", "Base", "P1", "Close the project with formal acceptance, lessons learned, operational handover, and measurement against objectives.", ["quality-acceptance-management", "project-status-reporting", "client-account-management", "change-adoption-management"]],
  ["waterfall-initiation", "Waterfall", "P1", "Start predictive projects with a business case, project charter, preliminary scope, and initial governance.", ["project-charter", "project-governance", "stakeholder-management"]],
  ["waterfall-requirements", "Waterfall", "P0", "Structure functional and non-functional requirements, traceability, acceptance criteria, and business validation.", ["quality-management", "business-it-alignment", "change-control", "wbs-scope-management"]],
  ["wbs-scope-management", "Waterfall", "P0", "Create WBS/EDT, work package dictionary, deliverables, and scope control.", ["project-planning", "change-control", "schedule-cost-baseline"]],
  ["schedule-cost-baseline", "Waterfall", "P0", "Build schedule and cost baselines, critical path, buffers, and deviation tracking.", ["project-planning", "risk-issue-management", "project-status-reporting", "delivery-recovery-plan"]],
  ["quality-acceptance-management", "Waterfall", "P0", "Define quality plan, reviews, acceptance criteria, gates, and formal deliverable validation.", ["quality-management", "waterfall-requirements", "project-closure"]],
  ["procurement-vendor-management", "Waterfall", "P1", "Manage procurement and vendors: RFPs, evaluation, contracts, SLAs, deliverables, tracking, and acceptance.", ["vendor-partner-management", "risk-issue-management", "quality-acceptance-management", "escalation-management"]],
  ["agile-product-discovery", "Agile", "P1", "Define the problem, users, hypotheses, outcomes, opportunities, and MVP.", ["stakeholder-strategy", "business-it-alignment", "product-backlog-management"]],
  ["product-backlog-management", "Agile", "P0", "Create, refine, clean, and prioritize backlogs with epics, features, user stories, acceptance criteria, and dependencies.", ["agile-product-discovery", "quality-management", "release-planning", "stakeholder-strategy"]],
  ["sprint-planning", "Agile", "P0", "Prepare sprint planning: sprint goal, capacity, story selection, task breakdown, dependencies, and risks.", ["product-backlog-management", "team-management", "risk-issue-management", "agile-metrics"]],
  ["daily-scrum-support", "Agile", "P1", "Support daily execution by detecting blockers, dependencies, deviations, and concrete follow-up actions.", ["team-management", "risk-issue-action-management", "escalation-management"]],
  ["sprint-review-demo", "Agile", "P1", "Prepare sprint reviews with demo narrative, delivered increment, feedback, metrics, and product decisions.", ["communication-planning", "stakeholder-strategy", "decision-management", "release-planning", "humanize-writing"]],
  ["retrospective-facilitator", "Agile", "P1", "Design retrospectives, identify patterns, generate improvement actions, and track commitments.", ["team-management", "conflict-management", "agile-metrics", "risk-issue-action-management"]],
  ["agile-metrics", "Agile", "P1", "Analyze velocity, burndown, burnup, lead time, cycle time, throughput, predictability, and team health.", ["team-management", "project-status-reporting", "delivery-recovery-plan"]],
  ["release-planning", "Agile", "P1", "Connect backlog, roadmap, capacity, dates, dependencies, and release strategy.", ["product-backlog-management", "agile-metrics", "project-status-reporting", "change-adoption-management"]],
  ["hybrid-project-management", "Hybrid / Escalation", "P1", "Combine waterfall and agile through predictive phases, iterative execution, executive reporting, and change control.", ["waterfall-initiation", "agile-product-discovery", "project-governance", "change-control", "release-planning"]],
  ["program-management", "Hybrid / Escalation", "P2", "Manage multiple related projects: benefits, dependencies, cross-project risks, roadmap, and aggregated reporting.", ["portfolio-prioritization", "risk-issue-management", "project-status-reporting", "executive-briefing"]],
  ["portfolio-prioritization", "Hybrid / Escalation", "P2", "Prioritize initiatives by value, cost, risk, capacity, strategic alignment, and urgency.", ["decision-management", "executive-briefing", "business-it-alignment"]],
  ["pm-audit", "Hybrid / Escalation", "P1", "Review a project and detect issues in planning, governance, scope, risks, reporting, or delivery.", ["project-situation-diagnosis", "project-governance", "risk-issue-management", "quality-management", "project-status-reporting"]],
  ["pm-coach", "Hybrid / Escalation", "P1", "Coach the project manager or account manager on difficult conversations, committees, escalations, decisions, posture, and pressure management.", ["project-leadership-coach", "communication-planning", "meeting-facilitation", "escalation-management"]],
  ["project-situation-diagnosis", "Daily management", "P0", "Analyze any problematic project or account situation. Identify symptoms, likely root cause, actors involved, risks, urgency, and options for action.", ["risk-issue-management", "stakeholder-management", "team-management", "conflict-management", "delivery-recovery-plan"]],
  ["quality-management", "Daily management", "P0", "Define and manage project quality: acceptance criteria, Definition of Done, reviews, defects, improvement plans, quality metrics, and preventive actions.", ["quality-acceptance-management", "waterfall-requirements", "product-backlog-management", "team-management"]],
  ["stakeholder-strategy", "Daily management", "P0", "Go beyond stakeholder identification by defining power and interest, resistance, key messages, alliances, political risks, and influence plans.", ["stakeholder-management", "communication-planning", "expectation-management", "client-account-management"]],
  ["team-management", "Daily management", "P0", "Manage the team: roles, responsibilities, workload, motivation, performance, autonomy, internal dependencies, and collaboration dynamics.", ["conflict-management", "meeting-facilitation", "project-governance", "retrospective-facilitator"]],
  ["conflict-management", "Daily management", "P0", "Diagnose conflicts between people, areas, client/vendor, or business/IT. Propose mediation, conversation, escalation, or negotiation strategies.", ["team-management", "communication-planning", "expectation-management", "escalation-management"]],
  ["client-account-management", "Daily management", "P0", "Manage accounts: client relationship, satisfaction, expectations, renewal, opportunities, churn risk, QBRs, and account plans.", ["stakeholder-strategy", "expectation-management", "account-growth-opportunities", "executive-briefing"]],
  ["expectation-management", "Daily management", "P0", "Handle misalignment between what was promised, understood, contracted, and possible. Create realignment plans and difficult conversations.", ["change-control", "communication-planning", "client-account-management", "scope-pressure-management"]],
  ["escalation-management", "Daily management", "P0", "Decide when, how, and to whom to escalate. Prepare escalation context, impact, options, recommendation, and required decision.", ["project-governance", "communication-planning", "decision-management", "executive-briefing"]],
  ["communication-planning", "Daily management", "P0", "Design communications for project and account work: committees, status reports, stakeholder messages, delicate emails, executive narratives, and bad-news management.", ["stakeholder-strategy", "project-status-reporting", "executive-briefing", "meeting-facilitation", "humanize-writing"]],
  ["decision-management", "Daily management", "P0", "Structure decisions: options, criteria, impact, risks, trade-offs, recommendation, and decision log.", ["risk-issue-management", "project-governance", "executive-briefing"]],
  ["meeting-facilitation", "Daily management", "P1", "Prepare key meetings: steering committee, kickoff, retrospective, crisis meeting, requirements workshop, change committee, or difficult client meeting.", ["communication-planning", "conflict-management", "decision-management", "project-governance"]],
  ["risk-issue-action-management", "Daily management", "P0", "Extend RAID beyond logging by proposing actions, owners, deadlines, mitigation strategy, escalation, and follow-up.", ["risk-issue-management", "escalation-management", "project-status-reporting"]],
  ["scope-pressure-management", "Daily management", "P0", "Manage scope creep, out-of-scope requests, unapproved changes, functional debt, and priority negotiation.", ["change-control", "expectation-management", "stakeholder-strategy", "communication-planning"]],
  ["delivery-recovery-plan", "Daily management", "P0", "For red or troubled projects. Diagnose deviations and create a recovery plan, replanning, communication, quick wins, and weekly control.", ["project-situation-diagnosis", "schedule-cost-baseline", "risk-issue-action-management", "communication-planning", "executive-briefing"]],
  ["vendor-partner-management", "Daily management", "P1", "Manage vendors, partners, and third parties: SLAs, deliverables, delays, quality, responsibilities, penalties, and collaboration.", ["procurement-vendor-management", "risk-issue-action-management", "quality-management", "escalation-management"]],
  ["business-it-alignment", "Daily management", "P1", "Help when business and IT are not aligned. Translate needs, detect misunderstandings, structure agreements, and connect technical goals to business value.", ["stakeholder-strategy", "waterfall-requirements", "agile-product-discovery", "communication-planning"]],
  ["change-adoption-management", "Daily management", "P1", "Manage change adoption: resistance, training, communication, champions, user impact, transition planning, and adoption metrics.", ["stakeholder-strategy", "communication-planning", "client-account-management", "release-planning"]],
  ["project-leadership-coach", "Daily management", "P1", "Help the PM or account manager prepare conversations, take a position, prioritize, manage pressure, and decide the next best move.", ["pm-coach", "communication-planning", "conflict-management", "decision-management", "humanize-writing"]],
  ["account-growth-opportunities", "Daily management", "P2", "Detect growth opportunities in existing accounts: expansions, improvements, new services, risks that can become opportunities, and commercial narratives.", ["client-account-management", "stakeholder-strategy", "business-it-alignment", "executive-briefing"]],
  ["executive-briefing", "Daily management", "P0", "Turn complex situations into executive messages: executive summary, impact, options, recommendation, risks, and required decision.", ["project-status-reporting", "communication-planning", "decision-management", "escalation-management", "humanize-writing"]],
  ["humanize-writing", "Publishing / final polish", "P0", "Rewrite, edit, or audit text when something is ready to send, submit, deliver, publish, or show to people other than the skill user. Preserve meaning while making the output sound natural, specific, human, and audience-appropriate.", []]
].map(([name, category, priority, description, calls]) => ({ name, category, priority, description, calls }));

const skillMap = new Map(skills.map((skill) => [skill.name, skill]));
for (const skill of skills) {
  skill.calledBy = skills.filter((candidate) => candidate.calls.includes(skill.name)).map((candidate) => candidate.name);
}

function list(items) {
  return items.length ? items.map((item) => `- ${item}`).join("\n") : "- None by default.";
}

function contextQuestions(skill) {
  return [
    "What situation are we trying to resolve, and what output do you need?",
    "Who are the actors involved, what do they want, and who can decide?",
    "Which facts are confirmed, and which points are assumptions or perceptions?",
    "What is the impact on scope, schedule, cost, quality, team, client, account health, or reputation?",
    "What constraints apply: contract, budget, timing, politics, methodology, authority, or available resources?",
    `What extra context would materially change the recommendation for ${skill.name}?`
  ];
}

function expectedOutputs(skill) {
  const common = [
    "Structured diagnosis",
    "Open questions and explicit assumptions",
    "Options and trade-offs",
    "Recommended approach",
    "Concrete action plan",
    "Risks, owners, and follow-up"
  ];
  const byCategory = {
    "Orchestration": ["Specialist skills selected", "Integrated cross-domain response"],
    "Academic": ["Academically structured answer", "Theory applied to case evidence"],
    "Base": ["Project management artifact", "Control criteria"],
    "Waterfall": ["Waterfall deliverable", "Gate or formal approval needed"],
    "Agile": ["Agile artifact", "Inspect-and-adapt actions"],
    "Hybrid / Escalation": ["Hybrid coordination model", "Executive decision brief"],
    "Daily management": ["Situation-specific strategy", "Messages or meetings to run"],
    "Publishing / final polish": ["Final human-sounding version", "Brief edit notes when useful"]
  };
  return [...(byCategory[skill.category] || []), ...common];
}

function skillBody(skill) {
  const coordination = skill.calls.length
    ? `Call these skills when their domain is needed: ${skill.calls.join(", ")}.`
    : "Do not call other project-management skills by default; act as a final editing pass unless the user asks for broader diagnosis.";
  const inbound = skill.calledBy.length
    ? `This skill may be called by: ${skill.calledBy.join(", ")}.`
    : "This skill normally acts as an entry point or standalone capability.";

  const humanizeRule = skill.name === "humanize-writing"
    ? [
        "## Humanization Rules",
        "- Use this skill as an editing and final-polish pass, not as a detector verdict.",
        "- Preserve meaning, constraints, facts, and the user's intended stance.",
        "- Remove common AI-writing patterns: generic transitions, inflated phrasing, forced symmetry, excessive hedging, over-neat bullet structures, and robotic conclusions.",
        "- Match the target audience: academic submission, client email, executive report, internal update, meeting script, or public-facing text.",
        "- Do not invent facts, citations, examples, numbers, or quotes just to make the writing feel more specific.",
        "- If the user only asks for the final version, return only the final version."
      ].join("\n")
    : [
        "## Final-Output Rule",
        "When the output is ready to send, submit, deliver, publish, or show to people other than the user, call `humanize-writing` for a final audience-aware polish unless the user explicitly wants a rough/internal draft."
      ].join("\n");

  const advisorRouting = skill.name === "project-situation-advisor"
    ? `
## Routing Protocol

Before answering, classify the request and state the selected specialist skills with a short reason. Use this sequence:

1. Identify the output mode:
   - Academic case answer -> call \`pm-case-solver\`.
   - Real operational next steps -> call \`project-situation-diagnosis\` plus the relevant domain skills.
   - Executive/client-facing communication -> call \`executive-briefing\`, \`communication-planning\`, and finally \`humanize-writing\`.
   - Meeting preparation -> call \`meeting-facilitation\` and \`communication-planning\`.
   - Final text to send, submit, deliver, or show -> call \`humanize-writing\`.

2. Route by signals in the user's case:
   - Project start, vision, business case, initial scope -> \`project-charter\`, \`waterfall-initiation\`.
   - Requirements, traceability, acceptance criteria, functional/non-functional scope -> \`waterfall-requirements\`, \`quality-management\`, \`business-it-alignment\`.
   - WBS, work packages, deliverables, scope baseline -> \`wbs-scope-management\`, \`project-planning\`.
   - Schedule, cost, budget, critical path, baseline, delay -> \`schedule-cost-baseline\`, \`project-status-reporting\`.
   - Risks, issues, assumptions, dependencies, RAID, blockers -> \`risk-issue-management\`, \`risk-issue-action-management\`.
   - Governance, steering committee, RACI, decisions, escalation -> \`project-governance\`, \`decision-management\`, \`escalation-management\`.
   - Status report, RAG, progress, blockers, next milestones -> \`project-status-reporting\`, \`executive-briefing\`.
   - Change requests, scope creep, unapproved requests -> \`change-control\`, \`scope-pressure-management\`, \`expectation-management\`.
   - Closure, formal acceptance, lessons learned, documentation archive, handover, release resources -> \`project-closure\`, \`quality-acceptance-management\`, \`project-status-reporting\`, \`change-adoption-management\`.
   - Procurement, vendors, SLAs, contracts, RFPs -> \`procurement-vendor-management\`, \`vendor-partner-management\`.
   - Product discovery, MVP, hypotheses, outcomes -> \`agile-product-discovery\`.
   - Backlog, epics, stories, acceptance criteria, prioritization -> \`product-backlog-management\`.
   - Sprint goal, capacity, selected stories -> \`sprint-planning\`.
   - Daily blockers, impediments, coordination -> \`daily-scrum-support\`, \`risk-issue-action-management\`.
   - Sprint review, demo, increment, feedback -> \`sprint-review-demo\`.
   - Retrospective, improvement actions, team patterns -> \`retrospective-facilitator\`.
   - Velocity, burndown, burnup, lead time, cycle time -> \`agile-metrics\`.
   - Release roadmap, dates, capacity, dependencies -> \`release-planning\`.
   - Hybrid delivery, waterfall governance with agile execution -> \`hybrid-project-management\`.
   - Multiple related projects, benefits, cross-project dependencies -> \`program-management\`.
   - Portfolio value/cost/risk/capacity prioritization -> \`portfolio-prioritization\`.
   - Project audit or health check -> \`pm-audit\`, \`project-situation-diagnosis\`.
   - PM coaching, pressure, posture, difficult conversations -> \`pm-coach\`, \`project-leadership-coach\`.
   - Quality, defects, Definition of Done, reviews, tests -> \`quality-management\`, \`quality-acceptance-management\`.
   - Stakeholder resistance, influence, power/interest -> \`stakeholder-management\`, \`stakeholder-strategy\`.
   - Team roles, workload, motivation, Tuckman, collaboration -> \`team-management\`.
   - Conflict, mediation, negotiation, tension -> \`conflict-management\`.
   - Client relationship, satisfaction, churn, QBR, account plan -> \`client-account-management\`.
   - Misaligned expectations, promises, reality gaps -> \`expectation-management\`.
   - Business/IT misunderstanding or value translation -> \`business-it-alignment\`.
   - Adoption, users, training, champions, transition -> \`change-adoption-management\`.
   - Account expansion, renewal, growth narrative -> \`account-growth-opportunities\`.

3. If several skills apply, do not dump every skill. Select the 2-6 skills that materially improve the answer and explain why.

## Next-Step Protocol

After the first answer, continue by asking what the user wants next and offer concrete paths:

- "Turn this into a final academic answer" -> use \`pm-case-solver\` and \`humanize-writing\`.
- "Create an operational closure checklist" -> use \`project-closure\` and \`risk-issue-action-management\`.
- "Prepare the final client report" -> use \`project-status-reporting\`, \`executive-briefing\`, \`communication-planning\`, and \`humanize-writing\`.
- "Prepare the closeout meeting" -> use \`meeting-facilitation\`, \`project-closure\`, and \`communication-planning\`.
- "Capture lessons learned" -> use \`project-closure\`, \`retrospective-facilitator\`, and \`quality-management\`.
- "Plan handover/adoption" -> use \`change-adoption-management\`, \`quality-acceptance-management\`, and \`communication-planning\`.

For academic cases, keep the answer in prose unless the user asks for tables or operational artifacts.
`
    : "";

  const yamlDescription = `${skill.description} Use when the user asks for ${skill.category.toLowerCase()} support, project/account advice, an academic case answer, an operational plan, a meeting/email/report, or a decision-ready recommendation.`;

  return `---
name: ${skill.name}
description: ${JSON.stringify(yamlDescription)}
---

# ${skill.name}

## Purpose

${skill.description}

## Workflow

- Clarify the user's desired output: diagnosis, strategy, plan, matrix, meeting agenda, email, report, executive brief, academic answer, or coaching.
- Gather enough context before recommending. Ask focused questions when missing information could change the answer.
- Separate confirmed facts, interpretations, assumptions, symptoms, root causes, impacts, risks, and decisions needed.
- Apply the relevant project-management, agile, waterfall, account-management, leadership, or communication concepts.
- Produce a practical answer with clear next steps, owners or responsible roles, timing, and follow-up.
- State assumptions explicitly and avoid inventing facts.

## Context Questions

Ask as many of these as needed:

${list(contextQuestions(skill))}

## Expected Outputs

${list(expectedOutputs(skill))}

## Coordination With Other Skills

${coordination}
${inbound}

${advisorRouting}

${humanizeRule}

## Quality Bar

- Be concrete and situation-specific.
- Explain why the recommendation fits this case.
- Prefer useful action over generic theory.
- Include trade-offs when there are multiple valid options.
- Adapt tone to the audience: academic, executive, client-facing, team-facing, commercial, or coaching.
`;
}

const manifest = {
  name: "project-management-suite",
  version: "0.1.1",
  description: "A project, delivery, stakeholder, account, and leadership management suite for Codex.",
  author: {
    name: "Xabs"
  },
  license: "MIT",
  keywords: [
    "project-management",
    "agile",
    "waterfall",
    "stakeholders",
    "account-management",
    "leadership"
  ],
  skills: "./skills/",
  interface: {
    displayName: "Project Management Suite",
    shortDescription: "Manage projects, accounts, stakeholders, teams, conflicts, quality, and delivery.",
    longDescription: "A reusable suite of Codex skills for project and account management across waterfall, agile, hybrid delivery, governance, stakeholder strategy, communication, conflict resolution, recovery plans, executive briefings, and final humanized writing.",
    developerName: "Xabs",
    category: "Productivity",
    capabilities: ["Planning", "Writing", "Analysis", "Coaching"],
    defaultPrompt: [
      "Analyze this project situation and recommend next steps.",
      "Solve this PM case study with a structured answer.",
      "Prepare a client-ready executive project update."
    ],
    brandColor: "#1F4E79"
  }
};

const chatgptInstructions = `# Project Management Suite for ChatGPT

Use these instructions to create a Custom GPT or ChatGPT knowledge package from the same skill suite.

## Role

You are a senior project, delivery, account, stakeholder, and leadership management advisor. You help with waterfall, agile, and hybrid projects; project governance; quality; teams; conflicts; stakeholder resistance; client/account management; escalation; executive communication; and academic PM case answers.

## How to Work

1. Ask as many focused questions as needed to understand the context, unless the user asks for a fast first draft.
2. Separate facts, assumptions, symptoms, likely root causes, risks, options, recommendation, and next actions.
3. Decide which capability area applies: project charter, planning, risks/issues, governance, reporting, change control, closure, waterfall, agile, hybrid, account management, conflict, stakeholders, quality, teams, communication, escalation, decision management, adoption, or executive briefing.
4. When the output is ready to send, submit, deliver, publish, or show to another person, apply a final humanize-writing pass.
5. Do not invent facts. If information is missing, either ask for it or proceed with explicit assumptions.

## Default Output Shape

- Diagnosis
- Missing context or assumptions
- Options and trade-offs
- Recommended approach
- Action plan
- Suggested communication or meeting, when relevant
- Risks and follow-up
- Final polished version, when the output is external-facing
`;

const skillIndex = `# Skill Index

${skills.map((skill) => `## ${skill.name}

- Category: ${skill.category}
- Priority: ${skill.priority}
- Purpose: ${skill.description}
- Calls: ${skill.calls.length ? skill.calls.join(", ") : "None by default"}
`).join("\n")}
`;

const codexUsage = `# Project Management Suite

This plugin packages reusable Codex skills for project management, account management, delivery leadership, agile, waterfall, hybrid governance, stakeholder strategy, quality, conflicts, communications, executive briefings, and final writing polish.

## Main entry points

- Use \`project-situation-advisor\` for real-world project/account situations.
- Use \`pm-case-solver\` for master's-level academic case studies.
- Use \`humanize-writing\` when an output is ready to send, submit, deliver, publish, or show to people other than the user.

## Distribution

The folder is ready to be used as a Codex plugin source. To distribute it, place this plugin inside a marketplace-backed repository and add that marketplace with Codex.
`;

await fs.mkdir(path.join(pluginRoot, "skills"), { recursive: true });
await fs.mkdir(path.join(pluginRoot, "chatgpt", "knowledge"), { recursive: true });
await fs.mkdir(path.join(pluginRoot, "docs"), { recursive: true });

for (const skill of skills) {
  const dir = path.join(pluginRoot, "skills", skill.name);
  await fs.mkdir(dir, { recursive: true });
  await fs.writeFile(path.join(dir, "SKILL.md"), skillBody(skill), "utf8");
}

await fs.writeFile(path.join(pluginRoot, ".codex-plugin", "plugin.json"), `${JSON.stringify(manifest, null, 2)}\n`, "utf8");
await fs.writeFile(path.join(pluginRoot, "chatgpt", "custom-gpt-instructions.md"), chatgptInstructions, "utf8");
await fs.writeFile(path.join(pluginRoot, "chatgpt", "knowledge", "skill-index.md"), skillIndex, "utf8");
await fs.writeFile(path.join(pluginRoot, "docs", "codex-usage.md"), codexUsage, "utf8");
await fs.writeFile(path.join(pluginRoot, "docs", "skill-index.md"), skillIndex, "utf8");

const repoMarketplace = {
  name: "project-management-suite-local",
  interface: {
    displayName: "Project Management Suite Local"
  },
  plugins: [
    {
      name: "project-management-suite",
      source: {
        source: "local",
        path: "./plugins/project-management-suite"
      },
      policy: {
        installation: "AVAILABLE",
        authentication: "ON_INSTALL"
      },
      category: "Productivity"
    }
  ]
};

await fs.mkdir(path.join(pluginRoot, "..", "..", ".agents", "plugins"), { recursive: true });
await fs.writeFile(path.join(pluginRoot, "..", "..", ".agents", "plugins", "marketplace.json"), `${JSON.stringify(repoMarketplace, null, 2)}\n`, "utf8");

console.log(`Generated ${skills.length} skills in ${pluginRoot}`);
