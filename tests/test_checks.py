import tempfile
import unittest
from pathlib import Path
from repopulse.checks import inspect_project


class InspectProjectTests(unittest.TestCase):
    def test_detects_required_files(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "README.md").write_text("# Demo", encoding="utf-8")
            (root / "LICENSE").write_text("MIT", encoding="utf-8")
            results = {item["name"]: item for item in inspect_project(root)}
            self.assertTrue(results["README"]["passed"])
            self.assertTrue(results["LICENSE"]["passed"])

    def test_reports_missing_required_files(self):
        with tempfile.TemporaryDirectory() as temp:
            results = {item["name"]: item for item in inspect_project(temp)}
            self.assertFalse(results["README"]["passed"])
            self.assertTrue(results["README"]["required"])

    def test_detects_github_actions(self):
        with tempfile.TemporaryDirectory() as temp:
            workflows = Path(temp) / ".github" / "workflows"
            workflows.mkdir(parents=True)
            results = {item["name"]: item for item in inspect_project(temp)}
            self.assertTrue(results["GitHub Actions"]["passed"])


if __name__ == "__main__":
    unittest.main()
