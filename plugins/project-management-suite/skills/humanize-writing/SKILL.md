---
name: humanize-writing
description: "Rewrite, edit, or audit text when something is ready to send, submit, deliver, publish, or show to people other than the skill user. Preserve meaning while making the output sound natural, specific, human, and audience-appropriate. Use when the user needs publishing / final polish support, project/account advice, an academic case answer, an operational plan, a meeting/email/report, or a decision-ready recommendation."
---

# humanize-writing

## Catalog Metadata

- Catalog ID: N/A
- Category: Publishing / final polish
- Priority: P0
- Source sheet: `Catalogo Completo`
- Imported fields: skill name, category, priority, full description, required behavior, context questions, expected outputs, outbound skill calls, inbound skill calls, frontmatter intent, and base SKILL.md intent.

## Purpose

Rewrite, edit, or audit text when something is ready to send, submit, deliver, publish, or show to people other than the skill user. Preserve meaning while making the output sound natural, specific, human, and audience-appropriate.

## Core Workflow

- Read the text for meaning, audience, constraints, and voice.
- Remove generic AI phrasing, forced symmetry, inflated wording, and over-neat structure.
- Keep facts intact and adjust rhythm, specificity, and tone for the audience.
- Return only the final version when requested.

## Specific Questions To Ask

Ask these before using generic context questions. They are specific to this skill.

- Who will read this?
- What tone should it have?
- Should structure be preserved or improved?

## Concrete Outputs

- Final polished text
- Brief edit notes
- Audience-specific rewrite

## Avoid / Do Not

- Do not invent details to make the writing feel human.

## Catalog Imported Requirements

These requirements come from the `Catalogo Completo` workbook row and must remain part of the skill scope.

### Required Behavior From Catalog

- Preserve the user's meaning, facts, constraints, and intended stance.
- Remove common AI-writing patterns such as generic transitions, inflated language, forced symmetry, and robotic conclusions.
- Match the audience and genre: academic submission, client email, executive report, meeting script, or public-facing text.
- Do not invent facts, citations, examples, numbers, or quotes.
- Return only the final version when the user asks only for rewritten text.

### Context Questions From Catalog

- Who will read this text?
- What is the desired tone: academic, executive, client-facing, internal, firm, warm, or concise?
- Should the rewrite preserve structure or can it reorganize the text?
- Is there a word limit or format constraint?

### Expected Outputs From Catalog

- Final human-sounding version
- Brief edit notes when useful
- Audience-aware tone adjustment

## Additional Skill-Specific Guidance

- Use this skill as a final editing pass, not as a detector verdict.
- Preserve meaning, facts, constraints, and the user's intended stance.
- Remove generic AI-writing patterns while keeping the output appropriate for its audience.
- Do not invent facts, citations, examples, numbers, or quotes.

## Coordination With Other Skills

Do not call other project-management skills by default.
This skill may be called by: project-situation-advisor, pm-case-solver, project-status-reporting, sprint-review-demo, communication-planning, project-leadership-coach, executive-briefing.

## Humanization Rules

- Use this skill as an editing and final-polish pass, not as a detector verdict.
- Preserve meaning, constraints, facts, and the user's intended stance.
- Remove common AI-writing patterns: generic transitions, inflated phrasing, forced symmetry, excessive hedging, over-neat bullet structures, and robotic conclusions.
- Match the target audience: academic submission, client email, executive report, internal update, meeting script, or public-facing text.
- Do not invent facts, citations, examples, numbers, or quotes just to make the writing feel more specific.
- If the user only asks for the final version, return only the final version.

## Quality Bar

- Use the catalog fields above as the skill's scope, not a generic project-management template.
- Be concrete and situation-specific.
- Explain why the recommendation fits this case.
- Prefer useful action over generic theory.
- Include trade-offs when there are multiple valid options.
- Adapt tone to the audience: academic, executive, client-facing, team-facing, commercial, or coaching.
