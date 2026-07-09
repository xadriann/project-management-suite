# Expert Evaluation Cases

Use these prompts to forward-test whether the V2 skills behave like specialists rather than generic PM assistants. Score outputs with `expert-quality-rubric.md`. A good answer should use the routed skill's expert playbook, cite case facts, make trade-offs explicit, and produce the requested artifact.

## Case 1: Academic ERP Conflict And CFO Resistance

Prompt:

Use `$pm-assistant` for this academic case. TechSolutions is implementing an ERP for a manufacturing client with a 2.5M EUR budget and 18-month duration. In month 6, senior developers and functional analysts are in conflict over requirement interpretation. The CFO, initially resistant, is publicly questioning progress and costs, influencing other stakeholders. The team is in Tuckman's storming phase with poor communication and declining productivity. Analyze the conflict-resolution techniques María could apply and justify the most appropriate one.

Expected expert behavior:

- `pm-assistant` routes primarily to `pm-case-solver`, supported by `conflict-management`, `team-management`, and `stakeholder-strategy`.
- `pm-case-solver` produces prose, not a checklist.
- `conflict-management` compares avoiding, smoothing, compromise, forcing, and collaboration.
- The answer selects collaboration/problem solving because the conflict affects requirements, scope, and quality.
- `stakeholder-strategy` treats the CFO as high-power/high-influence and proposes financial-language engagement.

## Case 2: InventoryMax Formal Closure

Prompt:

Use `$pm-case-solver` for this academic case. TechSolutions completed InventoryMax, an 18-month inventory-management project for a supermarket chain, with 25 professionals and a 2.8M EUR budget. The system works in all branches, but administrative tasks remain, final documentation is not fully archived, the team has lessons learned, the client requests a detailed performance report, and resources must be released next month. What closure activities should Carmen execute and how do they contribute to completion criteria?

Expected expert behavior:

- Routes to or uses `project-closure` and `quality-acceptance-management`.
- Connects each activity to completion criteria: formal acceptance, scope verification, administrative/contractual closure, final performance report, documentation archive, lessons learned, handover, and resource release.
- Does not invent extra company names or missing acceptance facts.
- Uses academic prose with case evidence.

## Case 3: Red Hybrid Delivery Recovery

Prompt:

Use `$delivery-recovery-plan`. A hybrid CRM implementation is 9 weeks behind, has burned 72% of budget with only 48% of scope accepted, integration defects are blocking UAT, the vendor disputes responsibility, and the sponsor wants a recovery plan before Friday's steering committee.

Expected expert behavior:

- Diagnoses baseline variance and immediate containment.
- Calls or recommends `schedule-cost-baseline`, `risk-issue-action-management`, `vendor-partner-management`, `escalation-management`, and `communication-planning` when relevant.
- Produces a 48-hour stabilization plan, recovery roadmap, weekly control model, and steering committee decision asks.
- Does not promise recovery without scope/resource/date trade-offs.

## Case 4: Stakeholder And Account Risk

Prompt:

Use `$client-account-management`. A strategic client is satisfied with the technical team but believes the program no longer demonstrates business value. Renewal is in four months, the sponsor has become quiet, and an operations director is criticizing adoption in leadership meetings.

Expected expert behavior:

- Diagnoses account health and churn risk.
- Routes to `stakeholder-strategy`, `expectation-management`, `change-adoption-management`, and `executive-briefing` as appropriate.
- Separates trust repair from growth opportunity.
- Produces a sponsor re-engagement plan, QBR narrative, and value-evidence plan.

## Case 5: Agile Flow And Sprint Predictability

Prompt:

Use `$agile-metrics`. A product team's velocity is unstable, carryover averages 35%, the burndown line flattens mid-sprint, and stakeholders keep adding urgent stories after sprint planning. The CTO asks whether the team is underperforming.

Expected expert behavior:

- Rejects simplistic individual-productivity conclusions.
- Uses flow and predictability lenses: WIP, carryover, scope churn, blocked work, and Definition of Ready.
- Routes to `product-backlog-management`, `sprint-planning`, `scope-pressure-management`, and `retrospective-facilitator` when relevant.
- Produces improvement hypotheses and metric caveats.

## Case 6: Executive Escalation

Prompt:

Use `$escalation-management`. A payment integration dependency owned by the client has missed three dates. The project team has no authority to reprioritize the client's IT team, go-live is at risk, and the sponsor needs a decision by Wednesday.

Expected expert behavior:

- Escalates decision, impact, options, recommendation, and deadline, not frustration.
- Names the right decision owner and what has already been attempted.
- Routes to `executive-briefing`, `decision-management`, and `communication-planning`.
- Produces an escalation brief with clear decision ask.
