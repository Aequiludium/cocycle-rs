"""An empty or failed protocol must not become completed feature evidence."""
import json
from pathlib import Path
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

import verify_governance_performance as verify

HEAD = "a" * 40
OTHER = "b" * 40


def passing_summary(**overrides):
    summary = {
        "status": "passed",
        "sources_unchanged": True,
        "cases": 2,
        "worker_measurements": 24,
        "samples_per_worker": 12,
        "harness_commit": HEAD,
        "kernel_commit": HEAD,
        "failed_cases": [],
        "dirty": False,
    }
    summary.update(overrides)
    return summary


class GovernancePerformanceTests(unittest.TestCase):
    def run_case(self, summary, *, returncode=0, target=HEAD, property_results=False):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        root = Path(temporary.name)

        def run(command, **_options):
            output = Path(command[command.index("--output") + 1])
            output.mkdir()
            if summary is not None:
                (output / "summary.json").write_text(json.dumps(summary))
            return SimpleNamespace(returncode=returncode)

        env = {
            "GOVERNANCE_GUDHI_SOURCE": temporary.name,
            "GOVERNANCE_RIPSER_SOURCE": temporary.name,
        }
        properties_path = root / "properties.json"
        if property_results:
            env["GOVERNANCE_PROPERTY_RESULTS"] = str(properties_path)
        with patch.object(verify, "ROOT", root), patch.object(
            verify.platform, "system", return_value="Linux"
        ), patch.dict(verify.os.environ, env, clear=False), patch.object(
            verify.subprocess, "run", side_effect=run
        ):
            if target is None:
                verify.os.environ.pop("GOVERNANCE_TARGET_REVISION", None)
            else:
                verify.os.environ["GOVERNANCE_TARGET_REVISION"] = target
            code = verify.main()
        record = json.loads(
            next(root.glob("target/governance-verification/*/governance-run.json")).read_text()
        )
        properties = (
            json.loads(properties_path.read_text()) if properties_path.is_file() else None
        )
        return code, record, properties

    def test_missing_and_failed_summary_cannot_pass_on_exit_zero(self):
        for summary in (None, {"status": "failed"}, {"status": "passed", "cases": 0}):
            with self.subTest(summary=summary):
                code, record, properties = self.run_case(
                    summary, target=HEAD, property_results=True
                )
                self.assertEqual(code, 1)
                self.assertEqual(record["status"], "failed")
                self.assertNotEqual(
                    record["property_results"]["performance.exact_revision"]["status"],
                    "passed",
                )
                self.assertEqual(properties, record["property_results"])

    def test_matching_full_revisions_pass_and_emit_property_results(self):
        code, record, properties = self.run_case(
            passing_summary(), target=HEAD, property_results=True
        )
        self.assertEqual(code, 0)
        self.assertEqual(record["status"], "passed")
        self.assertEqual(
            set(record["property_results"]), set(verify.PROPERTIES)
        )
        self.assertTrue(
            all(result["status"] == "passed" for result in record["property_results"].values())
        )
        self.assertEqual(properties, record["property_results"])

    def test_missing_malformed_and_mismatched_revisions_are_rejected(self):
        missing = passing_summary()
        missing.pop("harness_commit")
        missing.pop("kernel_commit")
        cases = [
            ("missing fields", missing, HEAD),
            ("non-hex", passing_summary(harness_commit="HEAD", kernel_commit="HEAD"), HEAD),
            ("short hex", passing_summary(harness_commit="a" * 39, kernel_commit="a" * 39), HEAD),
            ("different from each other",
             passing_summary(harness_commit=HEAD, kernel_commit=OTHER), HEAD),
            ("mismatched target", passing_summary(), OTHER),
            ("invalid target", passing_summary(), "main"),
        ]
        for name, summary, target in cases:
            with self.subTest(case=name):
                code, record, _ = self.run_case(summary, target=target)
                self.assertEqual(code, 1)
                self.assertEqual(record["status"], "failed")
                self.assertNotEqual(
                    record["property_results"]["performance.exact_revision"]["status"],
                    "passed",
                )

    def test_output_parity_requires_explicit_empty_failed_cases(self):
        missing = passing_summary()
        missing.pop("failed_cases")
        cases = [
            ("missing", missing),
            ("null", passing_summary(failed_cases=None)),
            ("nonempty", passing_summary(failed_cases=["quick"])),
            ("wrong type", passing_summary(failed_cases={})),
        ]
        for name, summary in cases:
            with self.subTest(case=name):
                code, record, _ = self.run_case(summary, target=HEAD)
                self.assertEqual(code, 1)
                self.assertEqual(record["status"], "failed")
                self.assertEqual(
                    record["property_results"]["performance.output_parity"]["status"],
                    "failed",
                )
                self.assertEqual(
                    record["property_results"]["performance.exact_revision"]["status"],
                    "passed",
                )

    def test_git_head_fallback_binds_both_revisions(self):
        with patch.object(verify.subprocess, "check_output", return_value=HEAD + "\n"):
            code, record, _ = self.run_case(passing_summary(), target=None)
        self.assertEqual(code, 0)
        self.assertEqual(record["status"], "passed")
        with patch.object(verify.subprocess, "check_output", return_value=OTHER + "\n"):
            code, record, _ = self.run_case(passing_summary(), target=None)
        self.assertEqual(code, 1)
        self.assertEqual(record["status"], "failed")
        self.assertNotEqual(
            record["property_results"]["performance.exact_revision"]["status"],
            "passed",
        )

    def test_unsupported_platform_is_environment_incomplete(self):
        with patch.object(verify.platform, "system", return_value="Windows"):
            self.assertEqual(verify.main(), 78)


if __name__ == "__main__":
    unittest.main()
