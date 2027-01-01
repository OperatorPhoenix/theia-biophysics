"""Semantic C14 v3 Applicability, Strict 16-Class B4 Admission & Evidence Fidelity for `theia-biophysics`.

Pure Python 3.10+ stdlib + `arche_dynamics` + `theia_dynamics` (ZERO `torch`, ZERO `sympy`,
ZERO bare `assert`s, ZERO `.limit_denominator`, `-I -P -B -O`-safe).
"""
from __future__ import annotations

from collections.abc import Mapping, Sequence
from fractions import Fraction
import hashlib
import json
import math
import re
from typing import Any

SEMANTIC_C14_V3_SCHEMA: str = "open-library-semantic-c14/v3"

VALID_PROVENANCE_CLASSES: frozenset[str] = frozenset({
    "verified",
    "inherited",
    "assumed",
    "unresolved",
})

VALID_INTERPRETATION_TIERS: frozenset[str] = frozenset({
    "algebraic_identity",
    "structural_invariance_law",
    "compositional_algebra_law",
    "geometric_radius_bound",
    "probabilistic_law",
    "filtrated_martingale_law",
    "domain_risk_bound",
    "empirical_statistical_claim",
})

VALID_EXTENTS: frozenset[str] = frozenset({"point", "net", "law"})

ALGEBRAIC_OVERCLAIM_PATTERNS: tuple[re.Pattern[str], ...] = (
    re.compile(r"\bprobabilistic\s+variance\b", re.I),
    re.compile(r"\bdoob\s+martingale\b", re.I),
    re.compile(r"\bgeneralization\s+bound\b", re.I),
    re.compile(r"\bempirical\s+accuracy\b", re.I),
    re.compile(r"\bstatistical\s+significance\b", re.I),
    re.compile(r"\bmodel[- ]wide\s+safety\b", re.I),
    re.compile(r"\bVar\s*\("),
)

ALGEBRAIC_FORBIDDEN_SUMMARY_KEYS: frozenset[str] = frozenset({
    "var_total",
    "centered_var_total",
    "p_value",
    "generalization_error_bound",
})


class TheiaBiophysicsRefusal(RuntimeError):
    """Fail-closed typed refusal for `theia-biophysics` input admission & certificate verification."""

    def __init__(self, code: str, detail: str) -> None:
        self.code = str(code)
        self.detail = str(detail)
        super().__init__(f"BIOPHYSICS[{self.code}]: {self.detail}")


def bio_check(cond: bool, code: str, detail: str) -> None:
    if not cond:
        raise TheiaBiophysicsRefusal(code, detail)


def exact_dyadic(x: Any, *, field_name: str = "value") -> Fraction:
    """Convert int, Fraction, finite float, or exact rational string to `Fraction` with ZERO rounding.

    Refuses `bool`, `numpy.bool_`, `NaN`, `Inf`, `-Inf`, `None`, empty strings, and containers.
    """
    if isinstance(x, bool):
        raise TheiaBiophysicsRefusal("bool-input", f"{field_name}: bool {x!r} is not a numeric scalar")
    if isinstance(x, Fraction):
        return x
    if isinstance(x, int):
        return Fraction(x)
    type_mod = type(x).__module__
    if type_mod == "numpy":
        if type(x).__name__ == "bool_":
            raise TheiaBiophysicsRefusal("bool-input", f"{field_name}: numpy.bool_ is not a numeric scalar")
        if hasattr(x, "ndim") and int(getattr(x, "ndim")) != 0:
            raise TheiaBiophysicsRefusal("dimension-mismatch", f"{field_name}: expected scalar, got ndim={getattr(x, 'ndim')}")
        return exact_dyadic(x.item(), field_name=field_name)
    if isinstance(x, float):
        if not math.isfinite(x):
            raise TheiaBiophysicsRefusal("non-finite-input", f"{field_name}: non-finite float {x!r}")
        return Fraction(*x.as_integer_ratio())
    if isinstance(x, str):
        s = x.strip()
        if not s:
            raise TheiaBiophysicsRefusal("non-exact-input", f"{field_name}: empty string")
        try:
            return Fraction(s)
        except (ValueError, ZeroDivisionError) as exc:
            raise TheiaBiophysicsRefusal("non-exact-input", f"{field_name}: invalid rational string {x!r}") from exc
    raise TheiaBiophysicsRefusal("non-exact-input", f"{field_name}: unsupported type {type(x).__name__}")


def exact_int(x: Any, *, field_name: str = "value", min_val: int | None = None) -> int:
    """Strict integer admission refusing `bool`, `numpy.bool_`, floats, and strings."""
    if isinstance(x, bool):
        raise TheiaBiophysicsRefusal("bool-input", f"{field_name}: bool {x!r} is not an integer")
    if type(x).__module__ == "numpy":
        if type(x).__name__ == "bool_":
            raise TheiaBiophysicsRefusal("bool-input", f"{field_name}: numpy.bool_ is not an integer")
        if hasattr(x, "ndim") and int(getattr(x, "ndim")) != 0:
            raise TheiaBiophysicsRefusal("dimension-mismatch", f"{field_name}: expected scalar int")
        return exact_int(x.item(), field_name=field_name, min_val=min_val)
    if not isinstance(x, int):
        raise TheiaBiophysicsRefusal("non-int-input", f"{field_name}: expected exact int, got {type(x).__name__} {x!r}")
    if min_val is not None and x < min_val:
        raise TheiaBiophysicsRefusal("domain-bound", f"{field_name}={x} < minimum {min_val}")
    return x


def validate_vector_1d(
    vec: Any,
    *,
    name: str = "vec",
    expected_len: int | None = None,
    min_len: int = 1,
) -> tuple[Fraction, ...]:
    """Strict 1D numeric vector admission (refuses 2D, ragged, empty, bool, NaN/Inf, Mapping, str)."""
    if isinstance(vec, (str, bytes, Mapping)):
        raise TheiaBiophysicsRefusal("dimension-mismatch", f"{name}: expected 1D sequence, got {type(vec).__name__}")
    if hasattr(vec, "ndim"):
        if int(getattr(vec, "ndim")) != 1:
            raise TheiaBiophysicsRefusal("dimension-mismatch", f"{name}: expected 1D array, got ndim={getattr(vec, 'ndim')}")
        items = list(vec)
    else:
        if not isinstance(vec, Sequence):
            raise TheiaBiophysicsRefusal("dimension-mismatch", f"{name}: expected sequence, got {type(vec).__name__}")
        items = list(vec)
    if len(items) < min_len:
        raise TheiaBiophysicsRefusal("dimension-mismatch", f"{name}: length {len(items)} < minimum {min_len}")
    if expected_len is not None and len(items) != expected_len:
        raise TheiaBiophysicsRefusal("dimension-mismatch", f"{name}: expected length {expected_len}, got {len(items)}")
    out: list[Fraction] = []
    for idx, el in enumerate(items):
        if isinstance(el, (list, tuple, Mapping)) or (hasattr(el, "ndim") and int(getattr(el, "ndim")) > 0):
            raise TheiaBiophysicsRefusal("dimension-mismatch", f"{name}[{idx}]: nested container inside 1D vector")
        out.append(exact_dyadic(el, field_name=f"{name}[{idx}]"))
    return tuple(out)


def _canonical_sha256(payload: Mapping[str, Any]) -> str:
    body = {k: v for k, v in payload.items() if k != "receipt_sha256"}
    raw = json.dumps(body, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")
    return hashlib.sha256(raw).hexdigest()


def _normalize_scalar(v: Any) -> Any:
    if isinstance(v, Fraction):
        return str(v)
    return v


def _iter_keys_and_strings(obj: Any) -> tuple[list[str], list[str]]:
    """Collect all mapping keys and string values recursively from a JSON-like payload."""
    keys: list[str] = []
    strings: list[str] = []
    if isinstance(obj, Mapping):
        for k, v in obj.items():
            keys.append(str(k))
            ck, cs = _iter_keys_and_strings(v)
            keys.extend(ck)
            strings.extend(cs)
    elif isinstance(obj, str):
        strings.append(obj)
    elif isinstance(obj, Sequence) and not isinstance(obj, (bytes, bytearray)):
        for el in obj:
            ck, cs = _iter_keys_and_strings(el)
            keys.extend(ck)
            strings.extend(cs)
    return keys, strings


def _check_algebraic_tier_guard(
    interpretation_tier: str,
    summary: Mapping[str, Any],
    notes: Any,
) -> None:
    """Enforce fail-closed semantic-overclaim guard for `algebraic_identity` receipts."""
    if interpretation_tier != "algebraic_identity":
        return
    all_keys, all_strings = _iter_keys_and_strings(summary)
    for raw_k in all_keys:
        bio_check(
            raw_k.lower() not in ALGEBRAIC_FORBIDDEN_SUMMARY_KEYS,
            "semantic-overclaim",
            f"algebraic_identity cannot emit {raw_k!r}",
        )
    all_strings.append(str(notes))
    for txt in all_strings:
        for rx in ALGEBRAIC_OVERCLAIM_PATTERNS:
            bio_check(not rx.search(txt), "semantic-overclaim", f"Matched overclaim pattern {rx.pattern!r}")


def _expected_certificate_status(
    *,
    all_prem_ok: bool,
    has_assumed: bool,
    meas_avail: bool,
    concl_ok: bool,
) -> str:
    """Deterministic `certificate_status` state machine shared by builder and verifier."""
    if all_prem_ok and meas_avail and concl_ok:
        return "exact"
    if all_prem_ok and meas_avail and not concl_ok:
        return "refuted"
    if has_assumed and meas_avail and concl_ok:
        return "conditional"
    return "bounded_incomplete"


def build_biophysics_semantic_c14_v3_receipt(
    *,
    callable_name: str,
    theorem_fqn: str,
    interpretation_tier: str,
    model_regime: str,
    mathematical_extent: str,
    premise_discharge: Mapping[str, Mapping[str, Any]],
    emitted: Mapping[str, Fraction],
    summary: Mapping[str, Any],
    measurement_available: bool = True,
    measured_conclusion_holds: bool = True,
    formal_constants: Mapping[str, str] | None = None,
    required_interpretation_obligations: Sequence[str] = (),
    notes: str = "",
) -> dict[str, Any]:
    """Construct and SHA-256-seal a Semantic `C14` v3 receipt for `theia-biophysics`."""
    bio_check(
        interpretation_tier in VALID_INTERPRETATION_TIERS,
        "invalid-interpretation-tier",
        f"Unknown interpretation_tier {interpretation_tier!r}",
    )
    bio_check(
        mathematical_extent in VALID_EXTENTS,
        "invalid-extent",
        f"Unknown mathematical_extent {mathematical_extent!r}; expected {sorted(VALID_EXTENTS)}",
    )
    bio_check(
        isinstance(theorem_fqn, str)
        and theorem_fqn.startswith(("TheiaBiophysics.", "Theia.", "Arche.")),
        "invalid-theorem-fqn",
        f"Expected compiled TheiaBiophysics/Theia/Arche theorem FQN, got {theorem_fqn!r}",
    )
    bio_check(
        isinstance(premise_discharge, Mapping) and len(premise_discharge) >= 1,
        "empty-premises",
        "premise_discharge must be a non-empty mapping (vacuous empty premise sets are refused)",
    )
    bio_check(
        type(measurement_available) is bool and type(measured_conclusion_holds) is bool,
        "invalid-receipt",
        "measurement_available and measured_conclusion_holds must be strict bools",
    )
    _check_algebraic_tier_guard(interpretation_tier, summary, notes)

    norm_premises: dict[str, dict[str, Any]] = {}
    all_prem_ok = True
    has_assumed = False
    for pname, pmeta in sorted(premise_discharge.items()):
        bio_check(isinstance(pmeta, Mapping), "invalid-receipt", f"Malformed premise {pname!r}")
        prov = str(pmeta.get("provenance", "unresolved"))
        bio_check(prov in VALID_PROVENANCE_CLASSES, "invalid-provenance", f"Invalid provenance {prov!r} on {pname!r}")
        discharged_raw = pmeta.get("discharged", False)
        bio_check(type(discharged_raw) is bool, "invalid-receipt", f"Premise {pname!r}.discharged must be strict bool")
        discharged = discharged_raw
        if prov == "assumed":
            has_assumed = True
        if prov != "verified" or not discharged:
            all_prem_ok = False
        norm_premises[str(pname)] = {
            "provenance": prov,
            "discharged": discharged,
            "detail": str(pmeta.get("detail", "")),
        }

    norm_emitted: dict[str, str] = {}
    for ek, ev in sorted(emitted.items()):
        norm_emitted[str(ek)] = str(exact_dyadic(ev, field_name=f"emitted[{ek}]"))

    norm_summary: dict[str, Any] = {str(k): _normalize_scalar(v) for k, v in sorted(summary.items())}

    # Enforce bit-exact unmodified evidence agreement between emitted and summary
    for sk, sv in norm_summary.items():
        if sk in norm_emitted and isinstance(sv, str):
            bio_check(
                Fraction(sv) == Fraction(norm_emitted[sk]),
                "evidence-contradiction",
                f"summary[{sk!r}]={sv!r} != emitted[{sk!r}]={norm_emitted[sk]!r}",
            )

    meas_avail = measurement_available
    concl_ok = measured_conclusion_holds
    applicable = bool(all_prem_ok and meas_avail and concl_ok)
    cert_status = _expected_certificate_status(
        all_prem_ok=all_prem_ok,
        has_assumed=has_assumed,
        meas_avail=meas_avail,
        concl_ok=concl_ok,
    )

    env: dict[str, Any] = {
        "schema_version": SEMANTIC_C14_V3_SCHEMA,
        "package": "theia-biophysics",
        "callable": str(callable_name),
        "theorem_fqn": theorem_fqn,
        "theorem_module": theorem_fqn.rsplit(".", 1)[0],
        "interpretation_tier": interpretation_tier,
        "model_regime": str(model_regime),
        "mathematical_extent": mathematical_extent,
        "formal_constants": {str(k): str(v) for k, v in sorted((formal_constants or {}).items())},
        "required_interpretation_obligations": [str(x) for x in required_interpretation_obligations],
        "premise_discharge": norm_premises,
        "premises_verified": all_prem_ok,
        "measurement_available": meas_avail,
        "measured_conclusion_holds": concl_ok,
        "theorem_applicability": applicable,
        "holds": applicable,
        "certificate_status": cert_status,
        "emitted": norm_emitted,
        "summary": norm_summary,
        "notes": str(notes),
    }
    env["receipt_sha256"] = _canonical_sha256(env)
    return env


def verify_biophysics_semantic_c14_v3_receipt(receipt: Mapping[str, Any]) -> bool:
    """Fail-closed integrity & evidence-fidelity verifier for `theia-biophysics` Semantic `C14` v3 receipts."""
    bio_check(isinstance(receipt, Mapping), "invalid-receipt", "Receipt must be a mapping")
    bio_check(
        receipt.get("schema_version") == SEMANTIC_C14_V3_SCHEMA,
        "invalid-schema",
        f"Unexpected schema_version {receipt.get('schema_version')!r}",
    )
    tier = receipt.get("interpretation_tier")
    bio_check(
        tier in VALID_INTERPRETATION_TIERS,
        "invalid-interpretation-tier",
        f"Invalid interpretation_tier {tier!r}",
    )
    bio_check(
        receipt.get("mathematical_extent") in VALID_EXTENTS,
        "invalid-extent",
        f"Invalid mathematical_extent {receipt.get('mathematical_extent')!r}",
    )
    fqn = receipt.get("theorem_fqn")
    bio_check(
        isinstance(fqn, str) and fqn.startswith(("TheiaBiophysics.", "Theia.", "Arche.")),
        "invalid-theorem-fqn",
        f"Invalid theorem_fqn {fqn!r}",
    )
    bio_check(
        receipt.get("theorem_module") == fqn.rsplit(".", 1)[0],
        "invalid-theorem-fqn",
        f"theorem_module {receipt.get('theorem_module')!r} mismatches theorem_fqn {fqn!r}",
    )
    expected_sha = _canonical_sha256(receipt)
    bio_check(
        receipt.get("receipt_sha256") == expected_sha,
        "tampered-receipt",
        f"receipt_sha256 mismatch: {receipt.get('receipt_sha256')!r} != {expected_sha!r}",
    )
    for bfield in (
        "premises_verified",
        "measurement_available",
        "measured_conclusion_holds",
        "theorem_applicability",
        "holds",
    ):
        bio_check(
            type(receipt.get(bfield)) is bool,
            "invalid-receipt",
            f"Field {bfield!r} must be a strict bool, got {type(receipt.get(bfield)).__name__}",
        )

    premises = receipt.get("premise_discharge")
    bio_check(
        isinstance(premises, Mapping) and len(premises) >= 1,
        "empty-premises",
        "premise_discharge must be a non-empty mapping (vacuous empty premise sets are refused)",
    )
    all_prem_ok = True
    has_assumed = False
    for pname, pmeta in premises.items():
        bio_check(isinstance(pmeta, Mapping), "invalid-receipt", f"Malformed premise {pname!r}")
        prov = pmeta.get("provenance")
        bio_check(prov in VALID_PROVENANCE_CLASSES, "invalid-provenance", f"Invalid provenance {prov!r}")
        discharged_raw = pmeta.get("discharged")
        bio_check(type(discharged_raw) is bool, "invalid-receipt", f"Premise {pname!r}.discharged must be strict bool")
        if prov == "assumed":
            has_assumed = True
        if prov != "verified" or discharged_raw is not True:
            all_prem_ok = False

    bio_check(
        receipt["premises_verified"] == all_prem_ok,
        "evidence-contradiction",
        "premises_verified contradicts premise_discharge",
    )
    meas_avail: bool = receipt["measurement_available"]
    concl_ok: bool = receipt["measured_conclusion_holds"]
    expected_app = bool(all_prem_ok and meas_avail and concl_ok)
    bio_check(
        receipt["theorem_applicability"] == expected_app and receipt["holds"] == expected_app,
        "evidence-contradiction",
        "holds/theorem_applicability contradicts verified premises and conclusion",
    )
    expected_status = _expected_certificate_status(
        all_prem_ok=all_prem_ok,
        has_assumed=has_assumed,
        meas_avail=meas_avail,
        concl_ok=concl_ok,
    )
    bio_check(
        receipt.get("certificate_status") == expected_status,
        "evidence-contradiction",
        f"certificate_status={receipt.get('certificate_status')!r} != expected {expected_status!r}",
    )

    emitted = receipt.get("emitted")
    summary = receipt.get("summary")
    notes = receipt.get("notes")
    bio_check(isinstance(emitted, Mapping) and isinstance(summary, Mapping), "invalid-receipt", "Missing emitted/summary")
    bio_check(isinstance(notes, str), "invalid-receipt", "notes must be a string")
    _check_algebraic_tier_guard(str(tier), summary, notes)

    for sk, sv in summary.items():
        if sk in emitted and isinstance(sv, str):
            bio_check(
                Fraction(sv) == Fraction(str(emitted[sk])),
                "evidence-contradiction",
                f"summary[{sk!r}]={sv!r} != emitted[{sk!r}]={emitted[sk]!r}",
            )
    return True


__all__ = [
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
]
