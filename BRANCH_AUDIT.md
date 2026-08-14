# Branch audit

## Target policy

- Default branch: `main`
- Public branch count: 3
- Purpose prefixes: `baseline/*` and `release/*`
- Reachable commit identity: `MachineLearning-Nerd`
  <MachineLearning-Nerd@users.noreply.github.com>
- Legacy ref to remove: `master`

## Mapping

| Final branch | Historical source | Purpose |
| --- | --- | --- |
| `main` | finalized audit surface | Canonical README, claim map, gate metadata, and default publication surface |
| `baseline/initial-clean-room` | `1da111f` | Initial clean-room theory/ACS implementation before the complete gate |
| `release/full-protocol-gate` | `0259bba` plus the audit commit | Full theory, ACS, readback, unit-test, and publication-gate evidence |

The historical `master` name is retained in this table for provenance only.
After migration, the remote must have exactly the three final branches, default
`main`, no `master` ref, and only `MachineLearning-Nerd` as a reachable author
and committer identity.
