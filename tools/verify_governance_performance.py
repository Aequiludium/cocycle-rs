"""Run the existing integrated pipeline protocol in a fresh artifact directory."""
import json
import math
import os
from pathlib import Path
import platform
import re
import subprocess
import sys
import tempfile
import time

ROOT = Path(__file__).resolve().parent.parent
FULL_REVISION = re.compile(r"\A[0-9a-f]{40}\Z")
PROPERTIES = (
    "performance.integrated_public_paths",
    "performance.complete_cost",
    "performance.exact_revision",
    "performance.output_parity",
)
SAMPLES = 12


def _full_commit(value):
    return isinstance(value, str) and FULL_REVISION.fullmatch(value) is not None


def _nonnegative_integer(value):
    return isinstance(value, int) and not isinstance(value, bool) and value >= 0


def expected_revision():
    """Return the target revision supplied by verify-feature, or git HEAD."""
    target = os.environ.get("GOVERNANCE_TARGET_REVISION")
    if target is not None:
        return target
    try:
        return subprocess.check_output(
            ["git", "rev-parse", "HEAD"], cwd=ROOT, text=True, stderr=subprocess.DEVNULL
        ).strip()
    except (OSError, subprocess.CalledProcessError):
        return None


def _property_result(status, evidence):
    return {"status": status, "evidence": evidence}


def evaluate_properties(summary, returncode, elapsed, expected):
    """Evaluate each declared property from the actual protocol summary."""
    present = isinstance(summary, dict) and bool(summary)
    if not present:
        summary = {}

    if not present:
        exact_revision = _property_result("incomplete", "summary.json is missing or empty")
    elif not _full_commit(expected):
        exact_revision = _property_result(
            "failed", "expected target revision is unavailable or not a full 40-hex commit"
        )
    elif not (_full_commit(summary.get("harness_commit"))
              and _full_commit(summary.get("kernel_commit"))):
        exact_revision = _property_result(
            "failed", "harness_commit and kernel_commit must both be full 40-hex commits"
        )
    elif (summary.get("harness_commit") != expected
          or summary.get("kernel_commit") != expected):
        exact_revision = _property_result(
            "failed", "harness_commit and kernel_commit do not match the expected target revision"
        )
    else:
        exact_revision = _property_result(
            "passed", f"harness_commit and kernel_commit equal expected revision {expected}"
        )

    cases = summary.get("cases")
    measurements = summary.get("worker_measurements")
    samples = summary.get("samples_per_worker")
    passed_status = returncode == 0 and summary.get("status") == "passed"

    if not present:
        public_paths = _property_result("incomplete", "summary.json is missing or empty")
    elif (passed_status and _nonnegative_integer(cases) and cases > 0
          and _nonnegative_integer(measurements) and measurements >= cases):
        public_paths = _property_result(
            "passed", f"{cases} cases and at least {measurements} worker measurements recorded"
        )
    else:
        public_paths = _property_result(
            "failed", "protocol did not record passed positive cases and worker measurements"
        )

    if not present:
        complete_cost = _property_result("incomplete", "summary.json is missing or empty")
    elif (passed_status and math.isfinite(elapsed) and elapsed >= 0
          and _nonnegative_integer(cases) and cases > 0
          and _nonnegative_integer(measurements) and measurements >= cases
          and samples == SAMPLES):
        complete_cost = _property_result(
            "passed",
            f"{SAMPLES} samples per worker and controller wall time {elapsed:.6f}s recorded",
        )
    else:
        complete_cost = _property_result(
            "failed", "protocol did not record a complete cost with the declared sample count"
        )

    if not present:
        output_parity = _property_result("incomplete", "summary.json is missing or empty")
    elif (passed_status and summary.get("sources_unchanged") is True
          and summary.get("failed_cases") == []):
        output_parity = _property_result(
            "passed", "passed protocol reports unchanged sources and no failed cases"
        )
    else:
        output_parity = _property_result(
            "failed", "protocol did not certify unchanged sources and passing output parity"
        )

    return {
        "performance.integrated_public_paths": public_paths,
        "performance.complete_cost": complete_cost,
        "performance.exact_revision": exact_revision,
        "performance.output_parity": output_parity,
    }


def main():
    if platform.system() != "Linux":
        print("The existing pipeline protocol requires Linux /proc and resource limits.")
        return 78
    sources = {name: os.environ.get(name) for name in (
        "GOVERNANCE_GUDHI_SOURCE", "GOVERNANCE_RIPSER_SOURCE")}
    if not all(value and Path(value).is_dir() for value in sources.values()):
        print("Configure the pinned GUDHI and Ripser source directories from benches/native/README.md.")
        return 78
    parent = ROOT / "target/governance-verification"
    parent.mkdir(parents=True, exist_ok=True)
    output = Path(tempfile.mkdtemp(prefix="integrated-", dir=parent)) / "pipeline"
    command = [sys.executable, str(ROOT / "tools/benchmark_rips_pipeline.py"),
               "--quick", "--samples", str(SAMPLES), "--output", str(output),
               "--gudhi-source", sources["GOVERNANCE_GUDHI_SOURCE"],
               "--ripser-source", sources["GOVERNANCE_RIPSER_SOURCE"]]
    if os.environ.get("GOVERNANCE_BOOST_INCLUDE"):
        command += ["--boost-include", os.environ["GOVERNANCE_BOOST_INCLUDE"]]
    print("Executing:", command, flush=True)
    print("Evidence:", output, flush=True)
    started = time.perf_counter()
    result = subprocess.run(command, cwd=ROOT, check=False)
    elapsed = time.perf_counter() - started
    summary = {}
    if (output / "summary.json").is_file():
        try:
            loaded = json.loads((output / "summary.json").read_text())
        except (OSError, ValueError):
            loaded = None
        if isinstance(loaded, dict):
            summary = loaded
    properties = evaluate_properties(summary, result.returncode, elapsed, expected_revision())
    complete = all(properties[name]["status"] == "passed" for name in PROPERTIES)
    record = {
        "status": "passed" if complete else "failed", "command": command,
        "pipeline_directory": str(output), "returncode": result.returncode,
        "controller_wall_seconds": elapsed, "pipeline_summary": summary,
        "property_results": properties,
        "controller_scope": "Full protocol invocation including build, fixtures, parsing, warmups, workers, independent comparison and artifact output; not a per-backend speed ranking.",
        "worker_scope": "The unchanged pipeline's declared input/construction/expansion/compute/export bins; excludes fixture I/O and independent controller validation.",
    }
    record_path = output.parent / "governance-run.json"
    record_path.write_text(json.dumps(record, indent=2) + "\n")
    properties_path = os.environ.get("GOVERNANCE_PROPERTY_RESULTS")
    if properties_path:
        target = Path(properties_path)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(json.dumps(properties, indent=2) + "\n")
    return 0 if complete else result.returncode or 1


if __name__ == "__main__":
    raise SystemExit(main())
