# Audit report

## Executive assessment

This repository is a trustworthy, scope-labeled evidence package for the six
anchored claims in *Maximin Relative Improvement*. The recorded source gate,
finite certificates, full written-protocol ACS run, independent readback, and
five deterministic unit tests pass. The defensible collection status is
`VERIFIED_SCOPED`; it is not an unrestricted assertion that the paper's
universal theorems have been numerically proved.

## Paper/repository association

The repository is associated with *Maximin Relative Improvement: Fair
Learning as a Bargaining Problem*, arXiv `2602.04155v2`, by Jiwoo Han,
Moulinath Banerjee, and Yuekai Sun. `9KOJdlFH82` is the competition/reproduction
identifier recorded by the repository.

## Claim production audit

| Claim | Producer | Evidence | Interpretation |
| --- | --- | --- | --- |
| C1 definition | `verify_theory.py::definition_and_no_harm` | Exact ratio check | Finite identity check |
| C2 no harm | `definition_and_no_harm` and `run_acs_protocol.py::fit_frontier` | Baseline-feasible synthetic cell plus 400 ACS MMRI selections | Empirical support under the implemented protocol; theorem proof remains source-level |
| C3 two-group axioms | `verify_theory.py::two_group_axioms` | 1,001-point frontier and scale/symmetry/monotonicity controls | Finite mechanism certificate |
| C4 multi-group axioms | `verify_theory.py::multi_group_leximin` | Three-group leximin tie-break and invariance checks | Finite mechanism certificate |
| C5 rate | `verify_theory.py::finite_sample_rate` | 5,000 trials at `n=100,400,1600,6400`; wrong `O(1/n)` control rejected | Conditional support for the stated concentration mechanism |
| C6 table | `verify_theory.py::table_one` | Literal comparison of PO/SI/IM symbols | Table audit, not independent literature verification |

## Controls and limitations

- The source archive contains no released executable or tabular artifact.
- The ACS run uses the public 2018 data route described by the paper, but
  exact package/cache and author-output parity is unavailable.
- The finite theory functions intentionally include destructive controls,
  including a missing-baseline control and an incorrect `O(1/n)` rate.
- Five local unit tests cover the finite certificate and analytic SSE paths.
- No external ICML judge score is claimed by this repository.

## Gate interpretation

`PUBLICATION_GATE_PASS` means that the declared evidence package is present,
source-pinned, internally consistent, and passes its finite/empirical checks.
It does not mean that a script has replaced the paper's proofs. See
`publication_gate.json` for the machine-readable scope and branch policy.
