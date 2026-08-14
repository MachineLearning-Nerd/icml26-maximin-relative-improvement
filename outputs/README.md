# Output provenance

- `publication_gate.json` is the generated aggregate result from
  `repro/src/run_publication_gate.py`.
- `source_contract.json` records the pinned arXiv hash, nine anchors, and the
  absence of released executable/tabular source artifacts.
- `theory_verdict.json` records the finite mechanism certificates and negative
  controls.
- `acs_protocol_results.csv` and its manifest record the literal full ACS
  protocol.
- `acs_readback_verdict.json` records the independent direct-residual check of
  all 400 selected models.
- `ca_full_10001.*` and `diagnostic_ca_31.*` are smaller diagnostic runs.

These files are evidence artifacts, not universal proof certificates. Interpret
each result together with the scope and limitations in the root README and
`AUDIT_REPORT.md`.
