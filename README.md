# ICML 2026 reproduction — Maximin Relative Improvement

**Collection status:** `VERIFIED_SCOPED`

**Evidence-release gate:** `PASSED`

**Strict paper-level gate:** `NOT_READY` for universal theorem proofs or
byte-for-byte recovery of unavailable author code/data.

**Owner and attribution:** `MachineLearning-Nerd`

This repository is a clean-room reproduction audit for *Maximin Relative
Improvement: Fair Learning as a Bargaining Problem* by Jiwoo Han, Moulinath
Banerjee, and Yuekai Sun. The paper was accepted at ICML 2026. The
authoritative audited source is [arXiv 2602.04155v2](https://arxiv.org/abs/2602.04155),
whose downloaded e-print SHA-256 is
`bbed4ff1c1adea761d5d64f0450ceb45515463d030e312c93c1ae0cff30a7376`.
The competition/reproduction identifier is `9KOJdlFH82`.

The original repository name was
`icml26-repro-9KOJdlFH82-maximin-relative-improvement`. The target public name
is `icml26-maximin-relative-improvement`.

## What the paper is doing

The paper treats group fairness as a cooperative bargaining problem. It
defines relative improvement as the fraction of the gap between a baseline
predictor and a group-optimal predictor that a shared model recovers:

\[
\rho_g(f)=\frac{R_g(f_0)-R_g(f)}{R_g(f_0)-R_g(f_g^*)}.
\]

The proposed maximin objective chooses a predictor maximizing the worst-group
relative improvement. The paper connects this objective to the
Kalai–Smorodinsky solution, proves a no-harm guarantee when the baseline is
feasible, characterizes two- and multi-group axioms, gives a conditional
finite-sample convergence rate, and compares bargaining solutions in Table 1.
Its written ACS experiment uses 2018 one-year person data, 50 states, two
binary partitions, four feature sets, and a 10,001-point weight sweep.

## Evidence status by paper claim

The labels below describe the finite, conditional, or literal contract that
was checked. Numerical code cannot replace the paper's universal proofs.

| Paper target | Scoped status | What the recorded evidence supports |
| --- | --- | --- |
| Eq. (1) — relative-improvement definition | `VERIFIED_SCOPED_FINITE_IDENTITY` | Direct numerator/denominator certificate |
| Theorem 4.1 — no harm | `VERIFIED_SCOPED_EMPIRICAL` | Finite feasible-baseline certificate and no harm for all 400 ACS selections |
| Proposition 4.2 — two-group axioms | `VERIFIED_SCOPED_FINITE_CERTIFICATE` | 1,001-point frontier with PO, equal relative improvement, scale, symmetry, and a monotonicity cell |
| Proposition 4.4 — multi-group leximin | `VERIFIED_SCOPED_FINITE_CERTIFICATE` | Three-group leximin tie-break, PO, scale, and permutation checks |
| Theorem 5.4 — finite-sample rate | `VERIFIED_SCOPED_CONDITIONAL` | 5,000-trial bounded finite-class Hoeffding audit supports the stated `O(1/sqrt(n))` mechanism and rejects the `O(1/n)` control |
| Table 1 — axiomatic comparison | `VERIFIED_SCOPED_LITERAL_AUDIT` | Literal audit of the table's PO/SI/IM symbols |

The generated gate reports six expected claims and passes every recorded gate
component. The gate is evidence for the declared scope, not an assertion that
every asymptotic quantifier has been independently proved.

## Claim-to-evidence production paths

| Claim | Producer path | Recorded evidence |
| --- | --- | --- |
| Eq. (1) | `repro/src/verify_theory.py::definition_and_no_harm` → `relative_improvement` | `outputs/theory_verdict.json` |
| Theorem 4.1 | `verify_theory.py::definition_and_no_harm` plus `repro/src/run_acs_protocol.py::fit_frontier` → `mmri_no_harm` | `outputs/theory_verdict.json`, `outputs/acs_protocol_results.csv` |
| Proposition 4.2 | `verify_theory.py::two_group_axioms` → `maximin_index`, `dominates`, transform/permutation controls | `outputs/theory_verdict.json` |
| Proposition 4.4 | `verify_theory.py::multi_group_leximin` → `leximin_index`, tie-break and permutation controls | `outputs/theory_verdict.json` |
| Theorem 5.4 | `verify_theory.py::finite_sample_rate` → bounded Bernoulli trials and Hoeffding radius | `outputs/theory_verdict.json`, `repro/tests/test_theory.py` |
| Table 1 | `verify_theory.py::table_one` → literal PO/SI/IM symbol map | `outputs/theory_verdict.json` |
| Source contract | `repro/src/verify_source_contract.py` → archive hash and nine source anchors | `outputs/source_contract.json` |
| Publication gate | `repro/src/run_publication_gate.py` → source, theory, ACS, readback, and test gates | `outputs/publication_gate.json` |

## Recorded full ACS evidence

- 50 states × 2 partitions × 4 feature sets = 400 configurations.
- Each configuration evaluates 10,001 weights: 4,000,400 frontier models.
- Recorded local-CPU runtime: 344.4954586029053 seconds.
- Every selected MMRI solution satisfies the recorded no-harm check.
- Independent weighted-`lstsq` readback covers all 400 selections; maximum
  relative-improvement disagreement is `7.87405696200949e-11`.
- The recorded environment is CPython 3.12.13, NumPy 2.5.1, pandas 2.3.3,
  and folktables 0.0.12 on local CPU.

## Reproduce

The source archive and ACS data are not bundled by the paper. The source gate
therefore downloads the pinned arXiv e-print and verifies its hash before
checking the TeX anchors.

```bash
python -m venv .venv
.venv/bin/pip install -r repro/requirements.txt

SOURCE_DIR=$(mktemp -d)
curl -L --fail https://export.arxiv.org/e-print/2602.04155v2 \
  -o "$SOURCE_DIR/source.tar"
mkdir "$SOURCE_DIR/tex"
tar -xf "$SOURCE_DIR/source.tar" -C "$SOURCE_DIR/tex"

SOURCE_ARCHIVE="$SOURCE_DIR/source.tar" \
SOURCE_TEX_DIR="$SOURCE_DIR/tex" \
  .venv/bin/python repro/src/verify_source_contract.py
.venv/bin/python repro/src/verify_theory.py
.venv/bin/python -m unittest repro.tests.test_theory -v

# The following downloads the 2018 ACS data and is the expensive full run.
.venv/bin/python repro/src/run_acs_protocol.py
.venv/bin/python repro/src/verify_acs_readback.py
.venv/bin/python repro/src/run_publication_gate.py
```

The checked-in CSVs and JSON manifests preserve the recorded full run. A
fresh ACS run may differ in elapsed time or package/cache details; exact
author-side parity cannot be assessed because the paper releases neither its
implementation nor a data snapshot/package lock.

## Repository contents

- `repro/src/verify_source_contract.py` — source hash and anchor gate.
- `repro/src/verify_theory.py` — finite mechanism certificates and controls.
- `repro/src/run_acs_protocol.py` — literal 50-state frontier sweep.
- `repro/src/verify_acs_readback.py` — independent direct-residual readback.
- `repro/src/run_publication_gate.py` — fail-closed aggregate gate.
- `repro/tests/test_theory.py` — five deterministic unit tests.
- `docs/CLAIM_MAP.md` — source anchors, statuses, and scope boundaries.
- `docs/SOURCE_AUDIT.md` — source availability and clean-room audit.
- `outputs/` — recorded CSVs, manifests, verdicts, and provenance.
- `.trackio/logbook/` — rendered experiment logbook and recorded gate pages.
- `SOURCE_MANIFEST.md`, `STATUS.md`, `AUDIT_REPORT.md`, and
  `BRANCH_AUDIT.md` — collection-level audit metadata.

## Branch map

| Branch | Purpose |
| --- | --- |
| `main` | Canonical README, scoped gate, claim map, and default publication surface |
| `baseline/initial-clean-room` | Historical initial implementation before the complete gate |
| `release/full-protocol-gate` | Full theory/ACS/readback evidence package and finalized audit |

Historical `master` is retained only as migration provenance while the
repository is normalized; it is not part of the final public branch policy.

## Citation

```bibtex
@article{han2026maximin,
  title   = {Maximin Relative Improvement: Fair Learning as a Bargaining Problem},
  author  = {Han, Jiwoo and Banerjee, Moulinath and Sun, Yuekai},
  journal = {arXiv preprint arXiv:2602.04155},
  year    = {2026},
  note    = {Accepted at ICML 2026}
}
```

## Thank you

Thank you to Jiwoo Han, Moulinath Banerjee, and Yuekai Sun for presenting the
relative-improvement framework, its bargaining interpretation, and the ACS
protocol clearly enough for an independent clean-room audit. This repository
is an unofficial reproduction and does not imply author review or
endorsement.

## Attribution

The repository owner and approved migration attribution are
`MachineLearning-Nerd`.
