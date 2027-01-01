import Mathlib
import Arche
import Theia.Steering.Part11

/-!
# Contagion & Epidemic Containment Thresholds (`TheiaBiophysics.Contagion`)

Biophysics domain layer built directly atop `Theia.Steering.Part11` (`r47_*`). Formalizes
order-1 dyadic transcritical contagion (`R_0 = M1 / a`), order-2 simplicial backward bifurcation
and critical mass, single patient-zero one-tick extinction in simplicial contagion, critical
quarantine shunt eradication budgets, and zero-collateral surgical cordon sanitaire.
-/

namespace TheiaBiophysics.Contagion

open Arche.Core
open Theia.Steering.Part11

/-- **CON-1 (Order-1 dyadic contagion transcritical threshold `R_0 = M1 / a`):**
for `M1 ≤ a` (`R_0 ≤ 1`), every positive prevalence strictly decays; for `a < M1` (`R_0 > 1`),
there is a unique attracting endemic equilibrium `z_end = 1 - a / M1 ∈ (0, 1)`. -/
theorem contagion_order1_transcritical_threshold
    (a M1 : ℝ) (ha : 0 < a) (hM1 : 0 < M1) :
    let F1 := fun z => (M1 * z) / (a + M1 * z)
    (M1 ≤ a → ∀ z : ℝ, 0 < z → F1 z < z) ∧
    (a < M1 →
      let z_end := 1 - a / M1
      0 < z_end ∧ z_end < 1 ∧ F1 z_end = z_end ∧
      (∀ z : ℝ, 0 < z → z < z_end → z < F1 z) ∧
      (∀ z : ℝ, z_end < z → F1 z < z)) :=
  r47_order1_dyadic_contagion_transcritical_threshold_iff a M1 ha hM1

/-- **CON-2 (Simplicial order-2 backward bifurcation & critical invasion mass):**
when `4 * a < M2`, simplicial order-2 contagion exhibits bistability with an unstable critical-mass
threshold `z_minus ∈ (0, 1/2)` and a stable endemic state `z_plus ∈ (1/2, 1)`. -/
theorem contagion_simplicial_order2_critical_mass
    (a M2 : ℝ) (ha : 0 < a) (hM2 : 4 * a < M2) :
    let F2 := fun z => (M2 * z ^ 2) / (a + M2 * z ^ 2)
    let disc := 1 - 4 * a / M2
    let z_minus := (1 - Real.sqrt disc) / 2
    let z_plus := (1 + Real.sqrt disc) / 2
    0 < z_minus ∧ z_minus < 1 / 2 ∧ 1 / 2 < z_plus ∧ z_plus < 1 ∧
    F2 z_minus = z_minus ∧ F2 z_plus = z_plus ∧
    (∀ z : ℝ, 0 < z → z < z_minus → F2 z < z) ∧
    (∀ z : ℝ, z_minus < z → z < z_plus → z < F2 z ∧ F2 z < z_plus) :=
  r47_simplicial_order2_backward_bifurcation_bistability_and_critical_mass a M2 ha hM2

/-- **CON-3 (Single patient-zero one-tick global extinction in simplicial contagion):**
if every non-shunt transmission hyperedge requires at least 2 distinct infected factors, an initial
single patient-zero state collapses identically to `0` across the entire network in 1 tick. -/
theorem contagion_simplicial_patient_zero_extinction
    {N : ℕ} (G : OneLawHypergraph N) (g gL tau : ℝ) (htau : 0 ≤ tau)
    (z : Fin N → ℝ) (p0 : Fin N)
    (hsimp : ∀ i : Fin N, ∀ e ∈ G.incoming i, e.sign ≠ TermSign.zero → 2 ≤ e.factors.toFinset.card)
    (hsingle : ∀ j : Fin N, j ≠ p0 → z j = 0) :
    ∀ i : Fin N, ol1Step g gL tau G (fun _ => 0) z i = 0 :=
  r47_simplicial_single_patient_zero_one_tick_global_extinction G g gL tau htau z p0 hsimp hsingle

/-- **CON-4 (Critical quarantine shunt budget eradication theorem `↔`):**
an endemic order-2 outbreak (`4 * a < M2`) is globally contracted at uniform rate `rho < 1`
whenever quarantine shunt multiplicity exceeds `(M2 / 4 - a) / z_Q`. -/
theorem contagion_critical_quarantine_shunt_eradication
    (a M2 z_Q : ℝ) (m_quar : ℕ) (z : ℝ)
    (ha : 0 < a) (hM2 : 4 * a < M2) (hzQ : 0 < z_Q) (hz : 0 ≤ z) :
    ((M2 / 4 - a) / z_Q < (m_quar : ℝ) ↔ M2 / 4 < a + (m_quar : ℝ) * z_Q) ∧
    ((M2 / 4 - a) / z_Q < (m_quar : ℝ) →
      let rho := Real.sqrt (M2 / (4 * (a + (m_quar : ℝ) * z_Q)))
      rho < 1 ∧ (M2 * z ^ 2) / (a + (m_quar : ℝ) * z_Q + M2 * z ^ 2) ≤ rho * z) :=
  r47_critical_quarantine_shunt_budget_eradicates_endemic_outbreak_iff a M2 z_Q m_quar z ha hM2 hzQ hz

/-- **CON-5 (All-time monotone trajectory suppression under pure-shunt quarantine):**
appending pure-shunt quarantine edges (`sign = .zero`) monotonically suppresses infection prevalence
at every node and every tick `t : ℕ` relative to the unquarantined baseline. -/
theorem contagion_quarantine_all_time_suppression
    {N : ℕ} (G_raw : OneLawHypergraph N) (quar : Fin N → List (OneLawTerm N))
    (g gL tau : ℝ) (hg : 0 ≤ g) (hgL : 0 < gL) (htau : 0 ≤ tau)
    (hexc : ∀ i : Fin N, ∀ e ∈ G_raw.incoming i, e.sign = TermSign.pos)
    (hquar : ∀ i : Fin N, ∀ e ∈ quar i, e.sign = TermSign.zero)
    (u : ℕ → Fin N → ℝ) (z0 : Fin N → ℝ)
    (hu : ∀ t i, 0 ≤ u t i) (hz0 : ∀ i, 0 ≤ z0 i) :
    let G_quar : OneLawHypergraph N := ⟨fun i => quar i ++ G_raw.incoming i⟩
    ∀ (t : ℕ) (i : Fin N),
      0 ≤ ol1Iter g gL tau G_quar u z0 t i ∧
      ol1Iter g gL tau G_quar u z0 t i ≤ ol1Iter g gL tau G_raw u z0 t i :=
  r47_quarantine_shunt_all_time_monotone_trajectory_suppression G_raw quar g gL tau hg hgL htau hexc hquar u z0 hu hz0

end TheiaBiophysics.Contagion
