"""Clean-room execution of the paper's stated 2018 ACS linear protocol.

This script deliberately evaluates every requested weight rather than treating
an optimizer's output as a proxy. It is sequential by state to bound RAM. The
source has no code/data snapshot; package/download versions are captured in
the result manifest and result parity is not claimed.
"""

from __future__ import annotations

import argparse
import json
import platform
import sys
import time
from pathlib import Path

import folktables
import numpy as np
import pandas as pd
from folktables import ACSDataSource


STATES = ("AL", "AK", "AZ", "AR", "CA", "CO", "CT", "DE", "FL", "GA", "HI", "ID", "IL", "IN", "IA", "KS", "KY", "LA", "ME", "MD", "MA", "MI", "MN", "MS", "MO", "MT", "NE", "NV", "NH", "NJ", "NM", "NY", "NC", "ND", "OH", "OK", "OR", "PA", "RI", "SC", "SD", "TN", "TX", "UT", "VT", "VA", "WA", "WV", "WI", "WY")
FEATURE_SETS = (("AGEP",), ("SCHL",), ("MARC",), ("RELPC",))


def source_data(state: str, root: Path) -> pd.DataFrame:
    source = ACSDataSource(survey_year="2018", horizon="1-Year", survey="person", root_dir=str(root))
    frame = source.get_data(states=[state], download=True)
    required = ["PINCP", "ESR", "WKHP", "WKW", "AGEP", "SCHL", "MAR", "RELP", "SEX", "RAC1P"]
    missing = sorted(set(required) - set(frame.columns))
    if missing:
        raise RuntimeError(f"{state}: missing ACS fields {missing}")
    frame = frame.loc[(frame.ESR == 1) & (frame.WKHP >= 35) & (frame.WKW == 1), required].copy()
    frame = frame.loc[frame.PINCP > 0].copy()  # needed for the stated log target
    frame["y"] = np.log(frame.PINCP.to_numpy(dtype=float))
    frame["MARC"] = (frame.MAR == 1).astype(np.int8)
    frame["RELPC"] = (frame.RELP == 0).astype(np.int8)
    frame["sex"] = (frame.SEX == 1).astype(np.int8)  # male / female
    frame["race"] = (frame.RAC1P == 1).astype(np.int8)  # white / non-white
    return frame


def fit_frontier(frame: pd.DataFrame, partition: str, features: tuple[str, ...], weights: np.ndarray) -> dict[str, float | int | str]:
    group = frame[partition].to_numpy(dtype=np.int8)
    x = frame.loc[:, list(features)].to_numpy(dtype=float)
    x = np.column_stack([np.ones(len(x)), x])
    y = frame.y.to_numpy(dtype=float)
    idx0, idx1 = group == 0, group == 1
    if not idx0.any() or not idx1.any():
        raise RuntimeError(f"empty group in {partition}/{features}")
    x0, x1, y0, y1 = x[idx0], x[idx1], y[idx0], y[idx1]
    n0, n1 = len(y0), len(y1)
    gram0, gram1 = x0.T @ x0 / n0, x1.T @ x1 / n1
    rhs0, rhs1 = x0.T @ y0 / n0, x1.T @ y1 / n1
    y20, y21 = float(np.mean(y0**2)), float(np.mean(y1**2))
    baseline_value = float(y.mean())
    baseline0, baseline1 = float(np.mean((y0 - baseline_value) ** 2)), float(np.mean((y1 - baseline_value) ** 2))
    oracle_beta0, oracle_beta1 = np.linalg.pinv(gram0) @ rhs0, np.linalg.pinv(gram1) @ rhs1
    oracle0 = float(y20 - 2 * oracle_beta0 @ rhs0 + oracle_beta0 @ gram0 @ oracle_beta0)
    oracle1 = float(y21 - 2 * oracle_beta1 @ rhs1 + oracle_beta1 @ gram1 @ oracle_beta1)
    # Analytic mean-SSE evaluation is exactly equivalent to forming y-X beta for
    # every row, but keeps the literal 10,001-point sweep CPU-feasible.
    matrices = (1.0 - weights)[:, None, None] * gram0 + weights[:, None, None] * gram1
    vectors = (1.0 - weights)[:, None] * rhs0 + weights[:, None] * rhs1
    betas = np.einsum("wij,wj->wi", np.linalg.pinv(matrices), vectors)
    risks = np.column_stack([
        y20 - 2 * betas @ rhs0 + np.einsum("wi,ij,wj->w", betas, gram0, betas),
        y21 - 2 * betas @ rhs1 + np.einsum("wi,ij,wj->w", betas, gram1, betas),
    ])
    baseline = np.array([baseline0, baseline1])
    oracle = np.array([oracle0, oracle1])
    gaps = baseline - oracle
    if np.any(gaps <= 0):
        raise RuntimeError(f"nonpositive oracle improvement for {partition}/{features}: {gaps}")
    rho = (baseline - risks) / gaps
    mmri = int(np.argmax(rho.min(axis=1)))
    mmr = int(np.argmin((risks - oracle).max(axis=1)))
    mmv = int(np.argmax((baseline - risks).min(axis=1)))
    gdro = int(np.argmin(risks.max(axis=1)))
    ermg = n1 / (n0 + n1)
    ermi = int(np.argmin(np.abs(weights - ermg)))
    return {
        "partition": partition,
        "features": "+".join(features),
        "n_total": int(n0 + n1), "n_group0": int(n0), "n_group1": int(n1),
        "baseline_group0": baseline0, "baseline_group1": baseline1,
        "oracle_group0": oracle0, "oracle_group1": oracle1,
        "gap_ratio_group0_over_group1": float(gaps[0] / gaps[1]),
        "mmri_lambda": float(weights[mmri]), "mmri_rho0": float(rho[mmri, 0]), "mmri_rho1": float(rho[mmri, 1]),
        "mmri_min_rho": float(rho[mmri].min()), "mmri_no_harm": bool(np.all(risks[mmri] <= baseline + 1e-12)),
        "mmr_lambda": float(weights[mmr]), "mmr_rho0": float(rho[mmr, 0]), "mmr_rho1": float(rho[mmr, 1]),
        "mmv_lambda": float(weights[mmv]), "gdro_lambda": float(weights[gdro]), "erm_lambda": float(weights[ermi]),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--states", nargs="+", choices=STATES, default=list(STATES))
    parser.add_argument("--weights", type=int, default=10_001)
    parser.add_argument("--data-root", default="outputs/acs_raw")
    parser.add_argument("--output", default="outputs/acs_protocol_results.csv")
    args = parser.parse_args()
    if args.weights != 10_001:
        print("WARNING: nonliteral weight count; diagnostic only", file=sys.stderr)
    root, output = Path(args.data_root), Path(args.output)
    root.mkdir(parents=True, exist_ok=True)
    weights = np.linspace(0.0, 1.0, args.weights)
    rows, started = [], time.time()
    for number, state in enumerate(args.states, start=1):
        frame = source_data(state, root)
        for partition in ("sex", "race"):
            for features in FEATURE_SETS:
                row = fit_frontier(frame, partition, features, weights)
                row["state"] = state
                row["weight_count"] = args.weights
                rows.append(row)
        print(f"[{number}/{len(args.states)}] {state}: {len(frame)} retained rows; {len(rows)} configurations", flush=True)
    result = pd.DataFrame(rows).sort_values(["state", "partition", "features"])
    output.parent.mkdir(parents=True, exist_ok=True)
    result.to_csv(output, index=False)
    manifest = {
        "scope": "literal full protocol only when states=50 and weights=10001",
        "states": args.states, "state_count": len(args.states), "weight_count": args.weights,
        "configuration_count": int(len(result)), "elapsed_seconds": time.time() - started,
        "python": sys.version, "platform": platform.platform(), "numpy": np.__version__,
        "pandas": pd.__version__, "folktables": getattr(folktables, "__version__", "unknown"),
        "output": str(output), "all_mmri_no_harm": bool(result.mmri_no_harm.all()),
    }
    output.with_suffix(".manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(manifest, indent=2))


if __name__ == "__main__":
    main()
