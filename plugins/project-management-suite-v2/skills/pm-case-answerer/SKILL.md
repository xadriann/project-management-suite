---
name: pm-case-answerer
description: Solve academic project-management case studies, exam prompts, and master's assignment questions. Use when the user provides a project/account scenario and asks for analysis, justification, recommended actions, theoretical concepts, waterfall/agile practices, stakeholder management, quality, closure, governance, conflict, team dynamics, or an answer ready to submit.
---

# PM Case Answerer

## Core Job

Produce strong academic answers that apply project-management theory to the specific case facts. The answer should read like a student who understands both the framework and the scenario.

## Workflow

1. Extract the exact question: identify the command verb, requested concepts, and expected deliverable.
2. Map case facts: actors, project type, budget/time, symptoms, constraints, pending activities, and consequences.
3. Select only the relevant PM concepts; do not dump a full textbook list.
4. Build the answer in prose: thesis, case evidence, concept application, justification, and conclusion.
5. Explain how each recommended activity contributes to the criterion in the question.
6. If the output is ready to submit, call `humanize-writing` as a final pass.

## Academic Style

- Prefer well-structured paragraphs over operational checklists unless the prompt asks for a plan, table, or artifact.
- Name the concept when useful, then immediately apply it to the case.
- Justify why the chosen technique fits better than alternatives when the prompt asks to analyze or evaluate.
- Use the case's names, facts, timing, budget, and constraints. Do not invent missing facts.

## Reference

Use `references/case-answer-patterns.md` for answer structures, common PM concepts, and the two seed cases.

## Output Shape

Use this default shape unless the user requests another format:

1. Direct answer to the question.
2. Case-based analysis using relevant concepts.
3. Recommended actions or activities.
4. Explanation of how those actions satisfy the requested criterion.
5. Brief conclusion.
