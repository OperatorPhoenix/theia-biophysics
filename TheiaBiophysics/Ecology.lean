import Mathlib
import Arche
import Theia.Steering.Part12

/-!
# Ecological Trophic Interactions, Holling Functional Responses & Keystone Predation (`TheiaBiophysics.Ecology`)

Biophysics domain layer built directly atop `Theia.Steering.Part12` (`r49_*`). Formalizes the
exact isomorphism between divisive hypergraph order `k ∈ {1, 2}` and Holling Type II / Type III
functional responses, low-density prey refuge dichotomy, Gause competitive exclusion, order-3
keystone predator permanence, and overharvesting extinction thresholds.
-/

namespace TheiaBiophysics.Ecology

open Arche.Core
open Theia.Steering.Part12

/-- **ECO-1 (Exact Holling Type II / Type III functional-response isomorphism):**
a single positive hyperedge of arity `k` (`k = 1` Type II, `k = 2` Type III) reproduces the exact
Holling functional response `(alpha * z^k) / (1 + alpha * z^k)` with `alpha = g * m / gL`. -/
theorem ecology_holling_functional_response_isomorphism
    {N : ℕ} (g gL : ℝ) (hg : 0 ≤ g) (hgL : 0 < gL) (m k : ℕ) (pred prey : Fin N)
    (u z : Fin N → ℝ) (hu : u pred = 0) (hz : 0 ≤ z prey) :
    let e_feed : OneLawTerm N := ⟨TermSign.pos, m, List.replicate k prey⟩
    let G_holling : OneLawHypergraph N := ⟨fun i => if i = pred then [e_feed] else []⟩
    let alpha := (g * (m : ℝ)) / gL
    ol1Target g gL G_holling u z pred =
      (alpha * (z prey) ^ k) / (1 + alpha * (z prey) ^ k) :=
  r49_one_law_exact_holling_type2_type3_functional_response_isomorphism g gL hg hgL m k pred prey u z hu hz

/-- **ECO-2 (Holling Type II vs. Type III low-density prey refuge dichotomy):**
under Type II (`k = 1`), per-capita predation rate increases monotonically as prey density falls
toward `0` (destabilizing rare prey), whereas under Type III (`k = 2`), per-capita predation falls
to `0` at low density (`n1 * n2 < 1 / alpha → pc2 n1 < pc2 n2`) and stays bounded by `√alpha / 2`. -/
theorem ecology_holling_type2_vs_type3_prey_refuge
    (alpha n1 n2 : ℝ) (ha : 0 < alpha) (hn1 : 0 < n1) (h12 : n1 < n2) :
    let pc1 := fun n => ((alpha * n) / (1 + alpha * n)) / n
    let pc2 := fun n => ((alpha * n ^ 2) / (1 + alpha * n ^ 2)) / n
    pc1 n2 < pc1 n1 ∧ pc1 n1 < alpha ∧
    (n1 * n2 < 1 / alpha → pc2 n1 < pc2 n2) ∧
    pc2 n1 ≤ Real.sqrt alpha / 2 :=
  r49_holling_type2_vs_type3_low_density_prey_refuge_dichotomy alpha n1 n2 ha hn1 h12

/-- **ECO-3 (Gause competitive exclusion via quadratic dominance):**
under symmetric quadratic self-reinforcement `m` and strong cross-inhibition `c_cr ≥ m * (z_s + z_w)`,
the dominant competitor amplifies its ratio at least quadratically `(z_s / z_w)^2 ≤ F_s / F_w`
while the weaker competitor strictly declines whenever `m * z_w * (1 - z_w) < a + c_cr * z_s`. -/
theorem ecology_gause_competitive_exclusion
    (a m c_cr z_s z_w : ℝ)
    (ha : 0 < a) (hm : 0 < m) (hcr : m * (z_s + z_w) ≤ c_cr)
    (hzw : 0 < z_w) (hzsw : z_w < z_s) :
    let F_s := (m * z_s ^ 2) / (a + m * z_s ^ 2 + c_cr * z_w)
    let F_w := (m * z_w ^ 2) / (a + m * z_w ^ 2 + c_cr * z_s)
    (z_s / z_w) ^ 2 ≤ F_s / F_w ∧
    (m * z_w * (1 - z_w) < a + c_cr * z_s → F_w < z_w) :=
  r49_k2_unpartitioned_gause_competitive_exclusion_quadratic_dominance a m c_cr z_s z_w ha hm hcr hzw hzsw

/-- **ECO-4 (Order-3 keystone predator switching guarantees invasion permanence & upper cap):**
a frequency-dependent cubic predation shunt `d_key * z_P * z^2` permits rare-species invasion
(`z_i ≤ F(z_P1, z_i)` for `z_i ≤ z_inv`), monotonically suppresses abundant prey under increased
predation (`F(z_P2, z_i) < F(z_P1, z_i)`), and keeps prey strictly `< 1`. -/
theorem ecology_keystone_predator_invasion_permanence
    (a C m_i d_key z_P1 z_P2 z_i z_inv : ℝ)
    (ha : 0 < a) (hC : 0 ≤ C) (hgrow : a + C < m_i)
    (hdk : 0 < d_key) (hP1 : 0 ≤ z_P1) (hP12 : z_P1 < z_P2)
    (hzi_pos : 0 < z_i)
    (hinv_bound : z_inv * (m_i + d_key * z_P1 * z_inv) ≤ m_i - (a + C)) :
    let F := fun zP z => (m_i * z) / (a + C + m_i * z + d_key * zP * z ^ 2)
    (z_i ≤ z_inv → z_i ≤ F z_P1 z_i) ∧ F z_P2 z_i < F z_P1 z_i ∧ F z_P1 z_i < 1 :=
  r49_order3_keystone_predator_switching_invasion_permanence_and_cap
    a C m_i d_key z_P1 z_P2 z_i z_inv ha hC hgrow hdk hP1 hP12 hzi_pos hinv_bound

/-- **ECO-5 (Overharvesting shunt global extinction threshold):**
when total harvest + leak shunting satisfies `m ≤ a + H`, `z = 0` is the unique nonnegative fixed
point and every positive population strictly declines (`F(z) < z`). -/
theorem ecology_overharvesting_global_extinction
    (a H m tau : ℝ) (ha : 0 < a) (hH : 0 ≤ H) (hm0 : 0 ≤ m) (htau : 0 ≤ tau)
    (hover : m ≤ a + H) :
    let F := fun z => shrinkTau tau ((m * z) / (a + H + m * z))
    F 0 = 0 ∧ (∀ z : ℝ, 0 < z → F z < z) ∧ (∀ z : ℝ, 0 ≤ z → (F z = z ↔ z = 0)) :=
  r49_overharvesting_shunt_global_extinction_threshold a H m tau ha hH hm0 htau hover

end TheiaBiophysics.Ecology
