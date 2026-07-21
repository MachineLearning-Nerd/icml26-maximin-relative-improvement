import unittest

import numpy as np

from repro.src.verify_theory import (
    definition_and_no_harm,
    finite_sample_rate,
    multi_group_leximin,
    table_one,
    two_group_axioms,
)


class TheoryCertificateTests(unittest.TestCase):
    def test_analytic_mean_sse_matches_direct_residuals(self):
        rng = np.random.default_rng(7)
        x = np.column_stack([np.ones(31), rng.normal(size=(31, 3))])
        y = rng.normal(size=31)
        beta = rng.normal(size=4)
        gram, rhs, y2 = x.T @ x / len(y), x.T @ y / len(y), np.mean(y**2)
        analytic = y2 - 2 * beta @ rhs + beta @ gram @ beta
        direct = np.mean((y - x @ beta) ** 2)
        self.assertAlmostEqual(analytic, direct, places=13)

    def test_definition_and_no_harm_with_control(self):
        result = definition_and_no_harm()
        self.assertTrue(result["definition_exact"])
        self.assertTrue(result["no_harm"])
        self.assertTrue(result["negative_control_rejects_without_f0"])

    def test_two_group_axioms_and_absolute_scale_control(self):
        result = two_group_axioms()
        self.assertTrue(result["equal_relative_improvement"])
        self.assertTrue(result["pareto_optimal"])
        self.assertTrue(result["scale_invariant"])
        self.assertTrue(result["symmetric"])
        self.assertTrue(result["individual_monotonicity_cell"])
        self.assertTrue(result["absolute_scale_control_changes_solution"])

    def test_leximin_refines_tie(self):
        result = multi_group_leximin()
        self.assertTrue(result["leximin_breaks_maximin_tie"])
        self.assertTrue(result["scale_invariant"])
        self.assertTrue(result["permutation_invariant"])

    def test_rate_and_table_controls(self):
        rate = finite_sample_rate()
        self.assertTrue(rate["source_rate_control_passes"])
        self.assertTrue(rate["wrong_on_n_control_rejected"])
        self.assertTrue(table_one()["only_m2_ri_has_joint_po_si_im"])


if __name__ == "__main__":
    unittest.main()
