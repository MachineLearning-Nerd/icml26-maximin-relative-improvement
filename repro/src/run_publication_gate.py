"""Fail-closed local gate for the complete six-claim artifact."""

from __future__ import annotations

import hashlib
import json
import subprocess
import sys
from pathlib import Path

import pandas as pd


def load(name: str) -> dict:
    path = Path("outputs") / name
    if not path.is_file():
        raise SystemExit(f"missing required evidence: {path}")
    return json.loads(path.read_text(encoding="utf-8"))


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    tests = subprocess.run(
        [sys.executable, "-m", "unittest", "repro.tests.test_theory", "-v"],
        check=False,
        text=True,
        capture_output=True,
    )
    if tests.returncode:
        raise SystemExit(f"unit-test gate failed:\n{tests.stdout}\n{tests.stderr}")
    source = load("source_contract.json")
    theory = load("theory_verdict.json")
    readback = load("acs_readback_verdict.json")
    manifest = load("acs_protocol_results.manifest.json")
    results_path = Path("outputs/acs_protocol_results.csv")
    result = pd.read_csv(results_path)
    literal_scope = (
        manifest["state_count"] == 50
        and manifest["weight_count"] == 10_001
        and manifest["configuration_count"] == 400
        and len(result) == 400
        and result["state"].nunique() == 50
        and result["partition"].nunique() == 2
        and result["features"].nunique() == 4
        and bool(result["mmri_no_harm"].all())
    )
    verdict = {
        "paper": "9KOJdlFH82",
        "source_contract_passed": source["passed"],
        "finite_claim_certificates_passed": theory["passed"],
        "literal_acs_scope_passed": literal_scope,
        "independent_acs_readback_passed": readback["passed"],
        "acs_result_sha256": digest(results_path),
        "expected_claims": 6,
        "tests_passed": True,
    }
    verdict["passed"] = bool(all(value for key, value in verdict.items() if key.endswith("_passed")))
    verdict["publication_gate_passed"] = verdict["passed"]
    Path("outputs/publication_gate.json").write_text(json.dumps(verdict, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(verdict, indent=2))
    if not verdict["passed"]:
        raise SystemExit("publication gate failed")


if __name__ == "__main__":
    main()
