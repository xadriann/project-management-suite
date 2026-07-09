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

## Regenerating Skills From The Catalog

The workbook catalog is the source of truth for the skill definitions. To rebuild
the plugin skills from the `Catalogo Completo` sheet:

```bash
python3 plugins/project-management-suite/scripts/build_skills_from_catalog.py /path/to/especificacion_completa_skills_gestion_proyectos_cuentas.xlsx
```

The legacy `generate_plugin_files.mjs` command now delegates to the catalog
builder so the plugin is not regenerated from a hardcoded generic template.
