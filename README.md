# theia-biophysics

**Kinetic regime tests for pre-genetic autocatalysis, enzyme networks, and divisive biology.**

Qualitative claims about prebiotic polymer persistence, strand complementarity, anti-prion filtering, and physiological homeostasis often depend on the kinetic law assumed underneath. `theia-biophysics` separates unnormalized or hard-clipped toy models from canonical Michaelis–Menten / Hill divisive saturation using exact rational arithmetic, Lean 4 proofs, and fail-closed counterexamples. It also compiles positive-cone divisive dynamics into conserved mass-action enzyme pools and verifies phase thresholds in trophic ecology, simplicial contagion, and homeostasis.

> API signatures, kinetic equations, boundary contracts, and the 39-theorem Lean 4 table live in [REFERENCE.md](REFERENCE.md).

## When Unnormalized and Divisive Models Disagree

Origin-of-life and systems-biology papers often carry persistence conclusions from unbounded monomials or flat hard-clipped curves straight into saturating enzyme kinetics. At coupling gain `g = 3/4`, basal leak `g_L = 1/2`, multiplicity `m = 2`, and starting activity `z = 1/2`, those models give opposite predictions:

| Kinetic Regime | Behavior at `g = 3/4, g_L = 1/2, m = 2, z = 1/2` | Long-Run Outcome |
| :--- | :--- | :--- |
| Hard-clipped saturation | 2-wing polymer diamond drives `2 g^2 = 9/8 >= 1` and clamps at `1.0`. | Locks permanently at `1.0` |
| Canonical divisive normalization | Enzyme occupancy in the denominator gives `F(1/2) = 3/7 < 1/2` (contracts whenever `m g < 4 g_L`). | Decays toward extinction |
| Naive `g m >= 1` rule of thumb | At `g = 3/5`, `g m = 6/5 >= 1`, yet `2 g^2 = 18/25 < 1`. | Fails to lock even under hard clipping |

The same kinetic boundary governs five biophysical settings here. Odd-order strands keep `+Sense / -Antisense` polarity under divisive normalization while pairwise motifs erase it in one tick. Positive-cone dynamics compile with zero quasi-steady-state residual into nonnegative enzyme pools, whereas any negative signed edge requires dual-rail species encoding. Exact rational bounds also separate Holling Type-II destabilization from Type-III prey refuges, simplicial patient-zero extinction, and zero-overshoot opponent-shunt homeostasis from ringing linear integrators.

## Quickstart

```bash
pip install arche-dynamics theia-dynamics theia-biophysics
theia-biophysics demo
```

```python
from fractions import Fraction
import theia_biophysics as tb

# 1. Three-regime separation witness: hard-clip locks at 1 while canonical divisive dynamics decay
sep = tb.certify_overlap_persistence_and_model_separation(
    g=Fraction(3, 4), g_l=Fraction(1, 2), m_arche=2, probe_z=Fraction(1, 2)
)

# 2. Finite N = 11 ring conformer coverage (154/165 static vs. 165/165 breathing; strictly point extent)
z11 = tb.certify_conformer_degree8_z11_point_extent()

# 3. Run all 22 exact-rational biophysical demos (20 positive cases + 2 fail-closed counterexamples)
summary = tb.run_all_biophysics_demos()
print("separated =", sep["models_strictly_separate"], "z11 =", (z11["single_conformer_covered"], z11["two_conformer_covered"]), "demos =", summary["demos_executed"])
```

## Model Assumptions and Finite-Size Scope

Every Lean 4 theorem here governs deterministic discrete-time recurrences and deterministic mass-action or Tikhonov quasi-steady-state equations. They do not claim equivalence to low-copy stochastic chemical master equations (Gillespie noise) or wet-lab experimental validation.

The cyclic ring conformer coverage comparison (`154/165` triples covered by one static degree-8 conformer vs. `165/165` by two breathing conformers) holds at `N = 11` (`point` extent) and is never extrapolated to other ring sizes without proof. In enzyme compilation, nonnegative competitive-inhibition pools realize every positive-cone hypergraph with zero steady-state residual; negative signed edges require dual-rail species encoding and fail closed on a single rail.

Pre-genetic reconciliation laws are newly formalized here alongside domain-packaged divisive laws from ecology, contagion, homeostasis, and mass-action CRNs. All checks run in exact `fractions.Fraction` arithmetic with zero `sorry` in Lean 4; see [REFERENCE.md](REFERENCE.md) for the full 39-theorem table and boundary IDs.

## Shared Structure Across Repositories

Competitive enzyme occupancy puts total load in the denominator, which sets extinction thresholds in prebiotic replication and stops overshoot in physiological homeostasis. That denominator structure reappears in ratiometric analog dividers, non-invasive control barriers, and tipping-point models of organizations.

- Companion manuscript `P07C` (*Three-Regime Pre-Genetic Autocatalysis Reconciliation and Exact Mass-Action Divisive Biophysics in Lean 4*) in [OperatorPhoenix/open-library](https://github.com/OperatorPhoenix/open-library)
- Upstream foundations: [arche-dynamics](https://github.com/OperatorPhoenix/arche-dynamics) and [theia](https://github.com/OperatorPhoenix/theia) (`pip install theia-dynamics`)
- Adjacent repositories: [theia-algorithms](https://github.com/OperatorPhoenix/theia-algorithms), [physis](https://github.com/OperatorPhoenix/physis), and [theia-communities](https://github.com/OperatorPhoenix/theia-communities)
- Technical specification and license: [REFERENCE.md](REFERENCE.md), `MITNC-1.1` (`LicenseRef-MITNC-1.1`; see `LICENSE` and `CITATION.cff`)
