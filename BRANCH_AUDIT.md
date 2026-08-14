# Branch audit

## Target policy

- Default branch: `main`
- Public branch count: 3
- Purpose prefixes: `baseline/*` and `release/*`
- Reachable commit identity: `MachineLearning-Nerd`
  <MachineLearning-Nerd@users.noreply.github.com>
- Legacy ref removed: `master`

## Mapping

| Final branch | Historical source | Purpose |
| --- | --- | --- |
| `main` | finalized audit surface | Canonical README, claim map, gate metadata, and default publication surface |
| `baseline/initial-clean-room` | `1da111f` | Initial clean-room theory/ACS implementation before the complete gate |
| `release/full-protocol-gate` | `0259bba` plus the audit commit | Full theory, ACS, readback, unit-test, and publication-gate evidence |

The historical `master` name is retained in this table for provenance only.
The 2026-08-14 migration was verified against the GitHub API and
`git ls-remote`: the remote has exactly the three final branches, default
`main`, no `master` ref, and only `MachineLearning-Nerd` as a reachable author
and committer identity.
