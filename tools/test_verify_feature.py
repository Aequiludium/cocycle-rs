"""Caller-side feature verification must reject incomplete or unverifiable evidence."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parent / "verify-feature.mjs"
NODE = shutil.which("node")


def python_command(source):
    return [sys.executable, "-c", source]


def log_command(lines):
    source = "\n".join(f"print({line!r})" for line in lines)
    return python_command(source)


def reported_command(report):
    source = (
        "import json, os, pathlib\n"
        f"pathlib.Path(os.environ['GOVERNANCE_PROPERTY_RESULTS']).write_text("
        f"json.dumps({report!r}))\n"
    )
    return python_command(source)


@unittest.skipUnless(NODE, "node is required to run verify-feature tests")
class VerifyFeatureTests(unittest.TestCase):
    def invoke(self, check, *, dirty=False):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        base = Path(temporary.name)
        root = base / "repo"
        root.mkdir()
        output = base / "evidence"
        env = os.environ.copy()
        for key in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE",
                    "GIT_OBJECT_DIRECTORY", "GIT_ALTERNATE_OBJECT_DIRECTORIES"):
            env.pop(key, None)
        subprocess.run(["git", "init", "-q"], cwd=root, env=env, check=True)
        subprocess.run(["git", "config", "user.email", "test@example.com"], cwd=root, env=env, check=True)
        subprocess.run(["git", "config", "user.name", "Test"], cwd=root, env=env, check=True)
        subprocess.run(["git", "config", "commit.gpgsign", "false"], cwd=root, env=env, check=True)
        subprocess.run([
            "git", "remote", "add", "origin",
            "https://github.com/Aequiludium/cocycle-rs.git",
        ], cwd=root, env=env, check=True)
        manifest = {
            "version": 1,
            "outputDirectory": "target/governance-verification",
            "inputs": [],
            "features": [{
                "id": "feature.test",
                "description": "Test feature",
                "documentation": [],
                "checks": ["check"],
            }],
            "checks": [check],
        }
        (root / "governance.json").write_text(json.dumps(manifest))
        subprocess.run(["git", "add", "governance.json"], cwd=root, env=env, check=True)
        subprocess.run(["git", "commit", "-q", "--no-verify", "-m", "fixture"], cwd=root, env=env, check=True)
        if dirty:
            (root / "dirty.txt").write_text("uncommitted\n")
        completed = subprocess.run(
            [NODE, str(SCRIPT), "feature.test", "--output", str(output)],
            cwd=root, env=env, capture_output=True, text=True, timeout=60,
        )
        artifact_path = output / "execution.json"
        artifact = json.loads(artifact_path.read_text()) if artifact_path.exists() else None
        logs = {
            path.name: path.read_text()
            for path in output.glob("*.log")
        }
        return completed, artifact, logs

    def check(self, command, *, properties=("p",), evidence=None):
        evidence = evidence if evidence is not None else {
            property: {"reported": True} for property in properties
        }
        return {
            "id": "check",
            "kind": "command",
            "command": command,
            "properties": list(properties),
            "propertyEvidence": evidence,
            "requires": [],
            "timeoutSeconds": 10,
        }

    def test_rust_ignored_and_zero_test_outputs_are_incomplete(self):
        evidence = {"p": {"rustTests": ["rips"]}}
        cases = [
            (
                "ignored",
                ["     Running tests/rips.rs (target/debug/deps/rips-abc)",
                 "test result: ok. 3 passed; 0 failed; 1 ignored; 0 measured; 0 filtered out; finished in 0.00s"],
                "incomplete",
                1,
            ),
            (
                "zero",
                ["     Running tests/rips.rs (target/debug/deps/rips-abc)",
                 "test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s"],
                "incomplete",
                1,
            ),
            (
                "passing",
                ["     Running tests/rips.rs (target/debug/deps/rips-abc)",
                 "test result: ok. 3 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s"],
                "passed",
                0,
            ),
        ]
        for name, lines, expected_status, expected_code in cases:
            with self.subTest(case=name):
                completed, artifact, logs = self.invoke(
                    self.check(log_command(lines), evidence=evidence)
                )
                self.assertEqual(completed.returncode, expected_code)
                self.assertEqual(artifact["status"], expected_status)
                check = artifact["report"]["execution"]["checks"][0]
                self.assertEqual(check["status"], expected_status)
                self.assertEqual(check["assertions"][0]["status"], expected_status)
                if name == "passing":
                    self.assertIn("rips:", check["assertions"][0].get("detail", ""))
                    self.assertIn("failed", logs["check.log"])

    def test_rust_cargo_colored_output_parses_four_targets(self):
        evidence = {
            "persistence.output_semantics": {"rustTests": ["rips"]},
            "persistence.independent_oracle": {"rustTests": ["rips_expansion", "prime_fields"]},
            "persistence.resource_recovery": {"rustTests": ["rips_resources"]},
        }
        lines = [
            "\x1b[1m\x1b[33mwarning\x1b[0m\x1b[1m: `package.homepage` is redundant\x1b[0m",
            "\x1b[1m\x1b[92m     Running\x1b[0m tests/prime_fields.rs (target/debug/deps/prime_fields-abc)",
            "\x1b[1m\x1b[92mtest result:\x1b[0m ok. 7 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s",
            "\x1b[1m\x1b[92m     Running\x1b[0m tests/rips.rs (target/debug/deps/rips-abc)",
            "\x1b[1m\x1b[92mtest result:\x1b[0m ok. 8 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s",
            "\x1b[1m\x1b[92m     Running\x1b[0m tests/rips_expansion.rs (target/debug/deps/rips_expansion-abc)",
            "\x1b[1m\x1b[92mtest result:\x1b[0m ok. 8 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s",
            "\x1b[1m\x1b[92m     Running\x1b[0m tests/rips_resources.rs (target/debug/deps/rips_resources-abc)",
            "\x1b[1m\x1b[92mtest result:\x1b[0m ok. 4 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s",
        ]
        completed, artifact, logs = self.invoke(
            self.check(log_command(lines), properties=tuple(evidence), evidence=evidence)
        )
        self.assertEqual(completed.returncode, 0)
        self.assertEqual(artifact["status"], "passed")
        check = artifact["report"]["execution"]["checks"][0]
        self.assertEqual(check["status"], "passed")
        self.assertEqual(
            [item["status"] for item in check["assertions"]], ["passed"] * 3
        )
        self.assertEqual(
            check["assertions"][1]["detail"],
            "rips_expansion: 8 passed, 0 failed, 0 ignored; prime_fields: 7 passed, 0 failed, 0 ignored",
        )
        self.assertIn("\x1b[", logs["check.log"])

    def test_rust_ignored_output_is_incomplete_even_with_reported_pass(self):
        for summary in (
            "test result: ok. 3 passed; 0 failed; 2 ignored; 0 measured; 0 filtered out; finished in 0.00s",
            "test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s",
        ):
            with self.subTest(summary=summary):
                report = {"p": {"status": "passed", "evidence": "caller pass"}}
                command = python_command(
                    "import json, os, pathlib\n"
                    f"print({summary!r})\n"
                    "pathlib.Path(os.environ['GOVERNANCE_PROPERTY_RESULTS']).write_text("
                    f"json.dumps({report!r}))\n"
                )
                completed, artifact, _ = self.invoke(self.check(command))
                self.assertEqual(completed.returncode, 1)
                self.assertEqual(artifact["status"], "incomplete")
                check = artifact["report"]["execution"]["checks"][0]
                self.assertEqual(check["status"], "incomplete")

    def test_reported_property_results_are_required_and_validated(self):
        cases = [
            ("missing", None, "incomplete"),
            ("passed", {"p": {"status": "passed", "evidence": "ok"}}, "passed"),
            ("incomplete", {"p": {"status": "incomplete", "evidence": "pending"}}, "incomplete"),
            ("failed", {"p": {"status": "failed", "evidence": "broken"}}, "failed"),
            ("missing property", {"other": {"status": "passed"}}, "incomplete"),
            ("malformed result", {"p": {"status": "done"}}, "incomplete"),
        ]
        for name, report, expected_status in cases:
            with self.subTest(case=name):
                command = python_command("print('done')") if report is None else reported_command(report)
                completed, artifact, _ = self.invoke(self.check(command))
                self.assertEqual(completed.returncode, 0 if expected_status == "passed" else 1)
                self.assertEqual(artifact["status"], expected_status)
                check = artifact["report"]["execution"]["checks"][0]
                self.assertEqual(check["status"], expected_status)
                self.assertEqual(check["assertions"][0]["status"], expected_status)

    def test_ansi_python_unittest_output_parses_after_stripping(self):
        completed, artifact, logs = self.invoke(
            self.check(
                log_command(["\x1b[32mRan 2 tests in 0.01s\x1b[0m", "\x1b[32mOK\x1b[0m"]),
                evidence={"p": {"pythonUnittest": True}},
            )
        )
        self.assertEqual(completed.returncode, 0)
        self.assertEqual(artifact["status"], "passed")
        self.assertEqual(
            artifact["report"]["execution"]["checks"][0]["assertions"][0]["status"],
            "passed",
        )
        self.assertIn("\x1b[", logs["check.log"])

    def test_python_unittest_evidence_requires_passing_nonzero_tests(self):
        evidence = {"p": {"pythonUnittest": True}}
        cases = [
            ("passed", ["Ran 3 tests in 0.10s", "OK"], "passed"),
            ("zero", ["Ran 0 tests in 0.00s", "OK"], "incomplete"),
            ("skipped", ["Ran 3 tests in 0.10s", "OK (skipped=1)"], "incomplete"),
            ("failed", ["Ran 3 tests in 0.10s", "FAILED (failures=1)"], "failed"),
        ]
        for name, lines, expected_status in cases:
            with self.subTest(case=name):
                completed, artifact, _ = self.invoke(
                    self.check(log_command(lines), evidence=evidence)
                )
                self.assertEqual(artifact["status"], expected_status)
                self.assertEqual(
                    artifact["report"]["execution"]["checks"][0]["assertions"][0]["status"],
                    expected_status,
                )

    def test_initial_dirty_workspace_is_recorded_and_marked_incomplete(self):
        completed, artifact, logs = self.invoke(
            self.check(log_command(["ran"])), dirty=True
        )
        self.assertEqual(completed.returncode, 1)
        self.assertEqual(artifact["status"], "incomplete")
        self.assertTrue(
            any("Uncommitted target workspace" in issue for issue in artifact["plan"]["issues"])
        )
        check = artifact["report"]["execution"]["checks"][0]
        self.assertEqual(check["status"], "incomplete")
        self.assertIsNone(check["exitCode"])
        self.assertIn("Uncommitted target workspace", logs["check.log"])
        self.assertNotIn("ran", logs["check.log"])

    def test_missing_property_evidence_definition_is_rejected(self):
        check = self.check(log_command(["Ran 1 test in 0.00s", "OK"]))
        check.pop("propertyEvidence")
        completed, artifact, _ = self.invoke(check)
        self.assertNotEqual(completed.returncode, 0)
        self.assertIsNone(artifact)
        self.assertIn("Invalid property evidence", completed.stderr)


if __name__ == "__main__":
    unittest.main()
