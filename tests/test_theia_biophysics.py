"""Standalone `-I -P -B -O`-safe unittest suite for `theia-biophysics` (`v0.1.0`).

Tests all 5 biophysics domains, three-model separation (monomial vs. hard-clip vs. canonical
divisive ARCHĒ), finite `N = 11` `point` extent enforcement, Semantic `C14` v3 receipt tamper &
overclaim refusal, and 16-class `B4` dimensional/type/non-finite admission refusals.
Zero bare `assert`s, zero `torch`.
"""
from __future__ import annotations

import copy
from fractions import Fraction
import unittest

import numpy as np
import arche_dynamics as arche
import theia_dynamics as theia
import theia_biophysics as tb
from arche_dynamics.schema import CircuitTerm


class TestTheiaBiophysics(unittest.TestCase):
    def test_version_and_upstream_imports(self) -> None:
        self.assertEqual(tb.__version__, "0.1.4")
        self.assertEqual(arche.__version__, "0.1.6")
        self.assertEqual(theia.__version__, "0.1.6")

    def test_three_model_separation_and_witness(self) -> None:
        # Positive separation witness at g = 3/4, g_l = 1/2, m = 2:
        # hard-clip locks at 1, canonical divisive ARCHE collapses strictly < z
        sep = tb.certify_overlap_persistence_and_model_separation(
            g=Fraction(3, 4), g_l=Fraction(1, 2), m_arche=2, probe_z=Fraction(1, 2)
        )
        self.assertTrue(sep["models_strictly_separate"])
        self.assertEqual(sep["hard_clip_chord"], Fraction(1))
        self.assertTrue(sep["arche_subcritical"])
        self.assertLess(sep["arche_next"], Fraction(1, 2))
        self.assertTrue(sep["theorem_applicability"])
        tb.verify_biophysics_semantic_c14_v3_receipt(sep["semantic_c14_v3"])

        # Counterexample: m = 8 at canonical g = 11/32, g_l = 1/2 is supercritical in ARCHE
        no_sep = tb.certify_overlap_persistence_and_model_separation(
            g=Fraction(11, 32), g_l=Fraction(1, 2), m_arche=8, probe_z=Fraction(3, 4)
        )
        self.assertFalse(no_sep["arche_subcritical"])
        self.assertFalse(no_sep["theorem_applicability"])

    def test_z11_conformer_strictly_point_extent(self) -> None:
        res = tb.certify_conformer_degree8_z11_point_extent()
        self.assertEqual(res["n_sites"], 11)
        self.assertEqual(res["single_conformer_covered"], 154)
        self.assertEqual(res["two_conformer_covered"], 165)
        self.assertEqual(res["mathematical_extent"], "point")
        self.assertEqual(res["semantic_c14_v3"]["mathematical_extent"], "point")
        self.assertTrue(res["theorem_applicability"])
        tb.verify_biophysics_semantic_c14_v3_receipt(res["semantic_c14_v3"])

    def test_tightened_laws_5_and_6_positive_and_counterexamples(self) -> None:
        # Law 5 positive
        l5_ok = tb.certify_thermal_antiprion_filter_tight()
        self.assertTrue(l5_ok["theorem_applicability"])
        self.assertTrue(l5_ok["prion_locked_all"])
        self.assertEqual(l5_ok["melt_tick"], 2)

        # Law 5 counterexample: d_prion = 4 too small -> prion melts instead of locking
        l5_fail = tb.certify_thermal_antiprion_filter_tight(d_prion=4)
        self.assertFalse(l5_fail["prion_locked_all"])
        self.assertFalse(l5_fail["theorem_applicability"])

        # Law 6A saturated positive & counterexample
        l6a_ok = tb.certify_chiral_helicase_threshold_exact(
            G=Fraction(21, 4), w3=Fraction(289, 2000), w_pair=Fraction(9, 50), c=Fraction(21, 100)
        )
        self.assertTrue(l6a_ok["is_saturated"])
        self.assertTrue(l6a_ok["unzipped"])
        self.assertTrue(l6a_ok["theorem_applicability"])

        l6a_fail = tb.certify_chiral_helicase_threshold_exact(
            G=Fraction(6), w3=Fraction(1, 4), w_pair=Fraction(1, 5), c=Fraction(1, 5)
        )
        self.assertFalse(l6a_fail["unzipped"])
        self.assertFalse(l6a_fail["theorem_applicability"])

        # Law 6B unsaturated positive & counterexample
        l6b_ok = tb.certify_chiral_helicase_threshold_exact(
            G=Fraction(2), w3=Fraction(3, 10), w_pair=Fraction(1, 5), c=Fraction(2, 5)
        )
        self.assertFalse(l6b_ok["is_saturated"])
        self.assertTrue(l6b_ok["unzipped"])
        self.assertTrue(l6b_ok["theorem_applicability"])

        l6b_fail = tb.certify_chiral_helicase_threshold_exact(
            G=Fraction(2), w3=Fraction(3, 10), w_pair=Fraction(1, 5), c=Fraction(1, 4)
        )
        self.assertFalse(l6b_fail["unzipped"])
        self.assertFalse(l6b_fail["theorem_applicability"])

    def test_all_5_biophysics_families_demos(self) -> None:
        rep = tb.run_all_biophysics_demos()
        self.assertEqual(rep["demos_executed"], 22)
        self.assertEqual(rep["c14_v3_receipts_verified"], 22)
        self.assertEqual(rep["positive_applicable"], 20)
        self.assertEqual(rep["counterexamples_refuted"], 2)

    def test_b4_admission_and_c14_tamper_and_overclaim_refusals(self) -> None:
        # Reject bool, NaN, Inf, 2D, empty inputs across certifiers
        for bad in (True, False, np.bool_(True), float("nan"), float("inf"), float("-inf"), ""):
            with self.assertRaises(tb.TheiaBiophysicsRefusal):
                tb.exact_dyadic(bad)
        for bad_vec in ([True, False], [float("nan")], [[1, 2]], [], "abc"):
            with self.assertRaises(tb.TheiaBiophysicsRefusal):
                tb.certify_odd_parity_duality_arche(bad_vec)  # type: ignore[arg-type]
        with self.assertRaises(tb.TheiaBiophysicsRefusal):
            tb.certify_thermal_antiprion_filter_tight(d_prion=True)  # type: ignore[arg-type]
        with self.assertRaises(tb.TheiaBiophysicsRefusal):
            tb.compile_hypergraph_to_mass_action_crn([[CircuitTerm(1, 8, (0, 0))]], z=[Fraction(1, 2), Fraction(1, 2)])

        # Exact dyadic 2^-44 preservation (zero .limit_denominator truncation)
        self.assertEqual(tb.exact_dyadic(2.0 ** -44), Fraction(1, 1 << 44))

        # C14 v3 tamper rejection
        r = tb.certify_arche_divisive_prion_m6_vs_m8_filter()["semantic_c14_v3"]
        self.assertTrue(tb.verify_biophysics_semantic_c14_v3_receipt(r))
        bad_r = copy.deepcopy(r)
        bad_r["holds"] = False
        with self.assertRaises(tb.TheiaBiophysicsRefusal):
            tb.verify_biophysics_semantic_c14_v3_receipt(bad_r)

        # Algebraic identity overclaim refusal
        with self.assertRaises(tb.TheiaBiophysicsRefusal):
            tb.build_biophysics_semantic_c14_v3_receipt(
                callable_name="overclaim_test",
                theorem_fqn="TheiaBiophysics.GeneticOriginsReconciled.destructiveWingInterference_exact_zero_reset",
                interpretation_tier="algebraic_identity",
                model_regime="test",
                mathematical_extent="law",
                premise_discharge={"p": {"provenance": "verified", "discharged": True}},
                emitted={"x": Fraction(0)},
                summary={"var_total": "0"},
            )

        # TRKC-BIO-01: vacuous empty premise_discharge refused in BOTH builder and verifier (even if re-hashed)
        with self.assertRaises(tb.TheiaBiophysicsRefusal):
            tb.build_biophysics_semantic_c14_v3_receipt(
                callable_name="vacuous_test",
                theorem_fqn="TheiaBiophysics.GeneticOriginsReconciled.destructiveWingInterference_exact_zero_reset",
                interpretation_tier="algebraic_identity",
                model_regime="test",
                mathematical_extent="law",
                premise_discharge={},
                emitted={"r": Fraction(0)},
                summary={"r": "0"},
            )

        def _rehash(rec: dict) -> dict:
            from theia_biophysics.semantic_c14 import _canonical_sha256
            out = copy.deepcopy(rec)
            out["receipt_sha256"] = _canonical_sha256(out)
            return out

        r_empty_prem = copy.deepcopy(r)
        r_empty_prem["premise_discharge"] = {}
        with self.assertRaises(tb.TheiaBiophysicsRefusal):
            tb.verify_biophysics_semantic_c14_v3_receipt(_rehash(r_empty_prem))

        # TRKC-BIO-02(a): re-hashed non-bool holds = 1 refused
        r_int_holds = copy.deepcopy(r)
        r_int_holds["holds"] = 1
        with self.assertRaises(tb.TheiaBiophysicsRefusal):
            tb.verify_biophysics_semantic_c14_v3_receipt(_rehash(r_int_holds))

        # TRKC-BIO-02(b): re-hashed contradictory certificate_status="bounded_incomplete" with holds=True refused
        r_bad_status = copy.deepcopy(r)
        r_bad_status["certificate_status"] = "bounded_incomplete"
        with self.assertRaises(tb.TheiaBiophysicsRefusal):
            tb.verify_biophysics_semantic_c14_v3_receipt(_rehash(r_bad_status))

        # TRKC-BIO-02(c): re-hashed forged algebraic_identity with var_total or overclaim prose refused
        r_alg = tb.build_biophysics_semantic_c14_v3_receipt(
            callable_name="alg_clean_test",
            theorem_fqn="TheiaBiophysics.GeneticOriginsReconciled.destructiveWingInterference_exact_zero_reset",
            interpretation_tier="algebraic_identity",
            model_regime="test",
            mathematical_extent="law",
            premise_discharge={"p": {"provenance": "verified", "discharged": True}},
            emitted={"r": Fraction(0)},
            summary={"r": "0"},
            notes="Exact destructive wing cancellation identity.",
        )
        self.assertTrue(tb.verify_biophysics_semantic_c14_v3_receipt(r_alg))

        r_forged_key = copy.deepcopy(r_alg)
        r_forged_key["summary"]["var_total"] = "1"
        with self.assertRaises(tb.TheiaBiophysicsRefusal):
            tb.verify_biophysics_semantic_c14_v3_receipt(_rehash(r_forged_key))

        r_forged_upper = copy.deepcopy(r_alg)
        r_forged_upper["summary"]["VAR_TOTAL"] = "1"
        with self.assertRaises(tb.TheiaBiophysicsRefusal):
            tb.verify_biophysics_semantic_c14_v3_receipt(_rehash(r_forged_upper))

        r_forged_nested = copy.deepcopy(r_alg)
        r_forged_nested["summary"]["meta"] = {"note": "Establishes generalization bound"}
        with self.assertRaises(tb.TheiaBiophysicsRefusal):
            tb.verify_biophysics_semantic_c14_v3_receipt(_rehash(r_forged_nested))

        r_forged_prose = copy.deepcopy(r_alg)
        r_forged_prose["notes"] = "Establishes probabilistic variance and generalization bound"
        with self.assertRaises(tb.TheiaBiophysicsRefusal):
            tb.verify_biophysics_semantic_c14_v3_receipt(_rehash(r_forged_prose))


if __name__ == "__main__":
    unittest.main()
