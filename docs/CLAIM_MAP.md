# Claim map

All six anchored claims are source-pinned to arXiv `2602.04155v2` (archive
SHA-256 `bbed4ff1c1adea761d5d64f0450ceb45515463d030e312c93c1ae0cff30a7376`).

| Claim | Primary-source anchor | Clean-room evidence | Scope boundary |
|---|---|---|---|
| C1 definition | Eq. (1), Sec. 2 | Direct numerator/denominator certificate | Finite arithmetic check; definition is exact. |
| C2 no harm | Thm. 4.1 + appendix proof | Feasible-baseline certificate; 400 full ACS selected models | Universal theorem remains the source proof; empirical check is a full protocol instance. |
| C3 two groups | Prop. 4.2 | Compact 1,001-point frontier: equal RI, PO, SI, symmetry, IM cell | Finite mechanism test, not an independent proof of the imported KS theorem. |
| C4 more groups | Prop. 4.4 | Three-group leximin tie-break, PO, SI, permutation cell | Finite mechanism test, not an independent proof of the imported bargaining theorem. |
| C5 rate | Thm. 5.4 + appendix proof | 5,000-trial bounded finite-class Hoeffding audit across n=100..6,400; incorrect O(1/n) control rejected | The source theorem is conditional on its concentration/gap assumptions; no finite experiment proves it universally. |
| C6 table | Table 1 | Literal PO/SI/IM symbol audit | Checks the table's stated comparison, not the cited literature independently. |

## Full ACS protocol

The separate empirical reproduction uses the literal source scale: 2018 ACS
one-year person microdata, 50 states, two partitions, four source feature sets,
and 10,001 equally spaced weights: **400 configurations / 4,000,400 fitted
frontier models**. The completed run took 344.50 seconds on local CPU and
reported no-harm for all 400 MMRI selections.

`verify_acs_readback.py` independently reconstructs every selected model using
weighted `lstsq` and direct row-level residuals. Its maximum relative-
improvement disagreement from the Gram-matrix sweep is `7.87405696200949e-11`;
all 400 direct refits also meet no harm.

The source's missing package/data revision and code mean these results are a
faithful clean-room execution of the written protocol, not byte-for-byte
replication of unavailable author outputs. The source's illustrative numerical
gap ratios are therefore reported only as approximate qualitative comparators.
