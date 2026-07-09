#!/usr/bin/env python3
"""Validate Project Management Suite V2 expert-skill coverage.

This is intentionally stricter than skill-creator's quick validator. It checks
that every canonical skill has expert-oriented structure, a usable playbook,
OpenAI metadata, and valid call relationships.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

try:
    import yaml
except ImportError as exc:  # pragma: no cover - local environment guard
    raise SystemExit("PyYAML is required to validate openai.yaml files") from exc


PLUGIN_ROOT = Path(__file__).resolve().parents[1]
SKILLS_DIR = PLUGIN_ROOT / "skills"
CALL_MAP = PLUGIN_ROOT / "docs" / "skill-call-map.md"
EXPERT_RUBRIC = PLUGIN_ROOT / "docs" / "expert-quality-rubric.md"
EVALUATION_CASES = PLUGIN_ROOT / "docs" / "expert-evaluation-cases.md"

REQUIRED_SKILL_SECTIONS = [
    "## Expert Role",
    "## Operating Workflow",
    "## Core Context Questions",
    "## Expected Outputs",
    "## Coordination",
    "## Expert Quality Bar",
]

REQUIRED_PLAYBOOK_SECTIONS = [
    "## Expert Domain",
    "## Diagnostic Lenses",
    "## Expert Methods",
    "## Artifact Contract",
    "## Red Flags",
    "## Coordination",
    "## Default Expert Response Pattern",
    "## Expert Answer Rubric",
    "## Response Standard",
]

FORBIDDEN_TEXT = [
    "Catalog Metadata",
    "Catalog Imported Requirements",
    "Additional Skill-Specific Guidance",
    "Source sheet",
    "[TODO",
    "TODO:",
    "project-situation-advisor",
    "project-situation-router",
    "pm-case-answerer",
    "delivery-diagnosis",
    "stakeholder-account-strategy",
    "team-conflict-coach",
    "meeting-message-builder",
    "humanize-writing",
]

CANONICAL_SKILLS = {
    "pm-assistant",
    "pm-case-solver",
    "project-charter",
    "stakeholder-management",
    "project-planning",
    "risk-issue-management",
    "project-governance",
    "project-status-reporting",
    "change-control",
    "project-closure",
    "waterfall-initiation",
    "waterfall-requirements",
    "wbs-scope-management",
    "schedule-cost-baseline",
    "quality-acceptance-management",
    "procurement-vendor-management",
    "agile-product-discovery",
    "product-backlog-management",
    "sprint-planning",
    "daily-scrum-support",
    "sprint-review-demo",
    "retrospective-facilitator",
    "agile-metrics",
    "release-planning",
    "hybrid-project-management",
    "program-management",
    "portfolio-prioritization",
    "pm-audit",
    "pm-coach",
    "project-situation-diagnosis",
    "quality-management",
    "stakeholder-strategy",
    "team-management",
    "conflict-management",
    "client-account-management",
    "expectation-management",
    "escalation-management",
    "communication-planning",
    "decision-management",
    "meeting-facilitation",
    "risk-issue-action-management",
    "scope-pressure-management",
    "delivery-recovery-plan",
    "vendor-partner-management",
    "business-it-alignment",
    "change-adoption-management",
    "project-leadership-coach",
    "account-growth-opportunities",
    "executive-briefing",
}


def section_text(text: str, heading: str) -> str:
    pattern = rf"^{re.escape(heading)}\n\n(.*?)(?=\n## |\Z)"
    match = re.search(pattern, text, re.MULTILINE | re.DOTALL)
    return match.group(1).strip() if match else ""


def bullet_count(text: str) -> int:
    return len(re.findall(r"(?m)^- ", text))


def code_skill_refs(text: str) -> set[str]:
    return {match.group(1) for match in re.finditer(r"`([a-z0-9][a-z0-9-]+)`", text)}


def validate() -> list[str]:
    errors: list[str] = []
    skill_dirs = sorted(path for path in SKILLS_DIR.iterdir() if path.is_dir())
    actual = {path.name for path in skill_dirs}

    missing = sorted(CANONICAL_SKILLS - actual)
    extra = sorted(actual - CANONICAL_SKILLS)
    if missing:
        errors.append(f"Missing canonical skills: {', '.join(missing)}")
    if extra:
        errors.append(f"Unexpected skill directories: {', '.join(extra)}")

    if not CALL_MAP.exists():
        errors.append("docs/skill-call-map.md is missing")
    else:
        call_map_text = CALL_MAP.read_text(encoding="utf-8")
        for name in CANONICAL_SKILLS:
            if f"## {name}\n" not in call_map_text:
                errors.append(f"Call map missing section for {name}")

    if not EXPERT_RUBRIC.exists():
        errors.append("docs/expert-quality-rubric.md is missing")
    else:
        rubric_text = EXPERT_RUBRIC.read_text(encoding="utf-8")
        for required in [
            "## Pass Criteria",
            "## Fail Criteria",
            "## Scoring",
            "## Forward-Test Protocol",
        ]:
            if required not in rubric_text:
                errors.append(f"expert-quality-rubric.md missing {required}")

    if not EVALUATION_CASES.exists():
        errors.append("docs/expert-evaluation-cases.md is missing")
    else:
        cases_text = EVALUATION_CASES.read_text(encoding="utf-8")
        case_count = len(re.findall(r"(?m)^## Case ", cases_text))
        if case_count < 6:
            errors.append("expert-evaluation-cases.md must include at least 6 cases")
        for name in [
            "pm-assistant",
            "pm-case-solver",
            "project-closure",
            "delivery-recovery-plan",
            "client-account-management",
            "agile-metrics",
            "escalation-management",
        ]:
            if f"`{name}`" not in cases_text and f"`${name}`" not in cases_text:
                errors.append(f"expert-evaluation-cases.md does not exercise {name}")

    for skill_dir in skill_dirs:
        name = skill_dir.name
        skill_md = skill_dir / "SKILL.md"
        openai_yaml = skill_dir / "agents" / "openai.yaml"
        playbook = skill_dir / "references" / "expert-playbook.md"
        coordination = skill_dir / "references" / "coordination.md"

        for required in [skill_md, openai_yaml, playbook, coordination]:
            if not required.exists():
                errors.append(f"{name}: missing {required.relative_to(skill_dir)}")

        if not skill_md.exists():
            continue
        skill_text = skill_md.read_text(encoding="utf-8")
        for forbidden in FORBIDDEN_TEXT:
            if forbidden in skill_text:
                errors.append(f"{name}: forbidden stale text in SKILL.md: {forbidden}")
        for section in REQUIRED_SKILL_SECTIONS:
            if section not in skill_text:
                errors.append(f"{name}: SKILL.md missing {section}")
        if "references/expert-playbook.md" not in skill_text:
            errors.append(f"{name}: SKILL.md does not route to expert-playbook.md")

        if openai_yaml.exists():
            try:
                metadata = yaml.safe_load(openai_yaml.read_text(encoding="utf-8"))
                interface = metadata.get("interface", {}) if isinstance(metadata, dict) else {}
                short = interface.get("short_description", "")
                prompt = interface.get("default_prompt", "")
                if not 25 <= len(short) <= 64:
                    errors.append(f"{name}: short_description must be 25-64 chars")
                if f"${name}" not in prompt:
                    errors.append(f"{name}: default_prompt must mention ${name}")
            except Exception as exc:  # pragma: no cover - diagnostics
                errors.append(f"{name}: invalid agents/openai.yaml: {exc}")

        if playbook.exists():
            playbook_text = playbook.read_text(encoding="utf-8")
            for forbidden in FORBIDDEN_TEXT:
                if forbidden in playbook_text:
                    errors.append(f"{name}: forbidden stale text in expert-playbook.md: {forbidden}")
            for section in REQUIRED_PLAYBOOK_SECTIONS:
                if section not in playbook_text:
                    errors.append(f"{name}: expert-playbook.md missing {section}")
            for section, minimum in [
                ("## Diagnostic Lenses", 3),
                ("## Expert Methods", 3),
                ("## Artifact Contract", 3),
                ("## Red Flags", 3),
                ("## Default Expert Response Pattern", 4),
                ("## Expert Answer Rubric", 5),
            ]:
                if bullet_count(section_text(playbook_text, section)) < minimum:
                    errors.append(f"{name}: {section} needs at least {minimum} bullets")
            invalid_refs = sorted(code_skill_refs(playbook_text) - CANONICAL_SKILLS - {name})
            if invalid_refs:
                errors.append(f"{name}: expert playbook references unknown skills: {', '.join(invalid_refs)}")

    return errors


def main() -> int:
    errors = validate()
    if errors:
        for error in errors:
            print(f"[ERROR] {error}")
        return 1
    print(f"Expert validation passed for {len(CANONICAL_SKILLS)} skills.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
