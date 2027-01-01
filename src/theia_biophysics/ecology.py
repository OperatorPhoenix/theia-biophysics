"""Ecological Trophic Interactions, Holling Responses & Keystone Predation (`theia_biophysics.ecology`).

Backed by compiled `TheiaBiophysics.Ecology.*` and upstream `Theia.Steering.Part12.r49_*`.
"""
from __future__ import annotations

from fractions import Fraction
from typing import Any

import arche_dynamics as arche

from .semantic_c14 import (
    bio_check,
    build_biophysics_semantic_c14_v3_receipt,
    exact_dyadic,
)


def certify_holling_type2_vs_type3_refuge(
    *,
    alpha: Any = Fraction(4),
    n1: Any = Fraction(1, 10),
    n2: Any = Fraction(2, 10),
) -> dict[str, Any]:
    """Certify Holling Type II (`k=1`) vs. Type III (`k=2`) low-density prey refuge dichotomy in exact `Fraction`."""
    aq = exact_dyadic(alpha, field_name="alpha")
    n1q = exact_dyadic(n1, field_name="n1")
    n2q = exact_dyadic(n2, field_name="n2")
    bio_check(aq > 0 and n1q > 0 and n1q < n2q, "domain-bound", "Require alpha > 0 and 0 < n1 < n2")

    pc1_1 = aq / (Fraction(1) + aq * n1q)
    pc1_2 = aq / (Fraction(1) + aq * n2q)
    pc2_1 = (aq * n1q) / (Fraction(1) + aq * n1q * n1q)
    pc2_2 = (aq * n2q) / (Fraction(1) + aq * n2q * n2q)

    in_refuge_band = (n1q * n2q) < (Fraction(1) / aq)
    type2_destabilizing = pc1_2 < pc1_1 < aq
    type3_refuge = pc2_1 < pc2_2
    holds = type2_destabilizing and in_refuge_band and type3_refuge

    c14 = build_biophysics_semantic_c14_v3_receipt(
        callable_name="certify_holling_type2_vs_type3_refuge",
        theorem_fqn="TheiaBiophysics.Ecology.ecology_holling_type2_vs_type3_prey_refuge",
        interpretation_tier="structural_invariance_law",
        model_regime="canonical_divisive_arche_holling_response",
        mathematical_extent="law",
        premise_discharge={
            "positive_ordered_densities": {"provenance": "verified", "discharged": True, "detail": f"0 < {n1q} < {n2q}"},
            "low_density_refuge_band": {"provenance": "verified", "discharged": in_refuge_band, "detail": f"n1*n2={n1q*n2q} < 1/alpha={Fraction(1)/aq}"},
        },
        emitted={"pc1_n1": pc1_1, "pc1_n2": pc1_2, "pc2_n1": pc2_1, "pc2_n2": pc2_2},
        summary={
            "pc1_n1": pc1_1,
            "pc1_n2": pc1_2,
            "pc2_n1": pc2_1,
            "pc2_n2": pc2_2,
            "type2_destabilizing": type2_destabilizing,
            "type3_refuge": type3_refuge,
        },
        measurement_available=True,
        measured_conclusion_holds=holds,
    )
    return {
        "pc1_n1": pc1_1,
        "pc1_n2": pc1_2,
        "pc2_n1": pc2_1,
        "pc2_n2": pc2_2,
        "type2_destabilizing": type2_destabilizing,
        "type3_refuge": type3_refuge,
        "theorem_fqn": c14["theorem_fqn"],
        "theorem_applicability": c14["theorem_applicability"],
        "semantic_c14_v3": c14,
    }


def certify_gause_exclusion_vs_keystone_coexistence(
    *,
    a: Any = Fraction(1, 2),
    m: Any = Fraction(4),
    c_cr: Any = Fraction(6),
    z_strong: Any = Fraction(3, 5),
    z_weak: Any = Fraction(1, 5),
    d_key: Any = Fraction(8),
    z_pred: Any = Fraction(1, 2),
    z_inv: Any = Fraction(1, 5),
) -> dict[str, Any]:
    """Certify Gause competitive exclusion (`k=2` quadratic dominance) vs. order-3 keystone predator invasion permanence."""
    aq = exact_dyadic(a, field_name="a")
    mq = exact_dyadic(m, field_name="m")
    cq = exact_dyadic(c_cr, field_name="c_cr")
    zs = exact_dyadic(z_strong, field_name="z_strong")
    zw = exact_dyadic(z_weak, field_name="z_weak")
    dk = exact_dyadic(d_key, field_name="d_key")
    zp = exact_dyadic(z_pred, field_name="z_pred")
    zi = exact_dyadic(z_inv, field_name="z_inv")
    bio_check(aq > 0 and mq > 0 and dk > 0 and zp >= 0 and Fraction(0) < zw < zs and zi > 0, "domain-bound", "Invalid ecology parameters")

    # Gause exclusion check
    gause_prem = mq * (zs + zw) <= cq
    f_s = (mq * zs * zs) / (aq + mq * zs * zs + cq * zw)
    f_w = (mq * zw * zw) / (aq + mq * zw * zw + cq * zs)
    ratio_sq = (zs / zw) ** 2
    gause_holds = gause_prem and ((f_s / f_w) >= ratio_sq) and (f_w < zw)

    # Keystone predator invasion permanence check
    key_grow = aq < mq
    key_inv_prem = zi * (mq + dk * zp * zi) <= (mq - aq)
    f_key = (mq * zi) / (aq + mq * zi + dk * zp * zi * zi)
    keystone_holds = key_grow and key_inv_prem and (zi <= f_key < Fraction(1))

    holds = gause_holds and keystone_holds

    c14 = build_biophysics_semantic_c14_v3_receipt(
        callable_name="certify_gause_exclusion_vs_keystone_coexistence",
        theorem_fqn="TheiaBiophysics.Ecology.ecology_keystone_predator_invasion_permanence",
        interpretation_tier="structural_invariance_law",
        model_regime="canonical_divisive_arche_trophic_ecology",
        mathematical_extent="law",
        premise_discharge={
            "gause_cross_inhibition_bound": {"provenance": "verified", "discharged": gause_prem, "detail": f"m*(zs+zw)={mq*(zs+zw)} <= c_cr={cq}"},
            "keystone_invasion_bound": {"provenance": "verified", "discharged": key_grow and key_inv_prem, "detail": f"f_key={f_key} >= z_inv={zi}"},
        },
        emitted={"f_strong": f_s, "f_weak": f_w, "f_keystone_invader": f_key},
        summary={
            "f_strong": f_s,
            "f_weak": f_w,
            "f_keystone_invader": f_key,
            "gause_holds": gause_holds,
            "keystone_holds": keystone_holds,
        },
        measurement_available=True,
        measured_conclusion_holds=holds,
    )
    return {
        "f_strong": f_s,
        "f_weak": f_w,
        "f_keystone_invader": f_key,
        "gause_holds": gause_holds,
        "keystone_holds": keystone_holds,
        "theorem_fqn": c14["theorem_fqn"],
        "theorem_applicability": c14["theorem_applicability"],
        "semantic_c14_v3": c14,
    }


def certify_overharvesting_extinction_threshold(
    *,
    a: Any = Fraction(1, 2),
    H_harvest: Any = Fraction(2),
    m_growth: Any = Fraction(2),
    probe_z: Any = Fraction(1, 2),
    tau: Any = Fraction(0),
) -> dict[str, Any]:
    """Certify global extinction under overharvesting shunt `m_growth <= a + H_harvest`."""
    aq = exact_dyadic(a, field_name="a")
    Hq = exact_dyadic(H_harvest, field_name="H_harvest")
    mq = exact_dyadic(m_growth, field_name="m_growth")
    zq = exact_dyadic(probe_z, field_name="probe_z")
    tq = exact_dyadic(tau, field_name="tau")
    bio_check(aq > 0 and Hq >= 0 and mq >= 0 and zq > 0 and tq >= 0, "domain-bound", "Invalid harvesting parameters")

    overharvested = mq <= (aq + Hq)
    f_next = arche.shrink_tau_exact(tq, (mq * zq) / (aq + Hq + mq * zq))
    declines = f_next < zq
    holds = overharvested and declines

    c14 = build_biophysics_semantic_c14_v3_receipt(
        callable_name="certify_overharvesting_extinction_threshold",
        theorem_fqn="TheiaBiophysics.Ecology.ecology_overharvesting_global_extinction",
        interpretation_tier="structural_invariance_law",
        model_regime="canonical_divisive_arche_harvesting",
        mathematical_extent="law",
        premise_discharge={
            "overharvesting_condition": {"provenance": "verified", "discharged": overharvested, "detail": f"m={mq} <= a+H={aq+Hq}"},
        },
        emitted={"probe_z": zq, "next_z": f_next},
        summary={"probe_z": zq, "next_z": f_next, "overharvested": overharvested, "declines": declines},
        measurement_available=True,
        measured_conclusion_holds=holds,
    )
    return {
        "overharvested": overharvested,
        "next_z": f_next,
        "declines": declines,
        "theorem_fqn": c14["theorem_fqn"],
        "theorem_applicability": c14["theorem_applicability"],
        "semantic_c14_v3": c14,
    }


__all__ = [
    "certify_holling_type2_vs_type3_refuge",
    "certify_gause_exclusion_vs_keystone_coexistence",
    "certify_overharvesting_extinction_threshold",
]
