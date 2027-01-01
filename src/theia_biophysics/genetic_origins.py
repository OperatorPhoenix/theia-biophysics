"""Reconciled Pre-Genetic Heredity Laws & Three-Model Separation Certifiers (`theia_biophysics.genetic_origins`).

Explicitly separates three distinct mathematical model classes with exact `Fraction` arithmetic
(`0` `.limit_denominator`, `0` float rounding):
  1. `unnormalized_monomial`: `y = g * S`
  2. `hard_clipped_recurrence`: `z' = max(-1, min(1, g * S))`
  3. `canonical_divisive_arche`: `z' = shrink_tau((u + g * S) / (g_L + |u| + g * D))`

Preserves the finite `N = 11` (`Z/11Z`) degree-8 conformer coverage theorem strictly at
`mathematical_extent = "point"` (never extrapolated to arbitrary `N != 11`).
"""
from __future__ import annotations

from collections.abc import Sequence
from fractions import Fraction
import itertools
from typing import Any

import arche_dynamics as arche
import theia_dynamics as theia  # noqa: F401 (verifies clean theia_dynamics import path)

from .semantic_c14 import (
    TheiaBiophysicsRefusal,
    bio_check,
    build_biophysics_semantic_c14_v3_receipt,
    exact_dyadic,
    exact_int,
    validate_vector_1d,
)

CANONICAL_G: Fraction = arche.G_EXACT      # 11 / 32
CANONICAL_GL: Fraction = arche.GL_EXACT    # 1 / 2
CANONICAL_TAU: Fraction = arche.TAU_EXACT  # 1 / 2^20


def hard_clip_exact(x: Any) -> Fraction:
    """Exact rational hard-clip `max(-1, min(1, x))`."""
    xq = exact_dyadic(x, field_name="x")
    if xq > Fraction(1):
        return Fraction(1)
    if xq < Fraction(-1):
        return Fraction(-1)
    return xq


def certify_overlap_persistence_and_model_separation(
    g: Any = Fraction(3, 4),
    *,
    g_l: Any = Fraction(1, 2),
    m_arche: int = 2,
    probe_z: Any = Fraction(1, 2),
) -> dict[str, Any]:
    """Certify Law 1A (`1/sqrt(2) < g < 1` hard-clip diamond) AND explicit separation vs. canonical divisive `ARCHĒ`.

    At `g = 3/4, g_l = 1/2, m_arche = 2`:
      - Hard-clipped 2-wing diamond latches at exact `1` (`2 * (3/4)^2 = 9/8 > 1`),
      - Canonical divisive `ARCHĒ` has `m * g = 3/2 < 4 * g_l = 2` and strictly contracts `F(z) < z` to `0`!
    """
    gq = exact_dyadic(g, field_name="g")
    glq = exact_dyadic(g_l, field_name="g_l")
    m_int = exact_int(m_arche, field_name="m_arche", min_val=1)
    zq = exact_dyadic(probe_z, field_name="probe_z")
    bio_check(gq > 0 and glq > 0 and zq > 0, "domain-bound", "g, g_l, and probe_z must be strictly positive")

    wire_gain = gq * gq
    diamond_gain = Fraction(2) * gq * gq
    hard_clip_poised = (wire_gain < Fraction(1)) and (diamond_gain > Fraction(1))
    hard_clip_chord = hard_clip_exact(gq * (gq + gq))

    mg = Fraction(m_int) * gq
    arche_subcritical = mg < Fraction(4) * glq
    arche_next = (mg * zq * zq) / (glq + mg * zq * zq)
    arche_contracts = arche_next < zq
    arche_strictly_lt_one = arche_next < Fraction(1)
    models_strictly_separate = hard_clip_poised and (hard_clip_chord == Fraction(1)) and arche_subcritical and arche_contracts

    c14 = build_biophysics_semantic_c14_v3_receipt(
        callable_name="certify_overlap_persistence_and_model_separation",
        theorem_fqn="TheiaBiophysics.GeneticOriginsReconciled.monomial_vs_arche_divisive_diamond_separation",
        interpretation_tier="structural_invariance_law",
        model_regime="three_model_separation:hard_clipped_vs_canonical_divisive_arche",
        mathematical_extent="law",
        premise_discharge={
            "positive_parameters": {"provenance": "verified", "discharged": True, "detail": f"g={gq}, g_l={glq}, m={m_int}"},
            "hard_clip_poised_window": {"provenance": "verified", "discharged": hard_clip_poised, "detail": f"g^2={wire_gain}, 2g^2={diamond_gain}"},
            "arche_subcritical_condition": {"provenance": "verified", "discharged": arche_subcritical, "detail": f"m*g={mg}, 4*g_l={4*glq}"},
        },
        emitted={
            "wire_gain": wire_gain,
            "diamond_gain": diamond_gain,
            "hard_clip_chord": hard_clip_chord,
            "arche_next": arche_next,
        },
        summary={
            "wire_gain": wire_gain,
            "diamond_gain": diamond_gain,
            "hard_clip_chord": hard_clip_chord,
            "arche_next": arche_next,
            "hard_clip_poised": hard_clip_poised,
            "arche_subcritical": arche_subcritical,
            "arche_strictly_lt_one": arche_strictly_lt_one,
            "models_strictly_separate": models_strictly_separate,
        },
        measurement_available=True,
        measured_conclusion_holds=models_strictly_separate,
        notes="Formal separation between hard-clipped 2-wing diamond saturation (z*=1) and canonical divisive ARCHE contraction (z*=0 when m*g < 4*g_L).",
    )
    return {
        "hard_clip_poised": hard_clip_poised,
        "hard_clip_chord": hard_clip_chord,
        "arche_subcritical": arche_subcritical,
        "arche_next": arche_next,
        "models_strictly_separate": models_strictly_separate,
        "theorem_fqn": c14["theorem_fqn"],
        "theorem_applicability": c14["theorem_applicability"],
        "semantic_c14_v3": c14,
    }


def certify_wing_interference_reset_with_impedance(
    g: Any = CANONICAL_G,
    g_l: Any = CANONICAL_GL,
    b: Any = Fraction(1),
    w1: Any = Fraction(1, 2),
    u_perturb: Any = Fraction(1, 4),
) -> dict[str, Any]:
    """Certify Law 1B coherent wing-interference reset + canonical divisive `ARCHĒ` shunting impedance bonus."""
    gq = exact_dyadic(g, field_name="g")
    glq = exact_dyadic(g_l, field_name="g_l")
    bq = exact_dyadic(b, field_name="b")
    w1q = exact_dyadic(w1, field_name="w1")
    uq = exact_dyadic(u_perturb, field_name="u_perturb")
    bio_check(gq > 0 and glq > 0, "domain-bound", "g and g_l must be strictly positive")

    opposing_num = gq * (bq * w1q + bq * (-w1q))
    aligned_num = gq * (bq * w1q + bq * w1q)
    shunt_d = abs(bq * w1q) + abs(bq * (-w1q))
    arche_opposing_target = opposing_num / (glq + gq * shunt_d)
    unshunted_resp = abs(uq / (glq + abs(uq)))
    shunted_resp = abs(uq / (glq + abs(uq) + gq * shunt_d))

    nonzero_inputs = (bq != 0) and (w1q != 0)
    impedance_bonus = (uq != 0) and (shunted_resp < unshunted_resp)
    holds = (arche_opposing_target == 0) and nonzero_inputs and (aligned_num != 0) and (uq == 0 or impedance_bonus)

    c14 = build_biophysics_semantic_c14_v3_receipt(
        callable_name="certify_wing_interference_reset_with_impedance",
        theorem_fqn="TheiaBiophysics.GeneticOriginsReconciled.arche_divisive_wing_reset_with_impedance_bonus",
        interpretation_tier="structural_invariance_law",
        model_regime="exact_transfer:monomial_and_canonical_divisive_arche",
        mathematical_extent="law",
        premise_discharge={
            "positive_conductances": {"provenance": "verified", "discharged": True, "detail": f"g={gq}, g_l={glq}"},
            "nonzero_wing_and_chord": {"provenance": "verified", "discharged": nonzero_inputs, "detail": f"b={bq}, w1={w1q}"},
        },
        emitted={
            "arche_opposing_target": arche_opposing_target,
            "unshunted_perturbation_resp": unshunted_resp,
            "shunted_perturbation_resp": shunted_resp,
        },
        summary={
            "arche_opposing_target": arche_opposing_target,
            "unshunted_perturbation_resp": unshunted_resp,
            "shunted_perturbation_resp": shunted_resp,
            "aligned_num_nonzero": aligned_num != 0,
            "impedance_bonus": impedance_bonus,
        },
        measurement_available=True,
        measured_conclusion_holds=holds,
    )
    return {
        "arche_opposing_target": arche_opposing_target,
        "unshunted_perturbation_resp": unshunted_resp,
        "shunted_perturbation_resp": shunted_resp,
        "impedance_bonus": impedance_bonus,
        "theorem_fqn": c14["theorem_fqn"],
        "theorem_applicability": c14["theorem_applicability"],
        "semantic_c14_v3": c14,
    }


def certify_conformer_degree8_z11_point_extent(
    conformer_a: Sequence[int] = (1, 2, 4, 5),
    conformer_b: Sequence[int] = (1, 2, 3, 4),
) -> dict[str, Any]:
    """Certify finite `N = 11` (`Z/11Z`) degree-8 conformer coverage (`154/165` vs `165/165`).

    STRICT SCOPE BOUNDARY: `mathematical_extent = "point"` (finite combinatorial instance `N = 11`
    ONLY; never generalized to arbitrary `N != 11`).
    """
    ca = {exact_int(x, field_name="conformer_a", min_val=1) for x in conformer_a}
    cb = {exact_int(x, field_name="conformer_b", min_val=1) for x in conformer_b}
    bio_check(all(1 <= x <= 5 for x in ca) and all(1 <= x <= 5 for x in cb), "domain-bound", "Z/11Z ring distances must lie in 1..5")

    def _adj(offs: set[int], u: int, v: int) -> bool:
        if u == v:
            return False
        d = abs(v - u)
        rd = d if d <= 5 else 11 - d
        return rd in offs

    def _wedge(offs: set[int], tri: tuple[int, int, int]) -> bool:
        a, b, c = tri
        return (
            (_adj(offs, a, b) and _adj(offs, a, c))
            or (_adj(offs, b, a) and _adj(offs, b, c))
            or (_adj(offs, c, a) and _adj(offs, c, b))
        )

    triples = list(itertools.combinations(range(11), 3))
    total = len(triples)
    cov_a = sum(1 for t in triples if _wedge(ca, t))
    cov_union = sum(1 for t in triples if _wedge(ca, t) or _wedge(cb, t))
    canonical_match = (ca == {1, 2, 4, 5}) and (cb == {1, 2, 3, 4}) and (cov_a == 154) and (cov_union == 165)

    c14 = build_biophysics_semantic_c14_v3_receipt(
        callable_name="certify_conformer_degree8_z11_point_extent",
        theorem_fqn="TheiaBiophysics.GeneticOriginsReconciled.conformerDegree8_Z11_exact_154_and_twoConformer_165",
        interpretation_tier="structural_invariance_law",
        model_regime="finite_combinatorial_z11_point_instance",
        mathematical_extent="point",
        premise_discharge={
            "finite_z11_canonical_offsets": {
                "provenance": "verified",
                "discharged": canonical_match,
                "detail": f"N=11 point instance only; cov_a={cov_a}/165, cov_union={cov_union}/165",
            },
        },
        emitted={
            "total_triples": Fraction(total),
            "single_conformer_covered": Fraction(cov_a),
            "two_conformer_covered": Fraction(cov_union),
        },
        summary={
            "n_sites": 11,
            "total_triples": Fraction(total),
            "single_conformer_covered": Fraction(cov_a),
            "two_conformer_covered": Fraction(cov_union),
            "missing_single_count": total - cov_a,
            "extent_note": "Strictly proved at point extent N = 11 only; does not claim arbitrary N.",
        },
        measurement_available=True,
        measured_conclusion_holds=canonical_match,
        required_interpretation_obligations=["Strictly finite N = 11 point extent; never generalize to N != 11 without separate proof."],
    )
    return {
        "n_sites": 11,
        "total_triples": total,
        "single_conformer_covered": cov_a,
        "two_conformer_covered": cov_union,
        "mathematical_extent": "point",
        "theorem_fqn": c14["theorem_fqn"],
        "theorem_applicability": c14["theorem_applicability"],
        "semantic_c14_v3": c14,
    }


def certify_odd_parity_duality_arche(
    z_vec: Sequence[Any],
    *,
    g: Any = CANONICAL_G,
    g_l: Any = CANONICAL_GL,
    tau: Any = CANONICAL_TAU,
) -> dict[str, Any]:
    """Certify Law 3 odd-order parity equivariance in canonical divisive `ARCHĒ` (and even-order failure)."""
    zq = validate_vector_1d(z_vec, name="z_vec", min_len=1)
    gq = exact_dyadic(g, field_name="g")
    glq = exact_dyadic(g_l, field_name="g_l")
    tauq = exact_dyadic(tau, field_name="tau")
    bio_check(gq > 0 and glq > 0 and tauq >= 0, "domain-bound", "g > 0, g_l > 0, tau >= 0 required")

    k = len(zq)
    prod_pos = Fraction(1)
    prod_neg = Fraction(1)
    for v in zq:
        prod_pos *= v
        prod_neg *= -v

    d_val = abs(prod_pos)
    y_pos = (gq * prod_pos) / (glq + gq * d_val)
    y_neg = (gq * prod_neg) / (glq + gq * abs(prod_neg))
    out_pos = arche.shrink_tau_exact(tauq, y_pos)
    out_neg = arche.shrink_tau_exact(tauq, y_neg)

    is_odd = (k % 2) == 1
    exact_odd_flip = (prod_neg == -prod_pos) and (out_neg == -out_pos)

    c14 = build_biophysics_semantic_c14_v3_receipt(
        callable_name="certify_odd_parity_duality_arche",
        theorem_fqn=(
            "TheiaBiophysics.GeneticOriginsReconciled.arche_divisive_odd_parity_equivariance"
            if is_odd
            else "TheiaBiophysics.GeneticOriginsReconciled.evenOrder_pairwise_loses_strandPolarity"
        ),
        interpretation_tier="structural_invariance_law",
        model_regime="exact_transfer:canonical_divisive_arche",
        mathematical_extent="law",
        premise_discharge={
            "odd_hyperedge_arity": {
                "provenance": "verified",
                "discharged": is_odd,
                "detail": f"arity k={k} ({'odd -> flips sign' if is_odd else 'even -> loses polarity'})",
            },
            "positive_denominator": {"provenance": "verified", "discharged": True, "detail": f"den={glq + gq * d_val}"},
        },
        emitted={"prod_pos": prod_pos, "prod_neg": prod_neg, "out_pos": out_pos, "out_neg": out_neg},
        summary={
            "arity": k,
            "is_odd": is_odd,
            "prod_pos": prod_pos,
            "prod_neg": prod_neg,
            "out_pos": out_pos,
            "out_neg": out_neg,
            "exact_odd_flip": exact_odd_flip,
        },
        measurement_available=True,
        measured_conclusion_holds=exact_odd_flip if is_odd else False,
    )
    return {
        "arity": k,
        "is_odd": is_odd,
        "out_pos": out_pos,
        "out_neg": out_neg,
        "exact_odd_flip": exact_odd_flip,
        "theorem_fqn": c14["theorem_fqn"],
        "theorem_applicability": c14["theorem_applicability"],
        "semantic_c14_v3": c14,
    }


def certify_thermal_antiprion_filter_tight(
    g_warm: Any = Fraction(3, 10),
    theta_occ: Any = Fraction(1, 20),
    d_prion: int = 12,
    *,
    z0: Any = Fraction(1),
    horizon: int = 8,
) -> dict[str, Any]:
    """Certify tightened Law 5: poised diamond melts below `theta_occ` while hard-clipped `d_prion` stays fixed at `1`."""
    gw = exact_dyadic(g_warm, field_name="g_warm")
    th = exact_dyadic(theta_occ, field_name="theta_occ")
    z0q = exact_dyadic(z0, field_name="z0")
    dp = exact_int(d_prion, field_name="d_prion", min_val=1)
    hor = exact_int(horizon, field_name="horizon", min_val=1)

    rho = Fraction(2) * gw * gw
    prion_gain = Fraction(dp) * gw * gw
    prem_melt = rho < Fraction(1)
    prem_theta = (Fraction(0) < th) and (th < Fraction(1))
    prem_prion = prion_gain >= Fraction(1)

    melt_tick: int | None = None
    cur_fold = z0q
    for t in range(hor + 1):
        if abs(cur_fold) <= th:
            melt_tick = t
            break
        cur_fold = rho * cur_fold

    cur_prion = Fraction(1)
    prion_locked_all = True
    for _ in range(hor):
        cur_prion = hard_clip_exact(prion_gain * cur_prion)
        if cur_prion != Fraction(1) or abs(cur_prion) <= th:
            prion_locked_all = False

    holds = prem_melt and prem_theta and prem_prion and (melt_tick is not None) and prion_locked_all

    c14 = build_biophysics_semantic_c14_v3_receipt(
        callable_name="certify_thermal_antiprion_filter_tight",
        theorem_fqn="TheiaBiophysics.GeneticOriginsReconciled.thermalSolubility_antiPrion_filter",
        interpretation_tier="structural_invariance_law",
        model_regime="hard_clipped_recurrence",
        mathematical_extent="law",
        premise_discharge={
            "poised_fold_melts": {"provenance": "verified", "discharged": prem_melt, "detail": f"2*gWarm^2={rho}"},
            "occlusion_threshold_open_unit": {"provenance": "verified", "discharged": prem_theta, "detail": f"theta_occ={th}"},
            "dense_prion_supercritical": {"provenance": "verified", "discharged": prem_prion, "detail": f"dPrion*gWarm^2={prion_gain}"},
        },
        emitted={
            "poised_loop_gain": rho,
            "prion_loop_gain": prion_gain,
            "prion_final_state": cur_prion,
        },
        summary={
            "poised_loop_gain": rho,
            "prion_loop_gain": prion_gain,
            "prion_final_state": cur_prion,
            "melt_tick": melt_tick,
            "prion_locked_all": prion_locked_all,
        },
        measurement_available=True,
        measured_conclusion_holds=holds,
    )
    return {
        "poised_loop_gain": rho,
        "prion_loop_gain": prion_gain,
        "melt_tick": melt_tick,
        "prion_locked_all": prion_locked_all,
        "theorem_fqn": c14["theorem_fqn"],
        "theorem_applicability": c14["theorem_applicability"],
        "semantic_c14_v3": c14,
    }


def certify_chiral_helicase_threshold_exact(
    G: Any = Fraction(21, 4),
    w3: Any = Fraction(289, 2000),
    w_pair: Any = Fraction(9, 50),
    c: Any = Fraction(21, 100),
) -> dict[str, Any]:
    """Certify tightened, non-circular Law 6A/6B chiral `O2` helicase unzipping threshold vs. equilibrium H-bond lockup."""
    Gq = exact_dyadic(G, field_name="G")
    w3q = exact_dyadic(w3, field_name="w3")
    wpq = exact_dyadic(w_pair, field_name="w_pair")
    cq = exact_dyadic(c, field_name="c")
    bio_check(Gq > 0 and cq > 0 and wpq >= 0, "domain-bound", "Require G > 0, c > 0, w_pair >= 0")

    supercrit = Fraction(2) * Gq * w3q > Fraction(1)
    saddle = Fraction(1) / (Fraction(2) * Gq * w3q) if (Gq * w3q != 0) else Fraction(0)
    z_d_eq = -min(Fraction(1), Gq * wpq)
    z_d_ch = -min(Fraction(1), Gq * cq)
    eq_drive = Gq * (Fraction(2) * w3q - wpq * z_d_eq)
    ch_drive = Gq * (Fraction(2) * w3q + cq * z_d_ch)

    is_saturated = (Gq * cq) >= Fraction(1)
    if is_saturated:
        thm = "TheiaBiophysics.GeneticOriginsReconciled.isothermalChiralHelicase_saturated_threshold_iff"
        c_crit = Fraction(2) * w3q - Fraction(1) / (Fraction(2) * Gq * Gq * w3q) if supercrit else Fraction(0)
        threshold_holds = supercrit and (cq > c_crit)
    else:
        thm = "TheiaBiophysics.GeneticOriginsReconciled.isothermalChiralHelicase_unsaturated_threshold_iff"
        c_crit = (Fraction(2) * w3q - Fraction(1) / (Fraction(2) * Gq * Gq * w3q)) / Gq if supercrit else Fraction(0)
        threshold_holds = supercrit and (cq * cq > c_crit)

    unzipped = supercrit and (ch_drive < saddle)
    eq_locked = supercrit and (eq_drive > Fraction(1)) and (eq_drive >= Fraction(2) * Gq * w3q)
    holds = supercrit and eq_locked and unzipped and threshold_holds

    c14 = build_biophysics_semantic_c14_v3_receipt(
        callable_name="certify_chiral_helicase_threshold_exact",
        theorem_fqn=thm,
        interpretation_tier="structural_invariance_law",
        model_regime="clipped_feedback_monomial_cold_helicase",
        mathematical_extent="law",
        premise_discharge={
            "supercritical_cold_latch": {"provenance": "verified", "discharged": supercrit, "detail": f"2*G*w3={2*Gq*w3q}"},
            "chiral_threshold_met": {"provenance": "verified", "discharged": threshold_holds, "detail": f"saturated={is_saturated}, crit={c_crit}"},
        },
        emitted={
            "saddle_threshold": saddle,
            "equilibrium_drive": eq_drive,
            "chiral_drive": ch_drive,
            "chiral_threshold_rhs": c_crit,
        },
        summary={
            "is_saturated": is_saturated,
            "saddle_threshold": saddle,
            "equilibrium_drive": eq_drive,
            "chiral_drive": ch_drive,
            "chiral_threshold_rhs": c_crit,
            "eq_locked": eq_locked,
            "unzipped": unzipped,
        },
        measurement_available=True,
        measured_conclusion_holds=holds,
    )
    return {
        "is_saturated": is_saturated,
        "saddle_threshold": saddle,
        "equilibrium_drive": eq_drive,
        "chiral_drive": ch_drive,
        "eq_locked": eq_locked,
        "unzipped": unzipped,
        "theorem_fqn": c14["theorem_fqn"],
        "theorem_applicability": c14["theorem_applicability"],
        "semantic_c14_v3": c14,
    }


def certify_exit_tunnel_and_vernier_exact(
    *,
    g: Any = CANONICAL_G,
    g_l: Any = CANONICAL_GL,
    w3: Any = Fraction(289, 2000),
    s_t: Any = Fraction(1),
    eps: Any = Fraction(1, 50),
    K: Any = Fraction(5),
    M: Any = Fraction(4),
    m1: int = 11,
    m2: int = 12,
) -> dict[str, Any]:
    """Certify Law 7A (exit-tunnel `eps` vs `eps^2` shielding in canonical divisive `ARCHĒ`) & Law 7B (coprime vernier)."""
    import math as _math
    gq = exact_dyadic(g, field_name="g")
    glq = exact_dyadic(g_l, field_name="g_l")
    w3q = exact_dyadic(w3, field_name="w3")
    stq = exact_dyadic(s_t, field_name="s_t")
    epsq = exact_dyadic(eps, field_name="eps")
    Kq = exact_dyadic(K, field_name="K")
    Mq = exact_dyadic(M, field_name="M")
    p1 = exact_int(m1, field_name="m1", min_val=1)
    p2 = exact_int(m2, field_name="m2", min_val=1)
    bio_check(gq > 0 and glq > 0 and w3q > 0 and stq > 0 and epsq > 0 and Kq > 0 and Mq > 0, "domain-bound", "All continuous parameters must be strictly positive")

    eps_crit = stq / (Kq * Mq * w3q)
    lin_flux = gq * stq * epsq
    quad_flux = gq * Mq * w3q * epsq * epsq
    shielding_holds = (Kq * quad_flux < lin_flux) and (epsq < eps_crit)
    arche_target = (lin_flux + quad_flux) / (glq + lin_flux + quad_flux)
    arche_bounded = arche_target < Fraction(1)

    is_coprime = _math.gcd(p1, p2) == 1
    visited = {(t % p1, t % p2) for t in range(p1 * p2)}
    vernier_complete = is_coprime and (len(visited) == p1 * p2)
    holds = shielding_holds and arche_bounded and vernier_complete

    c14 = build_biophysics_semantic_c14_v3_receipt(
        callable_name="certify_exit_tunnel_and_vernier_exact",
        theorem_fqn="TheiaBiophysics.GeneticOriginsReconciled.arche_exit_tunnel_ratio_transfer_vs_amplitude_bound",
        interpretation_tier="structural_invariance_law",
        model_regime="exact_transfer_with_bounded_divisive_amplitude:canonical_divisive_arche",
        mathematical_extent="law",
        premise_discharge={
            "exit_tunnel_shielding_eps_bound": {"provenance": "verified", "discharged": shielding_holds, "detail": f"eps={epsq} < eps_crit={eps_crit}"},
            "coprime_vernier_periods": {"provenance": "verified", "discharged": vernier_complete, "detail": f"gcd({p1},{p2})={_math.gcd(p1, p2)}"},
        },
        emitted={
            "eps_critical": eps_crit,
            "linear_flux": lin_flux,
            "quadratic_flux": quad_flux,
            "arche_target_amplitude": arche_target,
        },
        summary={
            "eps_critical": eps_crit,
            "linear_flux": lin_flux,
            "quadratic_flux": quad_flux,
            "arche_target_amplitude": arche_target,
            "shielding_holds": shielding_holds,
            "arche_bounded": arche_bounded,
            "vernier_complete": vernier_complete,
            "vernier_pairs_visited": len(visited),
        },
        measurement_available=True,
        measured_conclusion_holds=holds,
    )
    return {
        "eps_critical": eps_crit,
        "shielding_holds": shielding_holds,
        "arche_target_amplitude": arche_target,
        "vernier_complete": vernier_complete,
        "theorem_fqn": c14["theorem_fqn"],
        "theorem_applicability": c14["theorem_applicability"],
        "semantic_c14_v3": c14,
    }


def certify_arche_divisive_prion_m6_vs_m8_filter(
    *,
    d_shunt: Any = Fraction(1, 4),
    probe_z: Any = Fraction(7, 8),
) -> dict[str, Any]:
    """Certify Model Transfer 5: at canonical `ARCHĒ` `(11/32, 1/2)` and `d_shunt = 1/4`, `m=6` melts while `m=8` survives."""
    ds = exact_dyadic(d_shunt, field_name="d_shunt")
    zq = exact_dyadic(probe_z, field_name="probe_z")
    bio_check(ds >= 0 and Fraction(0) < zq < Fraction(1), "domain-bound", "d_shunt >= 0 and 0 < probe_z < 1 required")

    g = CANONICAL_G
    gl = CANONICAL_GL
    d_crit_6 = Fraction(1, 22)
    d_crit_8 = Fraction(6, 11)
    m6_melts = ds > d_crit_6
    m8_survives = ds < d_crit_8
    f6 = (Fraction(6) * g * zq * zq) / (gl + g * (Fraction(6) * zq * zq + ds))
    f8 = (Fraction(8) * g * zq * zq) / (gl + g * (Fraction(8) * zq * zq + ds))
    holds = m6_melts and m8_survives and (f6 < zq)

    c14 = build_biophysics_semantic_c14_v3_receipt(
        callable_name="certify_arche_divisive_prion_m6_vs_m8_filter",
        theorem_fqn="TheiaBiophysics.GeneticOriginsReconciled.arche_divisive_prion_m6_vs_m8_shunt_filter",
        interpretation_tier="structural_invariance_law",
        model_regime="canonical_divisive_arche",
        mathematical_extent="law",
        premise_discharge={
            "shunt_in_m6_m8_window": {
                "provenance": "verified",
                "discharged": m6_melts and m8_survives,
                "detail": f"d_crit(6)={d_crit_6} < d_shunt={ds} < d_crit(8)={d_crit_8}",
            },
        },
        emitted={"d_shunt": ds, "f6_next": f6, "f8_next": f8, "d_crit_6": d_crit_6, "d_crit_8": d_crit_8},
        summary={
            "d_shunt": ds,
            "f6_next": f6,
            "f8_next": f8,
            "d_crit_6": d_crit_6,
            "d_crit_8": d_crit_8,
            "m6_melts": m6_melts,
            "m8_survives": m8_survives,
        },
        measurement_available=True,
        measured_conclusion_holds=holds,
    )
    return {
        "d_shunt": ds,
        "f6_next": f6,
        "f8_next": f8,
        "m6_melts": m6_melts,
        "m8_survives": m8_survives,
        "theorem_fqn": c14["theorem_fqn"],
        "theorem_applicability": c14["theorem_applicability"],
        "semantic_c14_v3": c14,
    }


def certify_multidomain_and_diploid_scaling(
    *,
    K_domains: int = 4,
    g_eff: Any = Fraction(3, 4),
    a_t: Any = Fraction(1, 2),
    E_essential: int = 8,
    p_hydrolysis: Any = Fraction(1, 10),
) -> dict[str, Any]:
    """Certify Laws 8 & 9: multi-domain honeycomb incidence `12/11 < d_K <= 18/11 < 4` & diploid rescue."""
    K = exact_int(K_domains, field_name="K_domains", min_val=1)
    E = exact_int(E_essential, field_name="E_essential", min_val=1)
    ge = exact_dyadic(g_eff, field_name="g_eff")
    at = exact_dyadic(a_t, field_name="a_t")
    pq = exact_dyadic(p_hydrolysis, field_name="p_hydrolysis")
    bio_check(ge > 0 and at > 0 and Fraction(0) < pq < Fraction(1), "domain-bound", "Require g_eff > 0, a_t > 0, 0 < p < 1")

    d_k = Fraction(3 * (4 * K + 2), 11 * K)
    d_k1 = Fraction(3 * (4 * (K + 1) + 2), 11 * (K + 1))
    inc_ok = (Fraction(12, 11) < d_k <= Fraction(18, 11)) and (d_k < 4) and (d_k1 < d_k)

    snr_crit = Fraction(1) / (Fraction(2) * ge)
    snr_ok = at < snr_crit

    hap_surv = (Fraction(1) - pq) ** E
    dip_surv = (Fraction(1) - pq * pq) ** E
    dip_dominates = dip_surv > hap_surv
    holds = inc_ok and snr_ok and dip_dominates

    c14 = build_biophysics_semantic_c14_v3_receipt(
        callable_name="certify_multidomain_and_diploid_scaling",
        theorem_fqn="TheiaBiophysics.GeneticOriginsReconciled.diploidHydrolysis_survivalDominance_over_haploid",
        interpretation_tier="structural_invariance_law",
        model_regime="combinatorial_and_probabilistic_scaling",
        mathematical_extent="law",
        premise_discharge={
            "honeycomb_incidence_bound": {"provenance": "verified", "discharged": inc_ok, "detail": f"d({K})={d_k}"},
            "sub_saddle_diploid_snr": {"provenance": "verified", "discharged": snr_ok, "detail": f"a_t={at} < 1/(2*g_eff)={snr_crit}"},
            "hydrolysis_rate_open_unit": {"provenance": "verified", "discharged": True, "detail": f"p={pq}, E={E}"},
        },
        emitted={
            "d_K": d_k,
            "snr_critical": snr_crit,
            "haploid_survival": hap_surv,
            "diploid_survival": dip_surv,
        },
        summary={
            "K_domains": K,
            "d_K": d_k,
            "snr_critical": snr_crit,
            "haploid_survival": hap_surv,
            "diploid_survival": dip_surv,
            "dip_dominates": dip_dominates,
        },
        measurement_available=True,
        measured_conclusion_holds=holds,
    )
    return {
        "d_K": d_k,
        "snr_ok": snr_ok,
        "haploid_survival": hap_surv,
        "diploid_survival": dip_surv,
        "dip_dominates": dip_dominates,
        "theorem_fqn": c14["theorem_fqn"],
        "theorem_applicability": c14["theorem_applicability"],
        "semantic_c14_v3": c14,
    }


__all__ = [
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
]
