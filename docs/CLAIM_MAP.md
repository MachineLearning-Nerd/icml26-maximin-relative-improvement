# Claim map

All six claims are pinned to arXiv `2602.04155v2`, whose e-print SHA-256 is
`bbed4ff1c1adea761d5d64f0450ceb45515463d030e312c93c1ae0cff30a7376`.

| Claim | Primary-source anchor | Scoped status | Producer and evidence | Boundary |
| --- | --- | --- | --- | --- |
| C1 definition | Eq. (1), Sec. 2 | `VERIFIED_SCOPED_FINITE_IDENTITY` | `verify_theory.py::definition_and_no_harm` | Exact finite arithmetic identity; not a theorem needing empirical proof |
| C2 no harm | Theorem 4.1 and Appendix B.2 | `VERIFIED_SCOPED_EMPIRICAL` | `definition_and_no_harm` plus `run_acs_protocol.py::fit_frontier` | Universal result remains conditional on baseline feasibility and the written proof |
| C3 two groups | Proposition 4.2 | `VERIFIED_SCOPED_FINITE_CERTIFICATE` | `verify_theory.py::two_group_axioms` | One 1,001-point frontier and explicit transformation/control cells, not an independent proof |
| C4 more than two groups | Proposition 4.4 | `VERIFIED_SCOPED_FINITE_CERTIFICATE` | `verify_theory.py::multi_group_leximin` | One three-group leximin construction, not all feasible risk sets |
| C5 rate | Theorem 5.4 and Appendix B.3 | `VERIFIED_SCOPED_CONDITIONAL` | `verify_theory.py::finite_sample_rate` | Finite bounded-class Hoeffding instance supports the premise/mechanism; it does not prove the universal theorem |
| C6 comparison table | Table 1 | `VERIFIED_SCOPED_LITERAL_AUDIT` | `verify_theory.py::table_one` | Audits the stated symbols; it does not independently re-prove cited literature |

## Full ACS protocol

`run_acs_protocol.py` follows the written experiment: 2018 ACS one-year
person data, all 50 states, sex and race partitions, four feature sets, and a
10,001-point weight sweep. The recorded run contains 400 configurations and
4,000,400 fitted frontier models. `verify_acs_readback.py` independently
reconstructs every selected model with weighted `lstsq`; its maximum recorded
relative-improvement error is `7.87405696200949e-11`.

The source does not release executable code, a data snapshot, package/cache
revision, numerical solver details, or seeds. The result is therefore a
source-faithful clean-room execution of the written protocol, not a claim of
byte-for-byte parity with hidden author outputs.
