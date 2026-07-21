# Negative controls


---
<!-- trackio-cell
{"type": "markdown", "id": "cell_b14d3f9ac6e4", "created_at": "2026-07-21T10:12:14+00:00", "title": "Fail-closed controls"}
-->
The certificate rejects baseline removal, absolute-scale substitution, unresolved maximin tie, and a falsely fast O(1/n) concentration rate. The publication gate rejects a nonliteral ACS scope, missing evidence, or failed direct readback.


---
<!-- trackio-cell
{"type": "code", "id": "cell_c555c6644e2e", "created_at": "2026-07-21T10:12:37+00:00", "title": "Five unit tests", "command": [".venv/bin/python", "-m", "unittest", "repro.tests.test_theory", "-v"], "exit_code": 0, "duration_s": 0.15}
-->
````bash
$ .venv/bin/python -m unittest repro.tests.test_theory -v
````

exit 0 · 0.1s


````output
test_analytic_mean_sse_matches_direct_residuals (repro.tests.test_theory.TheoryCertificateTests.test_analytic_mean_sse_matches_direct_residuals) ... ok
test_definition_and_no_harm_with_control (repro.tests.test_theory.TheoryCertificateTests.test_definition_and_no_harm_with_control) ... ok
test_leximin_refines_tie (repro.tests.test_theory.TheoryCertificateTests.test_leximin_refines_tie) ... ok
test_rate_and_table_controls (repro.tests.test_theory.TheoryCertificateTests.test_rate_and_table_controls) ... ok
test_two_group_axioms_and_absolute_scale_control (repro.tests.test_theory.TheoryCertificateTests.test_two_group_axioms_and_absolute_scale_control) ... ok

----------------------------------------------------------------------
Ran 5 tests in 0.035s

OK

````
