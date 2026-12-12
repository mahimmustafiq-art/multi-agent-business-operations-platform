#!/usr/bin/env python3
"""Validate the historical portfolio repository using Python's standard library."""

from pathlib import Path
import re
import sys

REQUIRED_DOCS = (
    "README.md",
    "architecture.md",
    "billing-agent.md",
    "database.md",
    "rag-architecture.md",
    "requests.md",
    "sales-agent.md",
    "security-and-limitations.md",
    "self-critique.md",
    "setup.md",
    "stripe-integration.md",
    "supervisor-agent.md",
    "support-agent.md",
)

EXCLUDED_IMPLEMENTATIONS = (
    "functions.sql",
    "schema.sql",
    "workflows",
)

LINK_PATTERN = re.compile(r'!?\[[^\]]*\]\(([^)]+)\)')
FENCE_PATTERN = re.compile(r"^\s*(`{3,}|~{3,})")


def validate_repository(root: Path) -> list[str]:
    errors = []

    for name in REQUIRED_DOCS:
        if not (root / name).is_file():
            errors.append(f"Missing required documentation: {name}")

    for name in EXCLUDED_IMPLEMENTATIONS:
        if (root / name).exists():
            errors.append(f"Excluded implementation unexpectedly present: {name}")

    for md_file in sorted(root.glob("*.md")):
        try:
            content = md_file.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            errors.append(f"Invalid UTF-8 encoding: {md_file.name}")
            continue

        lines = content.splitlines()

        for number, line in enumerate(lines, start=1):
            if line.rstrip() != line:
                errors.append(
                    f"Trailing whitespace: {md_file.name}:{number}"
                )

        fence = None
        for number, line in enumerate(lines, start=1):
            match = FENCE_PATTERN.match(line)
            if not match:
                continue

            marker = match.group(1)
            if fence is None:
                fence = (marker[0], len(marker))
            elif marker[0] == fence[0] and len(marker) >= fence[1]:
                fence = None

        if fence is not None:
            errors.append(f"Unclosed Markdown code fence: {md_file.name}")

        for match in LINK_PATTERN.finditer(content):
            target = match.group(1).strip().split()[0].strip("<>")
            if not target:
                continue

            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue

            local_target = target.split("#", 1)[0].split("?", 1)[0]
            if not local_target:
                continue

            destination = (md_file.parent / local_target).resolve()
            if not destination.exists():
                errors.append(
                    f"Broken Markdown link: {md_file.name} -> {local_target}"
                )

    return errors


def main() -> int:
    root = Path(__file__).resolve().parent.parent
    errors = validate_repository(root)

    if errors:
        print("Repository validation FAILED:")
        for error in errors:
            print(f"- {error}")
        return 1

    print(f"PASS: {len(REQUIRED_DOCS)} required documentation files found.")
    print("PASS: Markdown links, code fences and whitespace validated.")
    print("PASS: Excluded SQL/workflow implementation files are absent.")
    print("Repository validation successful.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
