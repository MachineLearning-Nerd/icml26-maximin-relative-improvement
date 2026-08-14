# Source audit

## Pinned source

- URL: https://arxiv.org/abs/2602.04155
- Version: `2602.04155v2`, revised 16 June 2026
- SHA-256: `bbed4ff1c1adea761d5d64f0450ceb45515463d030e312c93c1ae0cff30a7376`
- Source gate: `repro/src/verify_source_contract.py`

The hash was independently rechecked on 2026-08-14 by downloading the arXiv
e-print from `https://export.arxiv.org/e-print/2602.04155v2`.

## Anchors checked

The source contract checks the definition, no-harm theorem and proof,
two-group and multi-group propositions, rate theorem and proof, Table 1, and
the ACS experiment section. The recorded source contract contains all nine
anchors and no executable or tabular artifacts in the submitted source
archive.

## Availability boundary

The paper specifies the ACS public-data protocol but does not release the
author implementation, a data snapshot, a package lock, or all numerical
solver/cache details. This repository consequently distinguishes:

- source-pinned theorem/anchor checks;
- finite clean-room mechanism certificates;
- the literal written ACS protocol; and
- an independent numerical readback.

None of these categories is presented as a replacement for the paper's
universal proofs or as byte-for-byte recovery of unavailable author outputs.
