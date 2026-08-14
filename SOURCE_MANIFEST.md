# Source manifest

## Paper identity

- Title: *Maximin Relative Improvement: Fair Learning as a Bargaining Problem*
- Authors: Jiwoo Han, Moulinath Banerjee, and Yuekai Sun
- Venue: ICML 2026
- Authoritative version: arXiv `2602.04155v2`
- Paper URL: https://arxiv.org/abs/2602.04155
- Competition/reproduction identifier: `9KOJdlFH82`
- Downloaded e-print SHA-256: `bbed4ff1c1adea761d5d64f0450ceb45515463d030e312c93c1ae0cff30a7376`

## Repository identity

- Owner: `MachineLearning-Nerd`
- Original name: `icml26-repro-9KOJdlFH82-maximin-relative-improvement`
- Target name: `icml26-maximin-relative-improvement`
- Intended default branch: `main`

## Evidence sources

- Claim inventory: `docs/CLAIM_MAP.md`
- Source audit: `docs/SOURCE_AUDIT.md`
- Source gate: `repro/src/verify_source_contract.py`
- Finite theory producer: `repro/src/verify_theory.py`
- ACS producer: `repro/src/run_acs_protocol.py`
- ACS readback: `repro/src/verify_acs_readback.py`
- Aggregate gate: `repro/src/run_publication_gate.py`
- Unit tests: `repro/tests/test_theory.py`
- Recorded gate: `outputs/publication_gate.json`
- Recorded ACS results: `outputs/acs_protocol_results.csv`
- Recorded logbook: `.trackio/logbook/`

## Reproducibility command

See the root README for environment setup, the pinned source download, the
finite checks, and the optional full ACS run. Existing CSV/JSON artifacts are
the canonical recorded evidence for this audit.
