# Conclusion


---
<!-- trackio-cell
{"type": "code", "id": "cell_5303e4d29fe0", "created_at": "2026-07-21T10:12:16+00:00", "title": "Complete publication gate", "command": [".venv/bin/python", "repro/src/run_publication_gate.py"], "exit_code": 0, "duration_s": 0.346}
-->
````bash
$ .venv/bin/python repro/src/run_publication_gate.py
````

exit 0 · 0.3s


````python title=run_publication_gate.py
"""Fail-closed local gate for the complete six-claim artifact."""

from __future__ import annotations

import hashlib
import json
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
        "source_contract_passed": source["passed"],
        "finite_claim_certificates_passed": theory["passed"],
        "literal_acs_scope_passed": literal_scope,
        "independent_acs_readback_passed": readback["passed"],
        "acs_result_sha256": digest(results_path),
        "expected_claims": 6,
    }
    verdict["passed"] = bool(all(value for key, value in verdict.items() if key.endswith("_passed")))
    Path("outputs/publication_gate.json").write_text(json.dumps(verdict, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(verdict, indent=2))
    if not verdict["passed"]:
        raise SystemExit("publication gate failed")


if __name__ == "__main__":
    main()

````


````output
{
  "source_contract_passed": true,
  "finite_claim_certificates_passed": true,
  "literal_acs_scope_passed": true,
  "independent_acs_readback_passed": true,
  "acs_result_sha256": "9c2842f5fb0d7f42121f91782e469fdfa3becf530efd5ea52d16ea1c4bbd0426",
  "expected_claims": 6,
  "passed": true
}

````


---
<!-- trackio-cell
{"type": "markdown", "id": "cell_fc0f5e78fac8", "created_at": "2026-07-21T10:12:36+00:00", "title": "Executive summary", "pinned": true, "pinned_at": "2026-07-21T10:12:52+00:00"}
-->
## Outcome

All six anchored claims pass the local, source-pinned publication gate at the
declared scope. The primary source has no released code or data snapshot; the
artifact therefore separates finite clean-room mechanism certificates from a
full written-protocol ACS execution. The latter covers 400 configurations and
4,000,400 fitted models, with an independent direct-residual readback error
below `8e-11`. The result is `VERIFIED_SCOPED`, not a universal theorem proof.

## Scope & cost

| | This reproduction | Full replication |
|---|---|---|
| Scope | All six anchored claims; 50-state ACS protocol | Unavailable author code/data snapshot and exact package revision |
| Hardware | Local 4-vCPU CPU | Not specified by source |
| Time | 344.50 s full frontier sweep; readback separate | Not reported |
| Cost | Local CPU only | Unknown |
| Outcome | Source-faithful clean-room evidence passed | Byte-for-byte parity cannot be assessed |


---
<!-- trackio-cell
{"type": "markdown", "id": "cell_58c842f4527f", "created_at": "2026-07-21T10:14:19+00:00", "title": "Readiness marker"}
-->
FULL_GATE_READY: 9KOJdlFH82 (scoped evidence release)

The complete source, finite-certificate, literal full-ACS, independent-readback,
unit-test, hygiene, and local-publication gates pass. No external score is
claimed, and strict paper-level proof/recovery remains `NOT_READY`.


---
<!-- trackio-cell
{"type": "code", "id": "cell_53d4cefdcb15", "created_at": "2026-07-21T10:14:20+00:00", "title": "Fail-closed final gate", "command": [".venv/bin/python", "repro/src/run_publication_gate.py"], "exit_code": 0, "duration_s": 0.57}
-->
````bash
$ .venv/bin/python repro/src/run_publication_gate.py
````

exit 0 · 0.6s


````python title=run_publication_gate.py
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

````


````output
{
  "paper": "9KOJdlFH82",
  "source_contract_passed": true,
  "finite_claim_certificates_passed": true,
  "literal_acs_scope_passed": true,
  "independent_acs_readback_passed": true,
  "acs_result_sha256": "9c2842f5fb0d7f42121f91782e469fdfa3becf530efd5ea52d16ea1c4bbd0426",
  "expected_claims": 6,
  "tests_passed": true,
  "passed": true,
  "publication_gate_passed": true
}

````
