#!/usr/bin/env python3
"""Copy the skills listed in .agents/skills.toml from their pinned sources."""

from __future__ import annotations

import argparse
import os
import re
import shutil
import subprocess
import sys
import tempfile
import tomllib
from dataclasses import dataclass, field
from pathlib import Path, PurePosixPath
from typing import Any

NOTICE_NAME = "THIRD_PARTY_NOTICES.md"
IGNORED_NAMES = {".DS_Store", "__pycache__"}


class CatalogError(Exception):
    """A problem in the manifest, a source, or the checked-in skills."""


@dataclass(frozen=True)
class Replacement:
    """A text edit applied to one file of a copied skill."""

    file: str
    old: str
    new: str


@dataclass(frozen=True)
class VendoredSkill:
    """A skill copied from one commit of another repository."""

    name: str
    repository: str
    revision: str
    path: str
    license: str
    license_files: list[str]
    changes: str = ""
    exclude: list[str] = field(default_factory=list)
    replacements: list[Replacement] = field(default_factory=list)


@dataclass(frozen=True)
class Catalog:
    """The contents of the manifest."""

    local: list[str]
    vendored: list[VendoredSkill]

    @property
    def names(self) -> list[str]:
        """Return the names of all skills."""
        return [*self.local, *(skill.name for skill in self.vendored)]


def check_relative(value: str) -> None:
    """Reject a path that could leave its base directory."""
    path = PurePosixPath(value)
    if path.is_absolute() or ".." in path.parts or not path.parts:
        raise CatalogError(f"path must stay inside its directory: {value!r}")


def parse_skill(table: dict[str, Any]) -> VendoredSkill:
    """Read one [[vendored]] table."""
    table = dict(table)
    try:
        replacements = [
            Replacement(file=item["file"], old=item["from"], new=item["to"])
            for item in table.pop("replacements", [])
        ]
        skill = VendoredSkill(**table, replacements=replacements)
    except KeyError as error:
        raise CatalogError(f"replacement is missing {error}") from error
    except TypeError as error:
        raise CatalogError(f"invalid [[vendored]] table: {error}") from error
    if not re.fullmatch(r"[0-9a-f]{40}", skill.revision):
        raise CatalogError(f"{skill.name}: revision must be a full commit SHA")
    if not skill.license_files:
        raise CatalogError(f"{skill.name}: license_files must not be empty")
    if (skill.replacements or skill.exclude) and not skill.changes:
        raise CatalogError(f"{skill.name}: describe the edits in changes")
    for path in [
        skill.path,
        *skill.license_files,
        *skill.exclude,
        *(replacement.file for replacement in skill.replacements),
    ]:
        check_relative(path)
    return skill


def load_catalog(manifest: Path) -> Catalog:
    """Read and validate the manifest."""
    with manifest.open("rb") as file:
        data = tomllib.load(file)
    catalog = Catalog(
        local=data.get("local", []),
        vendored=[parse_skill(table) for table in data.get("vendored", [])],
    )
    for name in catalog.names:
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name):
            raise CatalogError(f"invalid skill name: {name!r}")
    if len(set(catalog.names)) != len(catalog.names):
        raise CatalogError("a skill is listed more than once")
    return catalog


def git(*args: str, cwd: Path) -> None:
    """Run a Git command."""
    subprocess.run(["git", *args], cwd=cwd, check=True, capture_output=True, text=True)


def fetch(skill: VendoredSkill, checkout: Path) -> None:
    """Check out the skill and its license files at the pinned commit."""
    checkout.mkdir()
    git("init", "--quiet", cwd=checkout)
    git("config", "core.autocrlf", "false", cwd=checkout)
    git("remote", "add", "origin", skill.repository, cwd=checkout)
    git("fetch", "--quiet", "--depth=1", "origin", skill.revision, cwd=checkout)
    git(
        "checkout",
        "--quiet",
        skill.revision,
        "--",
        skill.path,
        *skill.license_files,
        cwd=checkout,
    )


def remove_excluded(skill: VendoredSkill, target: Path) -> None:
    """Remove the paths that the project does not use."""
    for name in skill.exclude:
        path = target / name
        if path.is_dir():
            shutil.rmtree(path)
        elif path.is_file():
            path.unlink()
        else:
            raise CatalogError(f"{skill.name}: path to exclude is missing: {name}")


def apply_replacement(skill: VendoredSkill, target: Path, edit: Replacement) -> None:
    """Apply one text edit, which must match exactly once."""
    file = target / edit.file
    if not file.is_file():
        raise CatalogError(f"{skill.name}: file to edit is missing: {edit.file}")
    content = file.read_bytes().decode("utf-8")
    count = content.count(edit.old) if edit.old else 0
    if count != 1:
        raise CatalogError(
            f"{skill.name}: text to replace must appear once in {edit.file}, "
            f"found {count}: {edit.old.strip()[:80]!r}"
        )
    file.write_bytes(content.replace(edit.old, edit.new).encode("utf-8"))


def copy_licenses(skill: VendoredSkill, checkout: Path, target: Path) -> list[str]:
    """Put the license files in the skill and return their paths in it."""
    copied = []
    for license_file in skill.license_files:
        path = PurePosixPath(license_file)
        if path.is_relative_to(skill.path):
            if not (target / path.relative_to(skill.path)).is_file():
                raise CatalogError(f"{skill.name}: license file is excluded: {path}")
            copied.append(str(path.relative_to(skill.path)))
            continue
        if (target / path.name).exists():
            raise CatalogError(f"{skill.name}: {path.name} already exists in the skill")
        shutil.copyfile(checkout / path, target / path.name)
        copied.append(path.name)
    return copied


def write_notice(skill: VendoredSkill, target: Path, licenses: list[str]) -> None:
    """Record the source, the license, and the changes."""
    links = ", ".join(f"[{name}]({name})" for name in licenses)
    lines = [
        "# Third-party notices",
        "",
        f"- Source: {skill.repository}/tree/{skill.revision}/{skill.path}",
        f"- License: {skill.license} ({links})",
    ]
    if skill.changes:
        lines.append(f"- Changes: {skill.changes}")
    if (target / NOTICE_NAME).exists():
        raise CatalogError(f"{skill.name}: the source already has {NOTICE_NAME}")
    (target / NOTICE_NAME).write_text("\n".join(lines) + "\n", encoding="utf-8")


def build(skill: VendoredSkill, checkout: Path, target: Path) -> None:
    """Create the skill directory from its source."""
    fetch(skill, checkout)
    if not (checkout / skill.path / "SKILL.md").is_file():
        raise CatalogError(f"{skill.name}: SKILL.md is missing in {skill.path}")
    # A link could point outside the skill, so no link is copied.
    for path in checkout.rglob("*"):
        if path.is_symlink():
            raise CatalogError(f"{skill.name}: symbolic link in the source: {path}")
    shutil.copytree(checkout / skill.path, target)
    remove_excluded(skill, target)
    licenses = copy_licenses(skill, checkout, target)
    for replacement in skill.replacements:
        apply_replacement(skill, target, replacement)
    write_notice(skill, target, licenses)


def read_tree(root: Path) -> dict[str, tuple[bytes, bool]]:
    """Return the content and the executable bit of each file."""
    return {
        path.relative_to(root).as_posix(): (
            os.readlink(path).encode() if path.is_symlink() else path.read_bytes(),
            bool(path.lstat().st_mode & 0o100),
        )
        for path in root.rglob("*")
        if (path.is_symlink() or path.is_file())
        and not IGNORED_NAMES.intersection(path.relative_to(root).parts)
    }


def link_target(name: str) -> str:
    """Return the target of the link in .claude/skills."""
    return f"../../.agents/skills/{name}"


def update_links(root: Path, catalog: Catalog) -> None:
    """Create the missing links in .claude/skills."""
    links = root / ".claude" / "skills"
    links.mkdir(parents=True, exist_ok=True)
    for name in catalog.names:
        if not os.path.lexists(links / name):
            (links / name).symlink_to(link_target(name))


def child_names(directory: Path) -> set[str]:
    """Return the names of the entries in a directory."""
    if not directory.is_dir():
        return set()
    return {path.name for path in directory.iterdir()} - IGNORED_NAMES


def find_layout_problems(root: Path, catalog: Catalog) -> list[str]:
    """Compare the manifest with the directories, the links, and AGENTS.md."""
    skills = root / ".agents" / "skills"
    links = root / ".claude" / "skills"
    problems = []
    for directory in (skills, links):
        place = directory.relative_to(root)
        for name in sorted(child_names(directory) - set(catalog.names)):
            problems.append(f"{place}/{name} is not listed in the manifest")
    guide = (root / "AGENTS.md").read_text(encoding="utf-8")
    for name in catalog.names:
        skill_file = skills / name / "SKILL.md"
        if not skill_file.is_file():
            problems.append(f"{name}: SKILL.md is missing")
        elif not re.search(
            rf"^name: *[\"']?{re.escape(name)}[\"']?\s*$",
            skill_file.read_text(encoding="utf-8"),
            re.MULTILINE,
        ):
            problems.append(f"{name}: the name in SKILL.md differs")
        link = links / name
        if not link.is_symlink() or os.readlink(link) != link_target(name):
            problems.append(f".claude/skills/{name} must link to {link_target(name)}")
        if f"(.agents/skills/{name}/SKILL.md)" not in guide:
            problems.append(f"{name}: AGENTS.md has no link to SKILL.md")
    return problems


def run(root: Path, *, check: bool) -> list[str]:
    """Update or check the skills and return the problems found."""
    catalog = load_catalog(root / ".agents" / "skills.toml")
    problems = []
    with tempfile.TemporaryDirectory() as directory:
        work = Path(directory)
        built = work / "built"
        built.mkdir()
        # Build everything first, so that a failure leaves the skills unchanged.
        for skill in catalog.vendored:
            build(skill, work / skill.name, built / skill.name)
        for skill in catalog.vendored:
            current = root / ".agents" / "skills" / skill.name
            if read_tree(built / skill.name) == read_tree(current):
                continue
            if check:
                problems.append(f"{skill.name} differs from its source; run update")
                continue
            if current.exists():
                shutil.rmtree(current)
            shutil.copytree(built / skill.name, current)
            print(f"updated {skill.name}")
    if not check:
        update_links(root, catalog)
    return problems + find_layout_problems(root, catalog)


def main() -> int:
    """Run the command line interface."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=["update", "check"])
    parser.add_argument(
        "--root",
        type=Path,
        default=Path(__file__).resolve().parents[2],
        help="repository root (default: the repository that contains this script)",
    )
    args = parser.parse_args()
    try:
        problems = run(args.root, check=args.command == "check")
    except subprocess.CalledProcessError as error:
        problems = [f"{' '.join(error.cmd)}: {error.stderr.strip()}"]
    except (
        CatalogError,
        OSError,
        UnicodeDecodeError,
        tomllib.TOMLDecodeError,
    ) as error:
        problems = [str(error)]
    for problem in problems:
        print(f"error: {problem}", file=sys.stderr)
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main())
