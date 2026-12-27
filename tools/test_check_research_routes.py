"""Failure controls for bounded research output acceptance."""
import json
from pathlib import Path
import tempfile
import unittest
from unittest import mock

import check_research_routes as checks


class ResearchRouteTests(unittest.TestCase):
    def records(self):
        updates = [{"kind": "feedback", "snapshot": f"edge-{i}", "iteration": i,
                    "theta": 1+2.**-i, "mass": 1+2.**-i, "finite_count": 1,
                    "loss": 0.5*4.**-i, "gradient": 2.**-i, "difference": 2.**-i,
                    "h": 1/1024} for i in range(9)]
        return updates + [{"kind": "tie", "theta": x, "mass": max(0., x),
                           "finite_count": int(x > 0), "loss": 0.5*(max(0., x)-1)**2}
                          for x in [-1/1024, 0., 1/1024]]

    def test_missing_or_reused_snapshot_cannot_pass(self):
        records = self.records()
        checks.check_feedback(records)
        with self.assertRaises(ValueError):
            checks.check_feedback(records[:-1])
        records[1]["snapshot"] = records[0]["snapshot"]
        with self.assertRaises(ValueError):
            checks.check_feedback(records)

    def test_false_tie_or_gradient_is_rejected(self):
        for field, index, value in [("finite_count", 10, 1), ("gradient", 0, 0.),
                                    ("difference", 2, 10.)]:
            records = self.records()
            records[index][field] = value
            with self.assertRaises(ValueError):
                checks.check_feedback(records)

    def test_empty_or_repeated_sheaf_output_cannot_pass(self):
        with self.assertRaises(ValueError):
            checks.check_sheaf([])
        with self.assertRaises(ValueError):
            checks.check_sheaf([{"name": "nonconstant"}]*6)

    def test_worker_timeout_retains_a_failure_record(self):
        with tempfile.TemporaryDirectory() as temporary:
            worker = Path(temporary) / "worker"
            worker.write_bytes(b"binary")
            output = Path(temporary) / "worker.json"
            timeout = checks.subprocess.TimeoutExpired(
                [str(worker)], 30, output="partial output", stderr="slow worker")
            with mock.patch.object(checks.subprocess, "run", side_effect=timeout):
                with self.assertRaisesRegex(ValueError, "timed out after 30 seconds"):
                    checks.run(worker, output)
            record = json.loads(output.read_text(encoding="utf-8"))
            self.assertIsNone(record["exit_code"])
            self.assertEqual(record["error"], "timeout")
            self.assertEqual(record["stdout"], "partial output")
            self.assertEqual(record["stderr"], "slow worker")
            self.assertIsNotNone(record["process_elapsed_ns"])
            self.assertEqual(len(record["worker_sha256"]), 64)

    def test_worker_start_failure_retains_a_failure_record(self):
        with tempfile.TemporaryDirectory() as temporary:
            worker = Path(temporary) / "missing-worker"
            output = Path(temporary) / "worker.json"
            with mock.patch.object(checks.subprocess, "run",
                                   side_effect=FileNotFoundError("missing executable")):
                with self.assertRaisesRegex(ValueError, "failed to start"):
                    checks.run(worker, output)
            record = json.loads(output.read_text(encoding="utf-8"))
            self.assertIsNone(record["exit_code"])
            self.assertEqual(record["error"], "start_failure")
            self.assertIn("FileNotFoundError", record["stderr"])
            self.assertIsNone(record["worker_sha256"])

    def test_existing_output_directory_reports_a_fresh_directory_error(self):
        with tempfile.TemporaryDirectory() as temporary:
            output = Path(temporary) / "existing"
            output.mkdir()
            with self.assertRaisesRegex(ValueError, "choose a fresh output directory"):
                checks.prepare_output(output)


if __name__ == "__main__":
    unittest.main()
