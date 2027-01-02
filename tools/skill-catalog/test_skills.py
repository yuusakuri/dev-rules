"""Tests for the skill catalog tool."""

from __future__ import annotations

import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).with_name("skills.py")
SKILL_TEXT = "---\nname: demo\ndescription: Demo\n---\nKeep this.\nDrop this.\n"


def git(*args: str, cwd: Path) -> str:
    """Run Git without the user's configuration."""
    return subprocess.run(
        ["git", "-c", "user.name=t", "-c", "user.email=t@example.com", *args],
        cwd=cwd,
        check=True,
        capture_output=True,
        text=True,
        env={**os.environ, "GIT_CONFIG_GLOBAL": os.devnull},
    ).stdout.strip()


class SkillCatalogTests(unittest.TestCase):
    """Run the command against a local source repository."""

    def setUp(self) -> None:
        """Create a source repository and a project that uses it."""
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        base = Path(directory.name)
        self.source = base / "source"
        self.source_skill = self.source / "skills" / "demo"
        self.source_skill.mkdir(parents=True)
        (self.source_skill / "SKILL.md").write_text(SKILL_TEXT, encoding="utf-8")
        script = self.source_skill / "run.sh"
        script.write_text("#!/bin/sh\n", encoding="utf-8")
        script.chmod(0o755)
        (self.source / "LICENSE").write_text("License text\n", encoding="utf-8")
        git("init", "--quiet", cwd=self.source)
        self.project = base / "project"
        own = self.project / ".agents" / "skills" / "own"
        own.mkdir(parents=True)
        (own / "SKILL.md").write_text("---\nname: own\n---\n", encoding="utf-8")
        (self.project / "AGENTS.md").write_text(
            "[a](.agents/skills/own/SKILL.md) [b](.agents/skills/demo/SKILL.md)\n",
            encoding="utf-8",
        )
        self.skill = self.project / ".agents" / "skills" / "demo"
        self.write_manifest(self.commit())

    def commit(self) -> str:
        """Commit the source repository and return the commit."""
        git("add", "--all", cwd=self.source)
        git("commit", "--quiet", "--message", "x", cwd=self.source)
        return git("rev-parse", "HEAD", cwd=self.source)

    def write_manifest(
        self,
        revision: str,
        *,
        old: str = "Drop this.\\n",
        changes: str = "removed a line.",
        path: str = "skills/demo",
        exclude: str = "",
    ) -> None:
        """Write the manifest of the project."""
        (self.project / ".agents" / "skills.toml").write_text(
            f"""
local = ["own"]

[[vendored]]
name = "demo"
repository = "{self.source.as_uri()}"
revision = "{revision}"
path = "{path}"
license = "MIT"
license_files = ["LICENSE"]
changes = "{changes}"
exclude = [{exclude}]

[[vendored.replacements]]
file = "SKILL.md"
from = "{old}"
to = ""
""",
            encoding="utf-8",
        )

    def invoke(self, command: str) -> subprocess.CompletedProcess[str]:
        """Run the tool."""
        return subprocess.run(
            [sys.executable, str(SCRIPT), command, "--root", str(self.project)],
            check=False,
            capture_output=True,
            text=True,
        )

    def update(self) -> None:
        """Run update and require success."""
        result = self.invoke("update")
        self.assertEqual(result.returncode, 0, result.stderr)

    def assert_fails(self, command: str, message: str) -> None:
        """Require a failure with a message."""
        result = self.invoke(command)
        self.assertEqual(result.returncode, 1, result.stdout)
        self.assertIn(message, result.stderr)
        self.assertNotIn("Traceback", result.stderr)

    def test_update_copies_the_skill_and_check_passes(self) -> None:
        """The skill, license, notice, and link are created."""
        self.update()
        text = (self.skill / "SKILL.md").read_text(encoding="utf-8")
        self.assertEqual(text, SKILL_TEXT.replace("Drop this.\n", ""))
        self.assertTrue(os.access(self.skill / "run.sh", os.X_OK))
        self.assertEqual((self.skill / "LICENSE").read_text(), "License text\n")
        notice = (self.skill / "THIRD_PARTY_NOTICES.md").read_text(encoding="utf-8")
        self.assertIn(git("rev-parse", "HEAD", cwd=self.source), notice)
        self.assertIn("removed a line.", notice)
        link = self.project / ".claude" / "skills" / "demo"
        self.assertEqual(link.resolve(), self.skill.resolve())
        self.assertEqual(self.invoke("check").returncode, 0)

    def test_update_follows_a_new_revision(self) -> None:
        """Files that the source removed are removed, and local skills stay."""
        self.update()
        (self.source_skill / "run.sh").unlink()
        (self.source_skill / "new.md").write_text("new\n", encoding="utf-8")
        self.write_manifest(self.commit())
        self.assert_fails("check", "demo differs from its source")
        self.update()
        self.assertFalse((self.skill / "run.sh").exists())
        self.assertTrue((self.skill / "new.md").exists())
        self.assertTrue((self.skill.parent / "own" / "SKILL.md").exists())

    def test_update_leaves_out_excluded_paths(self) -> None:
        """Excluded files and directories are not copied."""
        (self.source_skill / "scripts").mkdir()
        (self.source_skill / "scripts" / "a.py").write_text("", encoding="utf-8")
        revision = self.commit()
        self.write_manifest(revision, exclude='"scripts", "run.sh"')
        self.update()
        self.assertFalse((self.skill / "scripts").exists())
        self.assertFalse((self.skill / "run.sh").exists())
        self.assertTrue((self.skill / "SKILL.md").exists())
        self.assertEqual(self.invoke("check").returncode, 0)

    def test_rejects_an_invalid_exclusion(self) -> None:
        """An exclusion must name a path that the skill can lose."""
        revision = git("rev-parse", "HEAD", cwd=self.source)
        for exclude, message in (
            ("missing.md", "path to exclude is missing: missing.md"),
            ("../own", "path must stay inside its directory"),
            ("LICENSE", "path to exclude is missing: LICENSE"),
        ):
            with self.subTest(exclude):
                self.write_manifest(revision, exclude=f'"{exclude}"')
                self.assert_fails("update", message)

    def test_check_detects_changes_in_the_copy(self) -> None:
        """An edited, added, or removed file and a lost mode are detected."""

        def edit() -> None:
            (self.skill / "SKILL.md").write_text(SKILL_TEXT, encoding="utf-8")

        def add() -> None:
            (self.skill / "extra.md").write_text("x", encoding="utf-8")

        def remove() -> None:
            (self.skill / "LICENSE").unlink()

        def change_mode() -> None:
            (self.skill / "run.sh").chmod(0o644)

        for change in (edit, add, remove, change_mode):
            with self.subTest(change.__name__):
                self.update()
                self.assertEqual(self.invoke("check").returncode, 0)
                change()
                self.assert_fails("check", "demo differs from its source")

    def test_failed_update_keeps_the_current_skill(self) -> None:
        """A replacement that no longer matches stops the update."""
        self.update()
        before = (self.skill / "SKILL.md").read_bytes()
        (self.source_skill / "SKILL.md").write_text(
            "---\nname: demo\n---\nRewritten.\n", encoding="utf-8"
        )
        self.write_manifest(self.commit())
        self.assert_fails("update", "must appear once in SKILL.md, found 0")
        self.assertEqual((self.skill / "SKILL.md").read_bytes(), before)

    def test_rejects_an_invalid_manifest(self) -> None:
        """Values that make the copy ambiguous or unsafe are rejected."""
        revision = git("rev-parse", "HEAD", cwd=self.source)
        self.write_manifest("main")
        self.assert_fails("update", "revision must be a full commit SHA")
        self.write_manifest(revision, path="../demo")
        self.assert_fails("update", "path must stay inside its directory")
        self.write_manifest(revision, changes="")
        self.assert_fails("update", "describe the edits in changes")
        self.write_manifest(revision, old="this.")
        self.assert_fails("update", "found 2")

    def test_rejects_a_symbolic_link_in_the_source(self) -> None:
        """A link in the source could expose files outside the skill."""
        (self.source_skill / "link.md").symlink_to("/etc/hosts")
        self.write_manifest(self.commit())
        self.assert_fails("update", "symbolic link in the source")
        self.assertFalse(self.skill.exists())

    def test_check_detects_layout_problems(self) -> None:
        """Unlisted skills, wrong links, and missing guidance are detected."""
        self.update()
        (self.skill.parent / "unlisted").mkdir()
        self.assert_fails("check", ".agents/skills/unlisted is not listed")
        (self.skill.parent / "unlisted").rmdir()
        link = self.project / ".claude" / "skills" / "demo"
        link.unlink()
        self.assert_fails("check", ".claude/skills/demo must link to")
        self.update()
        (self.project / "AGENTS.md").write_text(
            "[a](.agents/skills/own/SKILL.md)\n", encoding="utf-8"
        )
        self.assert_fails("check", "demo: AGENTS.md has no link")


if __name__ == "__main__":
    unittest.main()
