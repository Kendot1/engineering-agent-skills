import tempfile
import unittest
from pathlib import Path

from install import BUNDLE, SKILLS, install


class InstallTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.project = Path(self.temp.name) / "project"
        self.project.mkdir()
        self.target = self.project / ".agents" / "skills"

    def test_dry_run_never_creates_project_files(self):
        self.assertIn("13 skill(s)", install(self.project, dry_run=True))
        self.assertEqual(list(self.project.iterdir()), [])

    def test_installs_exact_bundle_and_repeat_is_a_noop(self):
        foreign = self.target / "existing"
        foreign.mkdir(parents=True)
        (foreign / "SKILL.md").write_text("Keep me", encoding="utf-8")
        install(self.project)
        for name in SKILLS:
            self.assertEqual(
                (self.target / name / "SKILL.md").read_bytes(),
                (BUNDLE / name / "SKILL.md").read_bytes(),
            )
        self.assertEqual((foreign / "SKILL.md").read_text(encoding="utf-8"), "Keep me")
        self.assertIn("already installed", install(self.project))

    def test_conflict_leaves_entire_project_unchanged(self):
        blocked = self.target / SKILLS[-1]
        blocked.mkdir(parents=True)
        marker = blocked / "SKILL.md"
        marker.write_text("An unrelated skill", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "Existing skill differs"):
            install(self.project)
        self.assertEqual(list(self.target.iterdir()), [blocked])
        self.assertEqual(marker.read_text(encoding="utf-8"), "An unrelated skill")

    def test_adds_six_skills_to_an_existing_seven_skill_install(self):
        additions = {"feature-planning", "release-readiness",
                     "accessibility-review", "systematic-debugging",
                     "product-ui-design", "spec-driven-delivery"}
        old = {name: (BUNDLE / name / "SKILL.md").read_bytes()
               for name in SKILLS if name not in additions}
        for name, content in old.items():
            directory = self.target / name
            directory.mkdir(parents=True)
            (directory / "SKILL.md").write_bytes(content)
        self.assertIn("Installed 6 skill(s)", install(self.project))
        for name, content in old.items():
            self.assertEqual((self.target / name / "SKILL.md").read_bytes(), content)
        for name in additions:
            self.assertTrue((self.target / name / "SKILL.md").is_file())

    def test_adds_two_skills_to_an_existing_eleven_skill_install(self):
        additions = {"product-ui-design", "spec-driven-delivery"}
        old = {name: (BUNDLE / name / "SKILL.md").read_bytes()
               for name in SKILLS if name not in additions}
        self.assertEqual(len(old), 11)
        for name, content in old.items():
            directory = self.target / name
            directory.mkdir(parents=True)
            (directory / "SKILL.md").write_bytes(content)
        self.assertIn("Installed 2 skill(s)", install(self.project))
        for name, content in old.items():
            self.assertEqual((self.target / name / "SKILL.md").read_bytes(), content)
        for name in additions:
            self.assertTrue((self.target / name / "SKILL.md").is_file())

    def test_does_not_follow_a_link_outside_the_project(self):
        other = Path(self.temp.name) / "other"
        other.mkdir()
        try:
            (self.project / ".agents").symlink_to(other, target_is_directory=True)
        except OSError as error:
            self.skipTest(f"Symlink creation unavailable: {error}")
        with self.assertRaisesRegex(ValueError, "Not a regular project directory"):
            install(self.project)
        self.assertEqual(list(other.iterdir()), [])


if __name__ == "__main__":
    unittest.main()
