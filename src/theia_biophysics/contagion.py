"""Contagion & Epidemic Containment Threshold Certifiers (`theia_biophysics.contagion`).

Backed by compiled `TheiaBiophysics.Contagion.*` and upstream `Theia.Steering.Part11.r47_*`.
"""
from __future__ import annotations

from fractions import Fraction
from typing import Any

import arche_dynamics as arche
from arche_dynamics.schema import CircuitTerm

from .semantic_c14 import (
    bio_check,
    build_biophysics_semantic_c14_v3_receipt,
    exact_dyadic,
    exact_int,
)


def certify_order1_transcritical_contagion(
    *,
    a: Any = Fraction(1, 2),
    M1: Any = Fraction(2),
    probe_z: Any = Fraction(1, 4),
) -> dict[str, Any]:
    """Certify Order-1 dyadic contagion transcritical threshold `R_0 = M1 / a` (`z_end = 1 - a / M1`)."""
    aq = exact_dyadic(a, field_name="a")
    m1q = exact_dyadic(M1, field_name="M1")
    zq = exact_dyadic(probe_z, field_name="probe_z")
    bio_check(aq > 0 and m1q > 0 and zq > 0, "domain-bound", "Require a > 0, M1 > 0, probe_z > 0")

    r0 = m1q / aq
    f_next = (m1q * zq) / (aq + m1q * zq)
    endemic = m1q > aq
    z_end = (Fraction(1) - aq / m1q) if endemic else Fraction(0)
    exact_fixed = (not endemic and f_next < zq) or (endemic and ((m1q * z_end) / (aq + m1q * z_end) == z_end))

    c14 = build_biophysics_semantic_c14_v3_receipt(
        callable_name="certify_order1_transcritical_contagion",
        theorem_fqn="TheiaBiophysics.Contagion.contagion_order1_transcritical_threshold",
        interpretation_tier="structural_invariance_law",
        model_regime="canonical_divisive_arche_order1_contagion",
        mathematical_extent="law",
        premise_discharge={
            "positive_contagion_rates": {"provenance": "verified", "discharged": True, "detail": f"a={aq}, M1={m1q}, R0={r0}"},
        },
        emitted={"R0": r0, "z_endemic": z_end, "f_next": f_next},
        summary={"R0": r0, "endemic": endemic, "z_endemic": z_end, "f_next": f_next},
        measurement_available=True,
        measured_conclusion_holds=exact_fixed,
    )
    return {
        "R0": r0,
        "endemic": endemic,
        "z_endemic": z_end,
        "f_next": f_next,
        "theorem_fqn": c14["theorem_fqn"],
        "theorem_applicability": c14["theorem_applicability"],
        "semantic_c14_v3": c14,
    }


def certify_simplicial_patient_zero_extinction(
    n_nodes: int = 3,
    *,
    patient_zero: int = 0,
    z_p0: Any = Fraction(4, 5),
) -> dict[str, Any]:
    """Certify 1-tick global extinction of a single patient zero on a pure simplicial order-2 hypergraph."""
    n = exact_int(n_nodes, field_name="n_nodes", min_val=3)
    p0 = exact_int(patient_zero, field_name="patient_zero", min_val=0)
    bio_check(p0 < n, "domain-bound", f"patient_zero={p0} >= n_nodes={n}")
    zp = exact_dyadic(z_p0, field_name="z_p0")
    bio_check(Fraction(0) <= zp <= Fraction(1), "domain-bound", "z_p0 must lie in [0, 1]")

    # Every node receives distinct-pair simplicial edges (j, k) with j != k
    inc: list[list[CircuitTerm]] = []
    for i in range(n):
        j1 = (i + 1) % n
        j2 = (i + 2) % n
        inc.append([CircuitTerm(1, 8, (j1, j2))])

    z0 = [zp if i == p0 else Fraction(0) for i in range(n)]
    u0 = [Fraction(0)] * n
    step = arche.recon_step_exact(inc, z0, u0)
    all_zero = all(v == Fraction(0) for v in step["z_recon"])

    c14 = build_biophysics_semantic_c14_v3_receipt(
        callable_name="certify_simplicial_patient_zero_extinction",
        theorem_fqn="TheiaBiophysics.Contagion.contagion_simplicial_patient_zero_extinction",
        interpretation_tier="structural_invariance_law",
        model_regime="canonical_divisive_arche_simplicial_contagion",
        mathematical_extent="law",
        premise_discharge={
            "distinct_pair_simplicial_edges": {"provenance": "verified", "discharged": True, "detail": f"n={n}, all edges have >=2 distinct factors"},
            "single_patient_zero_support": {"provenance": "verified", "discharged": True, "detail": f"p0={p0}, z_p0={zp}"},
        },
        emitted={"max_next_prevalence": max(abs(v) for v in step["z_recon"])},
        summary={"n_nodes": n, "all_zero_in_one_tick": all_zero, "max_next_prevalence": max(abs(v) for v in step["z_recon"])},
        measurement_available=True,
        measured_conclusion_holds=all_zero,
    )
    return {
        "all_zero_in_one_tick": all_zero,
        "z_next": step["z_recon"],
        "theorem_fqn": c14["theorem_fqn"],
        "theorem_applicability": c14["theorem_applicability"],
        "semantic_c14_v3": c14,
    }


def certify_quarantine_shunt_eradication_exact(
    *,
    a: Any = Fraction(1, 2),
    M2: Any = Fraction(11, 4),
    z_Q: Any = Fraction(1),
    m_quar: int = 1,
    probe_z: Any = Fraction(3, 4),
) -> dict[str, Any]:
    """Certify exact quarantine shunt eradication criterion `m_quar > (M2 / 4 - a) / z_Q`."""
    aq = exact_dyadic(a, field_name="a")
    m2q = exact_dyadic(M2, field_name="M2")
    zqq = exact_dyadic(z_Q, field_name="z_Q")
    mq = exact_int(m_quar, field_name="m_quar", min_val=0)
    zq = exact_dyadic(probe_z, field_name="probe_z")
    bio_check(aq > 0 and zqq > 0 and zq > 0, "domain-bound", "Require a > 0, z_Q > 0, probe_z > 0")

    endemic_base = m2q > Fraction(4) * aq
    m_crit = (m2q / Fraction(4) - aq) / zqq
    eradicates = endemic_base and (Fraction(mq) > m_crit)
    rho_sq = m2q / (Fraction(4) * (aq + Fraction(mq) * zqq))
    f_next = (m2q * zq * zq) / (aq + Fraction(mq) * zqq + m2q * zq * zq)
    contractive_ok = eradicates and (rho_sq < Fraction(1)) and (f_next * f_next <= rho_sq * zq * zq)

    c14 = build_biophysics_semantic_c14_v3_receipt(
        callable_name="certify_quarantine_shunt_eradication_exact",
        theorem_fqn="TheiaBiophysics.Contagion.contagion_critical_quarantine_shunt_eradication",
        interpretation_tier="structural_invariance_law",
        model_regime="canonical_divisive_arche_quarantine_shunt",
        mathematical_extent="law",
        premise_discharge={
            "endemic_baseline_outbreak": {"provenance": "verified", "discharged": endemic_base, "detail": f"M2={m2q} > 4a={4*aq}"},
            "quarantine_exceeds_critical_budget": {"provenance": "verified", "discharged": eradicates, "detail": f"m_quar={mq} > m_crit={m_crit}"},
        },
        emitted={"m_quar_critical": m_crit, "rho_squared": rho_sq, "f_next": f_next},
        summary={
            "m_quar_critical": m_crit,
            "rho_squared": rho_sq,
            "f_next": f_next,
            "eradicates": eradicates,
        },
        measurement_available=True,
        measured_conclusion_holds=contractive_ok,
    )
    return {
        "m_quar_critical": m_crit,
        "rho_squared": rho_sq,
        "f_next": f_next,
        "eradicates": eradicates,
        "theorem_fqn": c14["theorem_fqn"],
        "theorem_applicability": c14["theorem_applicability"],
        "semantic_c14_v3": c14,
    }


__all__ = [
    "certify_order1_transcritical_contagion",
    "certify_simplicial_patient_zero_extinction",
    "certify_quarantine_shunt_eradication_exact",
]
