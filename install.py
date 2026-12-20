#!/usr/bin/env python3
"""Install the reviewed Markdown bundle into one explicit Codex project."""

import argparse
import re
import sys
from pathlib import Path

BUNDLE = Path(__file__).resolve().parent / "skills"
SKILLS = (
    "accessibility-review", "architecture-planning", "backend-implementation",
    "ci-cd-operations", "code-review", "database-change",
    "defensive-security-review", "developer-documentation", "end-to-end-testing",
    "feature-planning", "frontend-implementation", "operability-observability",
    "product-ui-design", "release-readiness", "spec-driven-delivery",
    "systematic-debugging", "web-performance",
)


def bundle_files():
    for name in SKILLS:
        directory = BUNDLE / name
        src = directory / "SKILL.md"
        if BUNDLE.is_symlink() or directory.is_symlink() or src.is_symlink() or not src.is_file():
            raise ValueError(f"Invalid bundle file: {name}/SKILL.md")
        content = src.read_bytes()
        header = content.decode("utf-8").replace("\r\n", "\n").split("---\n", 2)
        if len(header) != 3 or header[0] or not re.search(
            rf"(?m)^name: {re.escape(name)}\r?$", header[1]
        ) or not re.search(r"(?m)^description:\s+\S", header[1]):
            raise ValueError(f"Invalid skill header: {name}")
        yield name, content


def install(project, dry_run=False):
    project = project.expanduser().resolve(strict=True)
    if not project.is_dir() or project in {Path(project.anchor), Path.home().resolve()}:
        raise ValueError("Choose an existing project folder, not your home or a drive root.")
    agents = project / ".agents"
    target = agents / "skills"
    for directory in (agents, target):
        if directory.is_symlink() or (directory.exists() and (
            not directory.is_dir() or directory.resolve() != directory
        )):
            raise ValueError(f"Not a regular project directory: {directory}")
    pending = []
    for name, content in bundle_files():
        directory = target / name
        dest = directory / "SKILL.md"
        if directory.is_symlink() or dest.is_symlink() or (
            directory.exists() and directory.resolve() != directory
        ):
            raise ValueError(f"Refusing a linked destination: {name}")
        if directory.exists():
            if not directory.is_dir() or not dest.is_file() or dest.read_bytes() != content:
                raise ValueError(f"Existing skill differs: {name}. No files were changed.")
        else:
            pending.append((directory, dest, content))
    if dry_run:
        return f"{len(pending)} skill(s) would be added to {target}; no changes made."
    if not pending:
        return "All bundle skills are already installed; no changes made."
    target.mkdir(parents=True, exist_ok=True)
    for directory, dest, content in pending:
        directory.mkdir()
        with dest.open("xb") as file:
            file.write(content)
    return f"Installed {len(pending)} skill(s) in {target}."


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", type=Path, required=True, help="Existing project root")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    try:
        print(install(args.project, args.dry_run))
    except (OSError, ValueError) as error:
        print(f"Install stopped: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
