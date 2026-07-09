# Project Management Suite

A Codex and ChatGPT project management suite with reusable skills for agile, waterfall, hybrid delivery, stakeholder management, account management, conflict resolution, governance, reporting, and executive communication.

## What It Contains

- `plugins/project-management-suite/`: Codex plugin source.
- `.agents/plugins/marketplace.json`: local/repo marketplace entry for Codex.
- `plugins/project-management-suite/skills/`: 50 reusable skills.
- `plugins/project-management-suite/chatgpt/`: instructions and knowledge files for a Custom GPT-style setup.

## Main Entry Points

- `project-situation-advisor`: use for real project, account, stakeholder, delivery, team, or conflict situations.
- `pm-case-solver`: use for master's-level project management case studies.
- `humanize-writing`: use when an output is ready to send, submit, deliver, publish, or show to someone else.

## Codex Installation

From a local clone of this repository:

```bash
codex plugin marketplace add .
```

Then open the Codex plugin directory and install `project-management-suite`.

## Updating

After pulling new changes:

```bash
codex plugin marketplace upgrade
```

Start a new Codex thread after updating so the refreshed skills are loaded.
