"""Mass-Action Chemical Reaction Network (CRN) Compiler & Exact QSS/Tikhonov Certifiers (`theia_biophysics.crn`).

Backed by compiled `TheiaBiophysics.MassActionCRN.*` and upstream `Theia.Steering.Part05.r23_*`.
Refuses signed (`s = -1`) hyperedges fail-closed (`crn_signed_edge_unrealizable_by_nonneg_enzyme`).
"""
from __future__ import annotations

from collections.abc import Sequence
from fractions import Fraction
from typing import Any

import arche_dynamics as arche
from arche_dynamics.schema import CircuitTerm

from .semantic_c14 import (
    TheiaBiophysicsRefusal,
    bio_check,
    build_biophysics_semantic_c14_v3_receipt,
    exact_dyadic,
    validate_vector_1d,
)


def compile_hypergraph_to_mass_action_crn(
    incoming: Sequence[Sequence[CircuitTerm]],
    *,
    z: Sequence[Any] | None = None,
    u: Sequence[Any] | None = None,
    g: Any = arche.G_EXACT,
    g_l: Any = arche.GL_EXACT,
) -> dict[str, Any]:
    """Compile a positive-cone hypergraph into an elementary competitive-inhibition mass-action CRN.

    Certifies exact enzyme conservation `E_free + E_cat + E_inh == 1`, nonnegativity of every
    species/complex fraction, and `0` QSS residual (`E_cat == ol1Target`) at every node.
    Refuses signed `s = -1` edges cleanly via `semantic_c14_v3` (`theorem_applicability = False`)
    or raises `TheiaBiophysicsRefusal` on invalid dimensions/non-finite inputs.
    """
    bio_check(isinstance(incoming, Sequence) and len(incoming) >= 1, "dimension-mismatch", "incoming must be non-empty sequence of node edge lists")
    n = len(incoming)
    gq = exact_dyadic(g, field_name="g")
    glq = exact_dyadic(g_l, field_name="g_l")
    bio_check(gq > 0 and glq > 0, "domain-bound", "g and g_l must be strictly positive")

    z_vec = tuple(Fraction(1, 2) for _ in range(n)) if z is None else validate_vector_1d(z, name="z", expected_len=n)
    u_vec = tuple(Fraction(0) for _ in range(n)) if u is None else validate_vector_1d(u, name="u", expected_len=n)
    bio_check(all(v >= 0 for v in z_vec) and all(v >= 0 for v in u_vec), "domain-bound", "Mass-action concentrations z and drive u must be nonnegative")

    reactions: list[str] = []
    neg_edges: list[dict[str, Any]] = []
    e_pos = 0
    e_zero = 0
    d_max = 0
    for i, row in enumerate(incoming):
        d_max = max(d_max, len(row))
        reactions.append(f"Z_{i} --(k=1)--> 0")
        if u_vec[i] > 0:
            reactions.append(f"E_{i} <--(u_{i} / g_L)--> C_u_{i} --(k=1)--> C_u_{i} + Z_{i}")
        for idx, t in enumerate(row):
            bio_check(isinstance(t, CircuitTerm), "invalid-edge", f"incoming[{i}][{idx}] must be CircuitTerm")
            fac = " + ".join(f"Z_{j}" for j in t.factors)
            if t.sign < 0:
                neg_edges.append({"node": i, "mult": t.mult, "factors": list(t.factors)})
            elif t.sign > 0:
                e_pos += 1
                reactions.append(f"E_{i} + {fac} <--(g*{t.mult} / g_L)--> C+_{i}_{idx} --(k=1)--> C+_{i}_{idx} + Z_{i}")
            else:
                e_zero += 1
                reactions.append(f"E_{i} + {fac} <--(g*{t.mult} / g_L)--> C0_{i}_{idx}")

    if neg_edges:
        c14 = build_biophysics_semantic_c14_v3_receipt(
            callable_name="compile_hypergraph_to_mass_action_crn",
            theorem_fqn="TheiaBiophysics.MassActionCRN.crn_signed_edge_unrealizable_by_nonneg_enzyme",
            interpretation_tier="structural_invariance_law",
            model_regime="mass_action_crn_obstruction",
            mathematical_extent="law",
            premise_discharge={
                "positive_cone_edges_only": {
                    "provenance": "verified",
                    "discharged": False,
                    "detail": f"Found {len(neg_edges)} signed s=-1 edges; negative enzyme fraction is physically unrealizable",
                },
            },
            emitted={"negative_edge_count": Fraction(len(neg_edges))},
            summary={"negative_edge_count": Fraction(len(neg_edges)), "realizable": False},
            measurement_available=True,
            measured_conclusion_holds=False,
        )
        return {
            "realizable": False,
            "negative_edges": neg_edges,
            "reactions": reactions,
            "theorem_fqn": c14["theorem_fqn"],
            "theorem_applicability": c14["theorem_applicability"],
            "semantic_c14_v3": c14,
        }

    step = arche.recon_step_exact(incoming, list(z_vec), list(u_vec), g=gq, g_l=glq, tau=Fraction(0))
    max_qss_res = Fraction(0)
    max_cons_res = Fraction(0)
    node_states: list[dict[str, str]] = []
    for i, row in enumerate(incoming):
        den = glq + u_vec[i] + gq * step["D"][i]
        e_free = glq / den
        e_u = (u_vec[i] / glq) * e_free
        e_cat = e_u
        e_inh = Fraction(0)
        for t in row:
            c_e = (gq * Fraction(t.mult) * t.eval_prod(z_vec) / glq) * e_free
            if t.sign > 0:
                e_cat += c_e
            else:
                e_inh += c_e
        cons_res = abs((e_free + e_cat + e_inh) - Fraction(1))
        qss_res = abs(e_cat - step["y_target"][i])
        max_cons_res = max(max_cons_res, cons_res)
        max_qss_res = max(max_qss_res, qss_res)
        node_states.append({
            "E_free": str(e_free),
            "E_cat": str(e_cat),
            "E_inh": str(e_inh),
            "ol1_target": str(step["y_target"][i]),
        })

    e_tot = e_pos + e_zero
    n_ext = sum(1 for v in u_vec if v > 0)
    s_tot = 2 * n + n_ext + e_tot
    r_tot = n + 3 * n_ext + 3 * e_pos + 2 * e_zero
    linear_bounds_ok = (s_tot <= (3 + d_max) * n) and (r_tot <= (4 + 3 * d_max) * n)
    exact_ok = (max_cons_res == 0) and (max_qss_res == 0) and linear_bounds_ok

    c14 = build_biophysics_semantic_c14_v3_receipt(
        callable_name="compile_hypergraph_to_mass_action_crn",
        theorem_fqn="TheiaBiophysics.MassActionCRN.crn_positive_cone_qss_conservation_and_target",
        interpretation_tier="structural_invariance_law",
        model_regime="mass_action_qss_canonical_divisive_arche",
        mathematical_extent="law",
        premise_discharge={
            "positive_cone_edges_only": {"provenance": "verified", "discharged": True, "detail": f"e_pos={e_pos}, e_zero={e_zero}"},
            "nonnegative_state_and_drive": {"provenance": "verified", "discharged": True, "detail": f"n_nodes={n}"},
            "linear_species_reaction_bound": {"provenance": "verified", "discharged": linear_bounds_ok, "detail": f"S={s_tot}, R={r_tot}"},
        },
        emitted={
            "max_conservation_residual": max_cons_res,
            "max_qss_residual": max_qss_res,
            "species_count": Fraction(s_tot),
            "reaction_count": Fraction(r_tot),
        },
        summary={
            "realizable": True,
            "max_conservation_residual": max_cons_res,
            "max_qss_residual": max_qss_res,
            "species_count": Fraction(s_tot),
            "reaction_count": Fraction(r_tot),
        },
        measurement_available=True,
        measured_conclusion_holds=exact_ok,
    )
    return {
        "realizable": True,
        "species_count": s_tot,
        "reaction_count": r_tot,
        "max_conservation_residual": max_cons_res,
        "max_qss_residual": max_qss_res,
        "node_states": node_states,
        "reactions": reactions,
        "theorem_fqn": c14["theorem_fqn"],
        "theorem_applicability": c14["theorem_applicability"],
        "semantic_c14_v3": c14,
    }


def certify_tikhonov_qss_tracking_bound_exact(
    *,
    g: Any = arche.G_EXACT,
    g_l: Any = arche.GL_EXACT,
    u: Any = Fraction(0),
    S: Any = Fraction(1),
    D: Any = Fraction(2),
    eps: Any = Fraction(1, 100),
    M_f: Any = Fraction(1),
    M_c: Any = Fraction(1),
    E_free: Any,
    E_cat: Any,
) -> dict[str, Any]:
    """Certify exact rational Tikhonov QSS tracking error bound `|E_cat - E_star| <= (eps / g_L) * (M_c + E_star * M_f)`."""
    gq = exact_dyadic(g, field_name="g")
    glq = exact_dyadic(g_l, field_name="g_l")
    uq = exact_dyadic(u, field_name="u")
    Sq = exact_dyadic(S, field_name="S")
    Dq = exact_dyadic(D, field_name="D")
    eq = exact_dyadic(eps, field_name="eps")
    Mfq = exact_dyadic(M_f, field_name="M_f")
    Mcq = exact_dyadic(M_c, field_name="M_c")
    efq = exact_dyadic(E_free, field_name="E_free")
    ecq = exact_dyadic(E_cat, field_name="E_cat")
    bio_check(gq > 0 and glq > 0 and uq >= 0 and Sq >= 0 and Sq <= Dq and eq > 0 and Mfq >= 0 and Mcq >= 0, "domain-bound", "Invalid Tikhonov parameters")

    K = glq + uq + gq * Dq
    e_star = (uq + gq * Sq) / K
    free_res = abs(K * efq - glq)
    cat_res = abs(glq * ecq - (uq + gq * Sq) * efq)
    prem_free = free_res <= eq * Mfq
    prem_cat = cat_res <= eq * Mcq
    actual_err = abs(ecq - e_star)
    tight_bound = (eq / glq) * (Mcq + e_star * Mfq)
    bound_holds = actual_err <= tight_bound

    c14 = build_biophysics_semantic_c14_v3_receipt(
        callable_name="certify_tikhonov_qss_tracking_bound_exact",
        theorem_fqn="TheiaBiophysics.MassActionCRN.crn_tikhonov_qss_tracking_bound",
        interpretation_tier="geometric_radius_bound",
        model_regime="mass_action_tikhonov_qss",
        mathematical_extent="law",
        premise_discharge={
            "free_enzyme_qss_residual": {"provenance": "verified", "discharged": prem_free, "detail": f"{free_res} <= {eq * Mfq}"},
            "catalytic_qss_residual": {"provenance": "verified", "discharged": prem_cat, "detail": f"{cat_res} <= {eq * Mcq}"},
        },
        emitted={"e_star": e_star, "actual_error": actual_err, "tight_bound": tight_bound},
        summary={"e_star": e_star, "actual_error": actual_err, "tight_bound": tight_bound, "bound_holds": bound_holds},
        measurement_available=True,
        measured_conclusion_holds=bound_holds,
    )
    return {
        "e_star": e_star,
        "actual_error": actual_err,
        "tight_bound": tight_bound,
        "bound_holds": bound_holds,
        "theorem_fqn": c14["theorem_fqn"],
        "theorem_applicability": c14["theorem_applicability"],
        "semantic_c14_v3": c14,
    }


__all__ = [
    "compile_hypergraph_to_mass_action_crn",
    "certify_tikhonov_qss_tracking_bound_exact",
]
