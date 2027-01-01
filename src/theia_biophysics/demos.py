"""Reproducible stakes-first biophysics demonstrations (`theia_biophysics.demos`).

Executes in < 1s on pure CPU with zero `torch` dependency, verifying both positive theorems
and planted counterexamples across all 5 biophysics families.
"""
from __future__ import annotations

from fractions import Fraction
from typing import Any

from arche_dynamics.schema import CircuitTerm

from .contagion import (
    certify_order1_transcritical_contagion,
    certify_quarantine_shunt_eradication_exact,
    certify_simplicial_patient_zero_extinction,
)
from .crn import (
    certify_tikhonov_qss_tracking_bound_exact,
    compile_hypergraph_to_mass_action_crn,
)
from .ecology import (
    certify_gause_exclusion_vs_keystone_coexistence,
    certify_holling_type2_vs_type3_refuge,
    certify_overharvesting_extinction_threshold,
)
from .genetic_origins import (
    certify_arche_divisive_prion_m6_vs_m8_filter,
    certify_chiral_helicase_threshold_exact,
    certify_conformer_degree8_z11_point_extent,
    certify_exit_tunnel_and_vernier_exact,
    certify_multidomain_and_diploid_scaling,
    certify_odd_parity_duality_arche,
    certify_overlap_persistence_and_model_separation,
    certify_thermal_antiprion_filter_tight,
    certify_wing_interference_reset_with_impedance,
)
from .homeostasis import (
    certify_bistable_switch_mismatch_radius,
    certify_opponent_shunt_homeostasis_vs_linear_ringing,
)
from .semantic_c14 import verify_biophysics_semantic_c14_v3_receipt


def run_all_biophysics_demos() -> dict[str, Any]:
    """Run all 5 biophysics demonstration families + planted counterexamples and verify every C14 v3 receipt."""
    pos_inc = [[CircuitTerm(1, 8, (0, 0)), CircuitTerm(0, 2, (0,))]]
    neg_inc = [[CircuitTerm(-1, 4, (0,))]]

    results: dict[str, dict[str, Any]] = {
        "genetic_model_separation": certify_overlap_persistence_and_model_separation(),
        "genetic_wing_reset": certify_wing_interference_reset_with_impedance(),
        "genetic_z11_point_conformer": certify_conformer_degree8_z11_point_extent(),
        "genetic_odd_parity_pass": certify_odd_parity_duality_arche([Fraction(1, 2), Fraction(1, 3), Fraction(1, 4)]),
        "genetic_even_parity_counterexample": certify_odd_parity_duality_arche([Fraction(1, 2), Fraction(1, 3)]),
        "genetic_thermal_antiprion_tight": certify_thermal_antiprion_filter_tight(),
        "genetic_chiral_helicase_saturated": certify_chiral_helicase_threshold_exact(),
        "genetic_chiral_helicase_unsaturated": certify_chiral_helicase_threshold_exact(
            G=Fraction(2), w3=Fraction(3, 10), w_pair=Fraction(1, 5), c=Fraction(2, 5)
        ),
        "genetic_exit_tunnel_and_vernier": certify_exit_tunnel_and_vernier_exact(),
        "genetic_arche_m6_vs_m8_prion_filter": certify_arche_divisive_prion_m6_vs_m8_filter(),
        "genetic_multidomain_diploid": certify_multidomain_and_diploid_scaling(),
        "crn_positive_cone_compile": compile_hypergraph_to_mass_action_crn(pos_inc, z=[Fraction(3, 4)]),
        "crn_signed_edge_counterexample": compile_hypergraph_to_mass_action_crn(neg_inc, z=[Fraction(3, 4)]),
        "crn_tikhonov_qss_bound": certify_tikhonov_qss_tracking_bound_exact(
            E_free=Fraction(16, 38), E_cat=Fraction(11, 38)
        ),
        "ecology_holling_refuge": certify_holling_type2_vs_type3_refuge(),
        "ecology_gause_vs_keystone": certify_gause_exclusion_vs_keystone_coexistence(),
        "ecology_overharvesting_extinction": certify_overharvesting_extinction_threshold(),
        "contagion_order1_transcritical": certify_order1_transcritical_contagion(),
        "contagion_simplicial_patient_zero": certify_simplicial_patient_zero_extinction(),
        "contagion_quarantine_eradication": certify_quarantine_shunt_eradication_exact(),
        "homeostasis_opponent_shunt_vs_linear": certify_opponent_shunt_homeostasis_vs_linear_ringing(),
        "homeostasis_bistable_switch_radius": certify_bistable_switch_mismatch_radius(),
    }

    verified_count = 0
    for name, res in results.items():
        verify_biophysics_semantic_c14_v3_receipt(res["semantic_c14_v3"])
        verified_count += 1

    return {
        "package": "theia-biophysics",
        "demos_executed": len(results),
        "c14_v3_receipts_verified": verified_count,
        "positive_applicable": sum(1 for k, v in results.items() if "counterexample" not in k and v["theorem_applicability"]),
        "counterexamples_refuted": sum(1 for k, v in results.items() if "counterexample" in k and not v["theorem_applicability"]),
        "results": {
            k: {
                "theorem_fqn": v["theorem_fqn"],
                "theorem_applicability": v["theorem_applicability"],
                "mathematical_extent": v["semantic_c14_v3"]["mathematical_extent"],
                "model_regime": v["semantic_c14_v3"]["model_regime"],
            }
            for k, v in results.items()
        },
    }


__all__ = ["run_all_biophysics_demos"]
