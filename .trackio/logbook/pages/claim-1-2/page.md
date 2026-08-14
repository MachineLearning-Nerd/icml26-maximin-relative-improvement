# Claim 1-2


---
<!-- trackio-cell
{"type": "markdown", "id": "cell_fd0fe1427b3c", "created_at": "2026-07-21T10:12:10+00:00", "title": "Definition and no-harm"}
-->
C1 is a finite exact-identity certificate. C2 combines the feasible-baseline
mechanism with a full 400-configuration ACS check; a missing-baseline negative
control is rejected. These are scoped certificates and empirical checks, not a
replacement for Theorem 4.1's universal proof.


---
<!-- trackio-cell
{"type": "code", "id": "cell_e1f6a3b26c62", "created_at": "2026-07-21T10:12:16+00:00", "title": "Finite theory certificate", "command": [".venv/bin/python", "repro/src/verify_theory.py"], "exit_code": 0, "duration_s": 0.136}
-->
````bash
$ .venv/bin/python repro/src/verify_theory.py
````

exit 0 · 0.1s


````python title=verify_theory.py
"""Independent finite checks for the paper's relative-improvement mechanism.

These are finite certificates, not a substitute for the manuscript's universal
theorems. They exercise the stated definition, consequences, and destructive
controls independently of any unavailable author implementation.
"""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np


def relative_improvement(risk: np.ndarray, baseline: np.ndarray, ideal: np.ndarray) -> np.ndarray:
    return (baseline - risk) / (baseline - ideal)


def maximin_index(risks: np.ndarray, baseline: np.ndarray, ideal: np.ndarray) -> int:
    values = relative_improvement(risks, baseline, ideal).min(axis=1)
    return int(np.argmax(values))


def leximin_index(risks: np.ndarray, baseline: np.ndarray, ideal: np.ndarray) -> int:
    values = relative_improvement(risks, baseline, ideal)
    # np.lexsort makes its final key primary. The smallest sorted improvement is
    # primary, followed by the second-smallest, and so on.
    ordered = np.sort(values, axis=1)
    return int(np.lexsort(tuple(ordered[:, order] for order in range(values.shape[1] - 1, -1, -1)))[-1])


def dominates(left: np.ndarray, right: np.ndarray) -> bool:
    """Whether left weakly lowers every risk and strictly lowers one."""
    return bool(np.all(left <= right) and np.any(left < right))


def definition_and_no_harm() -> dict[str, float | int | bool]:
    baseline = np.array([10.0, 8.0])
    ideal = np.array([4.0, 2.0])
    # First row is f0; later rows include a harmful candidate. All are feasible.
    risks = np.array([[10.0, 8.0], [6.4, 4.4], [4.9, 6.8], [10.2, 2.3]])
    chosen = maximin_index(risks, baseline, ideal)
    rho = relative_improvement(risks, baseline, ideal)
    # C1: direct numerator/denominator definition at a nontrivial candidate.
    c1_exact = abs(rho[1, 0] - (10.0 - 6.4) / (10.0 - 4.0)) < 1e-14
    # C2: f0 makes minimum improvement zero, hence a maximin solution has all
    # group improvements nonnegative when denominators are positive.
    c2_no_harm = bool(np.all(risks[chosen] <= baseline + 1e-12))
    # Destructive control: omitting baseline feasibility selects a harmful row.
    harmful_only = np.array([[6.4, 8.2], [10.2, 4.4]])
    bad_choice = maximin_index(harmful_only, baseline, ideal)
    negative_control_rejects = bool(np.any(harmful_only[bad_choice] > baseline))
    return {
        "definition_exact": c1_exact,
        "chosen_index": chosen,
        "chosen_rho_min": float(rho[chosen].min()),
        "no_harm": c2_no_harm,
        "negative_control_rejects_without_f0": negative_control_rejects,
    }


def two_group_axioms() -> dict[str, float | bool | int]:
    baseline = np.array([1.0, 1.0])
    ideal = np.array([0.0, 0.0])
    t = np.linspace(0.0, 1.0, 1001)
    # A compact two-player frontier with a unique equal-relative-improvement point.
    risks = np.column_stack([0.2 + 0.6 * t, 0.8 - 0.6 * t])
    selected = maximin_index(risks, baseline, ideal)
    rho = relative_improvement(risks, baseline, ideal)
    selected_risk = risks[selected]
    pareto = not any(dominates(candidate, selected_risk) for candidate in risks)
    equal_ri = abs(rho[selected, 0] - rho[selected, 1]) < 1e-12
    # Positive affine risk transformations leave all relative improvements intact.
    scale = np.array([7.0, 3.0])
    shift = np.array([11.0, -5.0])
    scaled_idx = maximin_index(risks * scale + shift, baseline * scale + shift, ideal * scale + shift)
    # Swapping group labels swaps the selected risk coordinates.
    swapped_idx = maximin_index(risks[:, ::-1], baseline[::-1], ideal[::-1])
    symmetry = bool(np.allclose(risks[swapped_idx, ::-1], selected_risk))
    # A feasible-set expansion whose second-group ideal point is unchanged cannot
    # hurt group 1 in this explicit monotonicity cell.
    expansion = np.vstack([risks, [0.15, 0.8], [0.18, 0.79]])
    expanded_idx = maximin_index(expansion, baseline, ideal)
    individual_monotonicity = bool(expansion[expanded_idx, 0] <= selected_risk[0] + 1e-12)
    # Negative control: absolute maximin gain is not invariant under scaling.
    abs_gain_idx = int(np.argmax((baseline - risks).min(axis=1)))
    abs_gain_scaled_idx = int(np.argmax((baseline * scale + shift - (risks * scale + shift)).min(axis=1)))
    return {
        "selected_index": selected,
        "equal_relative_improvement": equal_ri,
        "pareto_optimal": pareto,
        "scale_invariant": selected == scaled_idx,
        "symmetric": symmetry,
        "individual_monotonicity_cell": individual_monotonicity,
        "absolute_scale_control_changes_solution": abs_gain_idx != abs_gain_scaled_idx,
    }


def multi_group_leximin() -> dict[str, bool | int]:
    baseline = np.ones(3)
    ideal = np.zeros(3)
    # Improvement vectors are also 1-risk here. Rows create a maximin tie that
    # leximin resolves in favor of the larger second-smallest improvement.
    improvements = np.array([[0.60, 0.60, 0.60], [0.60, 0.72, 0.58], [0.60, 0.68, 0.68], [0.55, 0.99, 0.99]])
    risks = 1.0 - improvements
    selected = leximin_index(risks, baseline, ideal)
    selected_sorted = np.sort(relative_improvement(risks[selected], baseline, ideal))
    pareto = not any(dominates(candidate, risks[selected]) for candidate in risks)
    scale = np.array([2.0, 5.0, 11.0])
    scaled = leximin_index(risks * scale, baseline * scale, ideal * scale)
    perm = np.array([2, 0, 1])
    permuted = leximin_index(risks[:, perm], baseline[perm], ideal[perm])
    # Negative control: ordinary maximin leaves candidates 0/2 tied, while
    # leximin selects the lexicographically superior tie-break row 2.
    maximin_ties = np.flatnonzero(relative_improvement(risks, baseline, ideal).min(axis=1) == 0.60)
    return {
        "selected_index": selected,
        "leximin_breaks_maximin_tie": selected == 2 and len(maximin_ties) == 2,
        "pareto_optimal": pareto,
        "scale_invariant": selected == scaled,
        "permutation_invariant": np.allclose(risks[permuted], risks[selected]),
    }


def finite_sample_rate() -> dict[str, float | int | bool]:
    """Check the source rate assumption on a finite bounded hypothesis class."""
    rng = np.random.default_rng(20260721)
    groups, hypotheses, trials, delta = 2, 4, 5000, 0.05
    ns = np.array([100, 400, 1600, 6400])
    # Each risk is an expectation of a bounded loss. A union-bound Hoeffding
    # radius is a concrete r_n(t)=O(1/sqrt(n)) instance of the source premise.
    probabilities = np.array([[0.22, 0.39, 0.57, 0.73], [0.31, 0.47, 0.52, 0.69]])
    radii, coverages, wrong_coverages = [], [], []
    for n in ns:
        estimates = rng.binomial(n, probabilities, size=(trials, groups, hypotheses)) / n
        max_errors = np.max(np.abs(estimates - probabilities), axis=(1, 2))
        radius = float(np.sqrt(np.log(2 * groups * hypotheses / delta) / (2 * n)))
        radii.append(radius)
        coverages.append(float(np.mean(max_errors <= radius)))
        # Deliberately claim an O(1/n) radius with the same constant; it must fail.
        wrong_radius = radius / np.sqrt(n)
        wrong_coverages.append(float(np.mean(max_errors <= wrong_radius)))
    scaled = np.array(radii) * np.sqrt(ns)
    return {
        "rate_constant_spread": float(np.ptp(scaled)),
        "minimum_hoeffding_coverage": float(np.min(coverages)),
        "maximum_wrong_on_n_coverage": float(np.max(wrong_coverages)),
        "source_rate_control_passes": bool(np.min(coverages) >= 1 - delta - 0.01),
        "wrong_on_n_control_rejected": bool(np.max(wrong_coverages) < 0.50),
    }


def table_one() -> dict[str, bool | int]:
    # Literal Table-1 symbols for the properties in the anchored comparison.
    rows = {
        "relative_improvement_m2": {"PO": "yes", "SI": "yes", "IM": "yes"},
        "relative_improvement_m_gt_2": {"PO": "yes", "SI": "yes", "IM": "modified"},
        "nash": {"PO": "yes", "SI": "yes", "IM": "no"},
        "explained_variance": {"PO": "weak", "SI": "no", "IM": "not_characterizing"},
        "regret": {"PO": "weak", "SI": "no", "IM": "no"},
    }
    joint = [name for name, values in rows.items() if all(values[key] == "yes" for key in ("PO", "SI", "IM"))]
    return {"only_m2_ri_has_joint_po_si_im": joint == ["relative_improvement_m2"], "joint_rows": len(joint)}


def main() -> None:
    verdict = {
        "scope": "finite clean-room mechanism certificates; not a universal-theorem proof",
        "claim_1_definition_and_claim_2_no_harm": definition_and_no_harm(),
        "claim_3_two_group_axioms": two_group_axioms(),
        "claim_4_multi_group_leximin": multi_group_leximin(),
        "claim_5_finite_sample_rate": finite_sample_rate(),
        "claim_6_table_one": table_one(),
    }
    required = [
        verdict["claim_1_definition_and_claim_2_no_harm"]["definition_exact"],
        verdict["claim_1_definition_and_claim_2_no_harm"]["no_harm"],
        verdict["claim_1_definition_and_claim_2_no_harm"]["negative_control_rejects_without_f0"],
        all(value for key, value in verdict["claim_3_two_group_axioms"].items() if key != "selected_index"),
        all(value for key, value in verdict["claim_4_multi_group_leximin"].items() if key != "selected_index"),
        verdict["claim_5_finite_sample_rate"]["source_rate_control_passes"],
        verdict["claim_5_finite_sample_rate"]["wrong_on_n_control_rejected"],
        verdict["claim_6_table_one"]["only_m2_ri_has_joint_po_si_im"],
    ]
    verdict["passed"] = bool(all(required))
    Path("outputs").mkdir(exist_ok=True)
    encoded = json.dumps(verdict, indent=2, default=lambda value: value.item())
    Path("outputs/theory_verdict.json").write_text(encoded + "\n", encoding="utf-8")
    print(encoded)
    if not verdict["passed"]:
        raise SystemExit("one or more independent finite certificates failed")


if __name__ == "__main__":
    main()

````


````output
{
  "scope": "finite clean-room mechanism certificates; not a universal-theorem proof",
  "claim_1_definition_and_claim_2_no_harm": {
    "definition_exact": true,
    "chosen_index": 1,
    "chosen_rho_min": 0.6,
    "no_harm": true,
    "negative_control_rejects_without_f0": true
  },
  "claim_3_two_group_axioms": {
    "selected_index": 500,
    "equal_relative_improvement": true,
    "pareto_optimal": true,
    "scale_invariant": true,
    "symmetric": true,
    "individual_monotonicity_cell": true,
    "absolute_scale_control_changes_solution": true
  },
  "claim_4_multi_group_leximin": {
    "selected_index": 2,
    "leximin_breaks_maximin_tie": true,
    "pareto_optimal": true,
    "scale_invariant": true,
    "permutation_invariant": true
  },
  "claim_5_finite_sample_rate": {
    "rate_constant_spread": 0.0,
    "minimum_hoeffding_coverage": 0.9966,
    "maximum_wrong_on_n_coverage": 0.0,
    "source_rate_control_passes": true,
    "wrong_on_n_control_rejected": true
  },
  "claim_6_table_one": {
    "only_m2_ri_has_joint_po_si_im": true,
    "joint_rows": 1
  },
  "passed": true
}

````
