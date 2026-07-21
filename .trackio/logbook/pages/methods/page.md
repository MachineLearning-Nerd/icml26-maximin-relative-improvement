# Methods


---
<!-- trackio-cell
{"type": "code", "id": "cell_06393c83cd3e", "created_at": "2026-07-21T10:12:15+00:00", "title": "Source contract", "command": [".venv/bin/python", "repro/src/verify_source_contract.py"], "exit_code": 0, "duration_s": 0.047}
-->
````bash
$ .venv/bin/python repro/src/verify_source_contract.py
````

exit 0 · 0.0s


````python title=verify_source_contract.py
"""Fail-closed source-pin and source-anchor checker for arXiv 2602.04155v2."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path


EXPECTED_SHA256 = "bbed4ff1c1adea761d5d64f0450ceb45515463d030e312c93c1ae0cff30a7376"
DEFAULT_ARCHIVE = Path("/tmp/9KOJdlFH82_source_20260721.tar")
DEFAULT_TEX_DIR = Path("/tmp/9KOJdlFH82_tex_20260721")


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def main() -> None:
    archive = Path(__import__("os").environ.get("SOURCE_ARCHIVE", DEFAULT_ARCHIVE))
    tex_dir = Path(__import__("os").environ.get("SOURCE_TEX_DIR", DEFAULT_TEX_DIR))
    if not archive.is_file() or not tex_dir.is_dir():
        raise SystemExit("source archive/TeX directory unavailable; set SOURCE_ARCHIVE and SOURCE_TEX_DIR")

    actual_sha = sha256(archive)
    if actual_sha != EXPECTED_SHA256:
        raise SystemExit(f"source SHA mismatch: {actual_sha}")
    draft = (tex_dir / "draft.tex").read_text(encoding="utf-8")
    appendix = (tex_dir / "appendix.tex").read_text(encoding="utf-8")
    anchors = {
        "definition": "\\label{eq:rel_reward_opt_fnt}",
        "no_harm": "\\label{thm:bounded_loss}",
        "two_group": "\\label{prop:axioms}",
        "multi_group": "\\label{prop:generalized_axioms}",
        "rate": "\\label{thm:RI_main}",
        "axiom_table": "\\label{tab:axiom_comparison}",
        "acs_protocol": "\\label{sec:experiments_detail}",
        "no_harm_proof": "Proof of Theorem~\\ref{thm:bounded_loss}",
        "rate_proof": "Proof of Theorem~\\ref{thm:RI_main}",
    }
    source = draft + appendix
    missing = [name for name, needle in anchors.items() if needle not in source]
    if missing:
        raise SystemExit(f"missing primary-source anchors: {missing}")
    executable_extensions = {".py", ".ipynb", ".r", ".csv"}
    released_executables = sorted(
        item.relative_to(tex_dir).as_posix()
        for item in tex_dir.rglob("*")
        if item.is_file() and item.suffix.lower() in executable_extensions
    )
    verdict = {
        "source_archive": str(archive),
        "source_sha256": actual_sha,
        "anchors_present": sorted(anchors),
        "released_executable_or_tabular_artifacts": released_executables,
        "passed": not missing and not released_executables,
    }
    Path("outputs").mkdir(exist_ok=True)
    Path("outputs/source_contract.json").write_text(json.dumps(verdict, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(verdict, indent=2))


if __name__ == "__main__":
    main()

````


````output
{
  "source_archive": "/tmp/9KOJdlFH82_source_20260721.tar",
  "source_sha256": "bbed4ff1c1adea761d5d64f0450ceb45515463d030e312c93c1ae0cff30a7376",
  "anchors_present": [
    "acs_protocol",
    "axiom_table",
    "definition",
    "multi_group",
    "no_harm",
    "no_harm_proof",
    "rate",
    "rate_proof",
    "two_group"
  ],
  "released_executable_or_tabular_artifacts": [],
  "passed": true
}

````
