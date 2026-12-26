"""Regenerate or check the repository skills and Cline rules in AGENTS.md."""

import argparse
import re
from pathlib import Path

import yaml


ROOT = Path(__file__).resolve().parents[1]
BEGIN = "<!-- BEGIN GENERATED AGENT INDEX -->"
END = "<!-- END GENERATED AGENT INDEX -->"


def table_text(value):
    return " ".join(value.split()).replace("|", r"\|")


def skill_row(path):
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0] != "---" or "---" not in lines[1:]:
        raise ValueError(f"{path.relative_to(ROOT)}: missing YAML front matter")
    metadata = yaml.safe_load("\n".join(lines[1:lines.index("---", 1)]))
    name = path.parent.name
    if not isinstance(metadata, dict) or metadata.get("name") != name:
        raise ValueError(f"{path.relative_to(ROOT)}: skill name must match {name}")
    description = metadata.get("description")
    if not isinstance(description, str) or not description.strip():
        raise ValueError(f"{path.relative_to(ROOT)}: add a skill description")
    return f"| [{name}]({path.relative_to(ROOT).as_posix()}) | {table_text(description)} |"


def rule_row(path):
    title = re.search(r"^#[ \t]+(.+)$", path.read_text(encoding="utf-8"), re.MULTILINE)
    if not title:
        raise ValueError(f"{path.relative_to(ROOT)}: add a top-level heading")
    return f"| [{path.name}]({path.relative_to(ROOT).as_posix()}) | {table_text(title[1])} |"


def render_index():
    skills = sorted((ROOT / ".agents/skills").glob("*/SKILL.md"))
    rules = sorted((ROOT / ".clinerules").glob("*.md"))
    if not skills or not rules:
        raise ValueError("Expected repository skills and Cline rules")
    return "\n".join([
        BEGIN,
        "",
        "## Repository Skills",
        "",
        "| Skill | When to use it |",
        "|---|---|",
        *(skill_row(path) for path in skills),
        "",
        "## Cline Rules",
        "",
        "| Rule | Topic |",
        "|---|---|",
        *(rule_row(path) for path in rules),
        "",
        END,
    ])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="fail if the index needs regeneration")
    args = parser.parse_args()
    path = ROOT / "AGENTS.md"
    try:
        current = path.read_text(encoding="utf-8")
        start, end = current.find(BEGIN), current.find(END)
        if not 0 <= start < end or current.count(BEGIN) != 1 or current.count(END) != 1:
            raise ValueError("AGENTS.md must contain one ordered pair of agent index markers")
        generated = current[:start] + render_index() + current[end + len(END):]
        if generated != current:
            if args.check:
                parser.exit(1, "AGENTS.md index is stale. Run python3 tools/update_agent_index.py.\n")
            path.write_text(generated, encoding="utf-8")
            print("Updated the AGENTS.md index.")
        else:
            print("AGENTS.md index is current.")
    except (OSError, ValueError, yaml.YAMLError) as exc:
        parser.exit(1, f"{exc}\n")


if __name__ == "__main__":
    main()
