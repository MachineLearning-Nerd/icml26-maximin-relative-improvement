"""Independent direct-residual readback for every full ACS MMRI result row."""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd

from run_acs_protocol import FEATURE_SETS, STATES, source_data


def verify_row(frame: pd.DataFrame, row: pd.Series) -> float:
    features = tuple(row.features.split("+"))
    assert features in FEATURE_SETS
    x = np.column_stack([np.ones(len(frame)), frame.loc[:, list(features)].to_numpy(dtype=float)])
    y, group = frame.y.to_numpy(dtype=float), frame[row.partition].to_numpy(dtype=np.int8)
    x0, x1, y0, y1 = x[group == 0], x[group == 1], y[group == 0], y[group == 1]
    n0, n1, lam = len(y0), len(y1), float(row.mmri_lambda)
    # This weighted least-squares construction is independent of the frontier
    # script's Gram-matrix/pseudoinverse path.
    design = np.vstack([np.sqrt((1 - lam) / n0) * x0, np.sqrt(lam / n1) * x1])
    target = np.concatenate([np.sqrt((1 - lam) / n0) * y0, np.sqrt(lam / n1) * y1])
    beta = np.linalg.lstsq(design, target, rcond=None)[0]
    baseline_value = y.mean()
    baseline = np.array([np.mean((y0 - baseline_value) ** 2), np.mean((y1 - baseline_value) ** 2)])
    oracle0 = np.linalg.lstsq(x0, y0, rcond=None)[0]
    oracle1 = np.linalg.lstsq(x1, y1, rcond=None)[0]
    oracle = np.array([np.mean((y0 - x0 @ oracle0) ** 2), np.mean((y1 - x1 @ oracle1) ** 2)])
    risk = np.array([np.mean((y0 - x0 @ beta) ** 2), np.mean((y1 - x1 @ beta) ** 2)])
    rho = (baseline - risk) / (baseline - oracle)
    if not np.all(risk <= baseline + 1e-10):
        raise AssertionError(f"no-harm failed for {row.state}/{row.partition}/{row.features}: {risk - baseline}")
    recorded = np.array([row.mmri_rho0, row.mmri_rho1])
    return float(np.max(np.abs(rho - recorded)))


def main() -> None:
    results = pd.read_csv("outputs/acs_protocol_results.csv")
    required = len(STATES) * 2 * len(FEATURE_SETS)
    if len(results) != required or results.weight_count.nunique() != 1 or int(results.weight_count.iloc[0]) != 10_001:
        raise SystemExit(f"not a literal complete protocol: {len(results)} rows")
    errors = []
    root = Path("outputs/acs_raw")
    for state in STATES:
        frame = source_data(state, root)
        for _, row in results.loc[results.state == state].iterrows():
            errors.append(verify_row(frame, row))
    verdict = {
        "configuration_count": len(errors),
        "max_direct_refit_rho_error": max(errors),
        "all_mmri_rows_no_harm": True,
        "passed": len(errors) == required and max(errors) < 1e-8,
    }
    Path("outputs/acs_readback_verdict.json").write_text(json.dumps(verdict, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(verdict, indent=2))
    if not verdict["passed"]:
        raise SystemExit("ACS readback gate failed")


if __name__ == "__main__":
    main()
