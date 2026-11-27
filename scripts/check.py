#!/usr/bin/env python3
"""Check every skill against Anthropic's skill rules. Runs in CI on each pull request.

Sources: the Agent Skills best practices
(platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) and
"The Complete Guide to Building Skills for Claude".

For each skills/<folder>/:
  - SKILL.md exists, spelled exactly so, and starts with --- frontmatter ---;
  - name equals the folder name, is kebab-case, at most 64 characters, and
    doesn't contain "claude" or "anthropic";
  - description is set and at most 200 characters (the limit of Claude's
    skill upload; the open standard allows 1024);
  - compatibility, if set, is at most 500 characters;
  - the frontmatter has no < or >, and no unquoted value holds ": "
    (it breaks YAML parsing);
  - SKILL.md is under 500 lines;
  - no README.md inside the skill folder;
  - every references/*.md over 100 lines starts with a "## Contents" list;
  - at least 3 test cases in evals/;
  - the skill has a row in the repo README.
Across skills: reference files with the same name must be identical (each
skill keeps its own copy so it can be uploaded alone).

    python3 scripts/check.py
"""

import re
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KEBAB = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
RESERVED = ("claude", "anthropic")
MAX_NAME = 64
MAX_DESCRIPTION = 200
MAX_COMPATIBILITY = 500
MAX_SKILL_LINES = 500
REFERENCE_LINES_NEEDING_CONTENTS = 100
MIN_TEST_CASES = 3


def frontmatter(text: str) -> tuple[str, dict[str, str]]:
    """The raw frontmatter block, and its top-level `key: value` pairs
    (values unquoted)."""
    match = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not match:
        return "", {}
    block = match.group(1)
    fields = {}
    for line in block.splitlines():
        if line and not line[0].isspace() and ":" in line:
            key, value = line.split(":", 1)
            fields[key.strip()] = value.strip()
    return block, fields


def unquoted(value: str) -> str:
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
        return value[1:-1]
    return value


def skill_problems(folder: Path, readme: str) -> list[str]:
    skill_md = folder / "SKILL.md"
    if "SKILL.md" not in {path.name for path in folder.iterdir()}:
        return ["no SKILL.md (the name is case-sensitive)"]
    text = skill_md.read_text()
    block, fields = frontmatter(text)
    if not block:
        return ["SKILL.md must start with --- frontmatter ---"]
    name = unquoted(fields.get("name", ""))
    description = unquoted(fields.get("description", ""))
    problems = []
    if name != folder.name:
        problems.append(f"name '{name}' must equal the folder name '{folder.name}'")
    if not KEBAB.match(name) or len(name) > MAX_NAME:
        problems.append("name must be kebab-case, at most 64 characters")
    if any(word in name for word in RESERVED):
        problems.append("name must not contain 'claude' or 'anthropic'")
    if not description:
        problems.append("description is missing")
    if len(description) > MAX_DESCRIPTION:
        problems.append(
            f"description is {len(description)} characters, the limit is {MAX_DESCRIPTION}"
        )
    if len(unquoted(fields.get("compatibility", ""))) > MAX_COMPATIBILITY:
        problems.append(f"compatibility is over {MAX_COMPATIBILITY} characters")
    if "<" in block or ">" in block:
        problems.append("frontmatter must not contain < or >")
    for key, value in fields.items():
        if value and value[0] not in "\"'" and ": " in value:
            problems.append(f"quote the {key} value: it contains ': '")
    if len(text.splitlines()) >= MAX_SKILL_LINES:
        problems.append(f"SKILL.md must be under {MAX_SKILL_LINES} lines")
    if (folder / "README.md").exists():
        problems.append("no README.md inside a skill folder (use SKILL.md or references/)")
    for reference in sorted(folder.glob("references/*.md")):
        lines = reference.read_text().splitlines()
        if len(lines) > REFERENCE_LINES_NEEDING_CONTENTS and "## Contents" not in lines[:10]:
            problems.append(f"references/{reference.name} is over 100 lines: add a '## Contents' list at the top")
    evals = folder / "evals"
    cases = [
        case for case in (evals.iterdir() if evals.is_dir() else [])
        if (case / "prompt.md").is_file()
    ]
    if len(cases) < MIN_TEST_CASES:
        problems.append(f"needs at least {MIN_TEST_CASES} test cases in evals/ (has {len(cases)})")
    if f"skills/{folder.name})" not in readme:
        problems.append("add a row for this skill to the Skills table in README.md")
    return problems


def copy_problems(folders: list[Path]) -> list[str]:
    """Reference files with the same name in two skills must be the same."""
    by_name: dict[str, list[Path]] = defaultdict(list)
    for folder in folders:
        for reference in folder.glob("references/*"):
            if reference.is_file():
                by_name[reference.name].append(reference)
    problems = []
    for name, copies in sorted(by_name.items()):
        first = copies[0].read_bytes()
        different = [copy for copy in copies[1:] if copy.read_bytes() != first]
        if different:
            where = ", ".join(str(copy.relative_to(ROOT)) for copy in copies)
            problems.append(f"references/{name} differs between skills ({where}): copy one over the others")
    return problems


def main() -> int:
    readme = (ROOT / "README.md").read_text()
    folders = sorted(path for path in (ROOT / "skills").iterdir() if path.is_dir())
    problems = [
        f"skills/{folder.name}: {problem}"
        for folder in folders
        for problem in skill_problems(folder, readme)
    ] + copy_problems(folders)
    for problem in problems:
        print(problem)
    if problems:
        return 1
    print(f"ok: {len(folders)} skills")
    return 0


if __name__ == "__main__":
    sys.exit(main())
