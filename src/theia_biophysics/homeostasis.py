"""Homeostasis, Opponent-Shunt Integral Control & Bistable Biological Switches (`theia_biophysics.homeostasis`).

Backed by compiled `TheiaBiophysics.Homeostasis.*`, `Theia.Steering.Part13.r53_*`, and `Theia.Steering.Part05.r25_*`.
"""
from __future__ import annotations

from fractions import Fraction
from typing import Any

import arche_dynamics as arche

from .semantic_c14 import (
    bio_check,
    build_biophysics_semantic_c14_v3_receipt,
    exact_dyadic,
    exact_int,
)


def certify_opponent_shunt_homeostasis_vs_linear_ringing(
    *,
    g: Any = arche.G_EXACT,
    g_l: Any = arche.GL_EXACT,
    m_e: Any = Fraction(4),
    m_s: Any = Fraction(4),
    eta: Any = Fraction(1, 20),
    x_step: Any = Fraction(3, 4),
    xhat0: Any = Fraction(1, 4),
    K_linear_adversary: Any = Fraction(5, 2),
    ticks: int = 6,
) -> dict[str, Any]:
    """Certify zero-ringing monotone opponent-shunt integral contraction vs. high-gain linear ringing/divergence."""
    gq = exact_dyadic(g, field_name="g")
    glq = exact_dyadic(g_l, field_name="g_l")
    meq = exact_dyadic(m_e, field_name="m_e")
    msq = exact_dyadic(m_s, field_name="m_s")
    etaq = exact_dyadic(eta, field_name="eta")
    xsq = exact_dyadic(x_step, field_name="x_step")
    xh0 = exact_dyadic(xhat0, field_name="xhat0")
    Kq = exact_dyadic(K_linear_adversary, field_name="K_linear_adversary")
    n_ticks = exact_int(ticks, field_name="ticks", min_val=1)

    bio_check(gq > 0 and glq > 0 and meq > 0 and msq >= 0 and etaq > 0, "domain-bound", "Invalid conductance/step parameters")
    bio_check(Fraction(0) <= xsq <= Fraction(1) and Fraction(0) <= xh0 <= Fraction(1), "domain-bound", "x_step and xhat0 must lie in [0, 1]")

    eta_ub = (glq * glq) / (gq * meq * (glq + Fraction(2) * gq * msq))
    eta_admissible = etaq <= eta_ub
    k_min = (gq * meq * glq) / ((glq + gq * (meq + msq)) ** 2)
    contract_factor = Fraction(1) - etaq * k_min

    # Rollout opponent-shunt integral controller in exact Fraction
    cur = xh0
    monotone_no_overshoot = True
    contraction_ok = True
    for _ in range(n_ticks):
        yp = (gq * meq * xsq) / (glq + gq * (meq * xsq + msq * cur))
        ym = (gq * meq * cur) / (glq + gq * (meq * cur + msq * xsq))
        nxt = cur + etaq * (yp - ym)
        if xh0 <= xsq:
            if not (cur <= nxt <= xsq):
                monotone_no_overshoot = False
        else:
            if not (xsq <= nxt <= cur):
                monotone_no_overshoot = False
        if abs(nxt - xsq) > contract_factor * abs(cur - xsq):
            contraction_ok = False
        cur = nxt

    # Rollout high-gain signed linear integrator adversary
    lin_cur = xh0
    lin_rings = True
    lin_diverges = True
    for _ in range(n_ticks):
        lin_nxt = lin_cur + Kq * (xsq - lin_cur)
        if not ((lin_nxt - xsq) * (lin_cur - xsq) < 0):
            lin_rings = False
        if not (abs(lin_nxt - xsq) > abs(lin_cur - xsq)):
            lin_diverges = False
        lin_cur = lin_nxt

    holds = eta_admissible and monotone_no_overshoot and contraction_ok

    c14 = build_biophysics_semantic_c14_v3_receipt(
        callable_name="certify_opponent_shunt_homeostasis_vs_linear_ringing",
        theorem_fqn="TheiaBiophysics.Homeostasis.homeostasis_opponent_shunt_integral_contraction",
        interpretation_tier="structural_invariance_law",
        model_regime="canonical_divisive_arche_homeostasis",
        mathematical_extent="law",
        premise_discharge={
            "overdamped_step_size_bound": {"provenance": "verified", "discharged": eta_admissible, "detail": f"eta={etaq} <= eta_ub={eta_ub}"},
            "unit_interval_setpoint_and_init": {"provenance": "verified", "discharged": True, "detail": f"x_step={xsq}, xhat0={xh0}"},
        },
        emitted={
            "eta_upper_bound": eta_ub,
            "contraction_factor": contract_factor,
            "final_shunt_error": abs(cur - xsq),
            "final_linear_adversary_error": abs(lin_cur - xsq),
        },
        summary={
            "eta_upper_bound": eta_ub,
            "contraction_factor": contract_factor,
            "final_shunt_error": abs(cur - xsq),
            "final_linear_adversary_error": abs(lin_cur - xsq),
            "monotone_no_overshoot": monotone_no_overshoot,
            "linear_adversary_rings": lin_rings,
            "linear_adversary_diverges": lin_diverges,
        },
        measurement_available=True,
        measured_conclusion_holds=holds,
    )
    return {
        "eta_upper_bound": eta_ub,
        "final_shunt_error": abs(cur - xsq),
        "final_linear_adversary_error": abs(lin_cur - xsq),
        "monotone_no_overshoot": monotone_no_overshoot,
        "linear_adversary_rings": lin_rings,
        "linear_adversary_diverges": lin_diverges,
        "theorem_fqn": c14["theorem_fqn"],
        "theorem_applicability": c14["theorem_applicability"],
        "semantic_c14_v3": c14,
    }


def certify_bistable_switch_mismatch_radius(
    *,
    a: Any = Fraction(1, 2),
    m: Any = Fraction(11, 4),
    delta: Any = Fraction(1, 10),
) -> dict[str, Any]:
    """Certify exact bistable biological switch mismatch tolerance `delta < (m - 4a) / (m + 4a)`."""
    aq = exact_dyadic(a, field_name="a")
    mq = exact_dyadic(m, field_name="m")
    dq = exact_dyadic(delta, field_name="delta")
    bio_check(aq > 0 and Fraction(0) <= dq < Fraction(1), "domain-bound", "Require a > 0 and 0 <= delta < 1")

    supercrit = mq > Fraction(4) * aq
    max_delta = (mq - Fraction(4) * aq) / (mq + Fraction(4) * aq) if supercrit else Fraction(0)
    worst_lhs = Fraction(4) * aq * (Fraction(1) + dq)
    worst_rhs = mq * (Fraction(1) - dq)
    robust = supercrit and (dq < max_delta) and (worst_lhs < worst_rhs)

    c14 = build_biophysics_semantic_c14_v3_receipt(
        callable_name="certify_bistable_switch_mismatch_radius",
        theorem_fqn="TheiaBiophysics.Homeostasis.homeostasis_bistable_switch_mismatch_radius_iff",
        interpretation_tier="geometric_radius_bound",
        model_regime="canonical_divisive_arche_bistable_switch",
        mathematical_extent="law",
        premise_discharge={
            "supercritical_switch": {"provenance": "verified", "discharged": supercrit, "detail": f"m={mq} > 4a={4*aq}"},
            "mismatch_within_exact_radius": {"provenance": "verified", "discharged": robust, "detail": f"delta={dq} < max_delta={max_delta}"},
        },
        emitted={"max_mismatch_radius": max_delta, "worst_case_lhs": worst_lhs, "worst_case_rhs": worst_rhs},
        summary={
            "max_mismatch_radius": max_delta,
            "worst_case_lhs": worst_lhs,
            "worst_case_rhs": worst_rhs,
            "robust_bistability": robust,
        },
        measurement_available=True,
        measured_conclusion_holds=robust,
    )
    return {
        "max_mismatch_radius": max_delta,
        "robust_bistability": robust,
        "theorem_fqn": c14["theorem_fqn"],
        "theorem_applicability": c14["theorem_applicability"],
        "semantic_c14_v3": c14,
    }


__all__ = [
    "certify_opponent_shunt_homeostasis_vs_linear_ringing",
    "certify_bistable_switch_mismatch_radius",
]
