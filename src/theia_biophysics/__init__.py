"""theia_biophysics -- Reconciled Pre-Genetic Heredity, Mass-Action CRNs, Ecology, Contagion & Homeostasis.

Built strictly atop `arche-dynamics` (`>=0.1.2`) and `theia-dynamics` (`>=0.1.2`,
`import theia_dynamics as theia`) with zero `torch` dependency, zero `.limit_denominator`,
zero bare `assert`s, and fail-closed Semantic `C14` v3 applicability receipts.
"""
from __future__ import annotations

__version__: str = "0.1.4"
__dist__: str = "theia-biophysics"

from .semantic_c14 import (
    SEMANTIC_C14_V3_SCHEMA,
    VALID_EXTENTS,
    VALID_INTERPRETATION_TIERS,
    VALID_PROVENANCE_CLASSES,
    TheiaBiophysicsRefusal,
    bio_check,
    build_biophysics_semantic_c14_v3_receipt,
    exact_dyadic,
    exact_int,
    validate_vector_1d,
    verify_biophysics_semantic_c14_v3_receipt,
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
    hard_clip_exact,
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
from .contagion import (
    certify_order1_transcritical_contagion,
    certify_quarantine_shunt_eradication_exact,
    certify_simplicial_patient_zero_extinction,
)
from .homeostasis import (
    certify_bistable_switch_mismatch_radius,
    certify_opponent_shunt_homeostasis_vs_linear_ringing,
)
from .demos import run_all_biophysics_demos

__all__ = [
    "__version__",
    "__dist__",
    "SEMANTIC_C14_V3_SCHEMA",
    "VALID_PROVENANCE_CLASSES",
    "VALID_INTERPRETATION_TIERS",
    "VALID_EXTENTS",
    "TheiaBiophysicsRefusal",
    "bio_check",
    "exact_dyadic",
    "exact_int",
    "validate_vector_1d",
    "build_biophysics_semantic_c14_v3_receipt",
    "verify_biophysics_semantic_c14_v3_receipt",
    "hard_clip_exact",
    "certify_overlap_persistence_and_model_separation",
    "certify_wing_interference_reset_with_impedance",
    "certify_conformer_degree8_z11_point_extent",
    "certify_odd_parity_duality_arche",
    "certify_thermal_antiprion_filter_tight",
    "certify_chiral_helicase_threshold_exact",
    "certify_exit_tunnel_and_vernier_exact",
    "certify_arche_divisive_prion_m6_vs_m8_filter",
    "certify_multidomain_and_diploid_scaling",
    "compile_hypergraph_to_mass_action_crn",
    "certify_tikhonov_qss_tracking_bound_exact",
    "certify_holling_type2_vs_type3_refuge",
    "certify_gause_exclusion_vs_keystone_coexistence",
    "certify_overharvesting_extinction_threshold",
    "certify_order1_transcritical_contagion",
    "certify_simplicial_patient_zero_extinction",
    "certify_quarantine_shunt_eradication_exact",
    "certify_opponent_shunt_homeostasis_vs_linear_ringing",
    "certify_bistable_switch_mismatch_radius",
    "run_all_biophysics_demos",
]
