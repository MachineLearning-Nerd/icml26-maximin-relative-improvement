# Maximin Relative Improvement: Fair Learning as a Bargaining Problem

Clean-room, source-pinned reproduction for ICML 2026 OpenReview `9KOJdlFH82`
and arXiv `2602.04155v2`.

The six-claim contract covers the relative-improvement definition, no-harm,
two- and multi-group bargaining axioms, the finite-sample rate, and the
axiomatic comparison table. The paper does not release implementation code or
a data snapshot. Its primary source does specify the public 2018 ACS data
source, filters, features, baseline, objectives, and `10,001`-point weight
sweep. This artifact therefore keeps theory certificates and the empirical ACS
recomputation separate; neither is represented as evidence for the other.

Primary-source pin: arXiv e-print `2602.04155v2`, SHA-256
`bbed4ff1c1adea761d5d64f0450ceb45515463d030e312c93c1ae0cff30a7376`.

## Reproduce

```bash
uv venv --python 3.12
source .venv/bin/activate
python -m pip install -r repro/requirements.txt
python repro/src/verify_source_contract.py
python repro/src/verify_theory.py
python -m unittest repro.tests.test_theory -v
```

The ACS program, when enabled, will run all 50 states, both source partitions,
four feature configurations, and the literal 10,001-point frontier sweep. It
will record source and package versions plus raw per-configuration metrics.

## Outcome

The complete local six-claim gate passes.

- The source pin and nine primary-source anchors pass; no author executable or
  data snapshot was released.
- Finite source-mechanism certificates pass with baseline, absolute-scale,
  leximin-tie, and incorrect-rate destructive controls.
- The literal ACS protocol completed 50 states × 2 partitions × 4 feature sets
  × 10,001 weights: 400 configurations / 4,000,400 frontier models in 344.50
  local CPU seconds. Every selected MMRI model was no-harm.
- An independent direct weighted-least-squares refit of all 400 selected
  points matches the recorded relative improvements within `7.88e-11`.

See [the claim map](docs/CLAIM_MAP.md) for source anchors and the deliberate
scope boundaries. The artifact is ready for GitHub handoff and canonical shared
publication-queue review; it does not publish directly to Hugging Face.
