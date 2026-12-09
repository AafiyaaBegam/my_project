import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]


class SubmissionContractTests(unittest.TestCase):
    def test_submission_declares_supported_neon_model(self):
        config = (ROOT / "submission.yaml").read_text(encoding="utf-8")
        self.assertIn("name: ple-neon-engine", config)
        self.assertIn("model_api: google-cloud/gemini-4-neon", config)
        self.assertIn("install: bash {src}/install.sh", config)
        self.assertIn("serve: /opt/harness/venv/bin/python {src}/serve.py", config)

    def test_python_sources_compile(self):
        for path in (ROOT / "serve.py", ROOT / "task_mcp.py", ROOT / "taskbridge.py"):
            compile(path.read_text(encoding="utf-8"), str(path), "exec")

    def test_engineering_prompt_has_required_controls(self):
        source = (ROOT / "serve.py").read_text(encoding="utf-8")
        required = [
            "evidence ledger",
            "latest approved revision",
            "dimensional checks",
            "hard safety and feasibility constraints",
            "Independently verify the work",
            "Do not fabricate professional approval",
        ]
        for phrase in required:
            self.assertIn(phrase, source)

    def test_installer_pins_and_verifies_agent_binary(self):
        script = (ROOT / "install.sh").read_text(encoding="utf-8")
        self.assertIn("AGY_SHA512=", script)
        self.assertIn("sha512sum -c -", script)
        self.assertIn("agy 1.4.10", script)

    def test_no_artifact_scores_are_claimed(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn("not submission-ready", readme)
        self.assertIn("No scores or evaluation artifacts are fabricated", readme)


if __name__ == "__main__":
    unittest.main()