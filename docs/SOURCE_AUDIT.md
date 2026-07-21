# Source audit — 2026-07-21

Source: arXiv `2602.04155v2` e-print, SHA-256
`bbed4ff1c1adea761d5d64f0450ceb45515463d030e312c93c1ae0cff30a7376`.

The archive has `draft.tex`, `appendix.tex`, bibliographies/style files, and
PDF figures only: no Python/R/notebook source, result tables, data snapshot, or
seed/configuration files.

The main source directly states every anchored claim:

1. Eq. (1), `draft.tex:212-224`, defines relative improvement.
2. Theorem 4.1, `draft.tex:435-449`, states no harm for `f0 in F`; its proof is
   `appendix.tex:297-306`.
3. Proposition 4.2, `draft.tex:458-487`, states the two-group KS axioms; proof
   anchor `appendix.tex:308-322`.
4. Proposition 4.4, `draft.tex:573-595`, states the leximin multi-group
   extension; proof starts `appendix.tex:324`.
5. Theorem 5.4, `draft.tex:717-735`, gives the concentration-dependent rate;
   proof starts `appendix.tex:639`.
6. Table 1, `draft.tex:507-570`, gives the compared axiom rows.

For the empirical illustration, `appendix.tex:968-1015` fixes 2018 ACS
public-use microdata through `folktables`, the employment filters, features,
group mappings, intercept linear regression, constant-mean baseline,
group-wise oracles, and 10,001 equally spaced weights. It does not fix a
Folktables/Census revision, package versions, cache bytes, numerical solver
details for singular designs, or seeds (the described linear sweep is
deterministic). The clean-room run must disclose these implementation choices
and cannot claim byte-for-byte parity with unshared source outputs.
