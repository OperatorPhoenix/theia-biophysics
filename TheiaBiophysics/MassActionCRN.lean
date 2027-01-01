import Mathlib
import Arche
import Theia.Steering.Part05

/-!
# Mass-Action Chemical Reaction Network Compilation (`TheiaBiophysics.MassActionCRN`)

Biophysics domain layer built directly atop `Theia.Steering.Part05` (`r23_*`). Provides
biophysical mass-action conservation, QSS exact equivalence, signed-edge obstruction,
Tikhonov QSS tracking error, and linear species/reaction scaling specializations.
-/

namespace TheiaBiophysics.MassActionCRN

open Arche.Core
open Theia.Steering.Part05

/-- **CRN-1 (Canonical positive-cone mass-action QSS conservation and exact `ol1Target` equivalence):**
for any positive-cone hypergraph (`e.sign ∈ {.pos, .zero}`), total enzyme fraction is conserved
(`E_free + E_cat + E_inh = 1`), every complex concentration is nonnegative, and catalytic complex
fraction equals `ol1Target` identically (`0` QSS residual). -/
theorem crn_positive_cone_qss_conservation_and_target
    {N : ℕ} (G : OneLawHypergraph N) (g gL : ℝ) (u z : Fin N → ℝ) (i : Fin N)
    (hg : 0 < g) (hgL : 0 < gL) (hu : 0 ≤ u i) (hz : ∀ j, 0 ≤ z j)
    (hpos : ∀ e ∈ G.incoming i, e.sign = .pos ∨ e.sign = .zero) :
    let den := gL + u i + g * G.denomSum z i
    let E_free := gL / den
    let E_u := (u i / gL) * E_free
    let C : OneLawTerm N → ℝ := fun e => (g * (e.mult : ℝ) * e.evalProd z / gL) * E_free
    let E_cat := E_u + ((G.incoming i).map fun e => if e.sign = .pos then C e else 0).sum
    let E_inh := ((G.incoming i).map fun e => if e.sign = .zero then C e else 0).sum
    0 < E_free ∧ E_free + E_cat + E_inh = 1 ∧ 0 ≤ E_cat ∧ E_cat < 1 ∧
      E_cat = ol1Target g gL G u z i := by
  have h := r23_positive_cone_ol1_exact_mass_action_qss_equivalence G g gL u z i hg hgL hu hz hpos
  dsimp only at h ⊢
  rcases h with ⟨hEfree, hEu, hC, hSum, _hEuEq, _hCEq, hTarget⟩
  have hEcat_nn : 0 ≤ (u i / gL) * (gL / (gL + u i + g * G.denomSum z i)) +
      ((G.incoming i).map fun e =>
        if e.sign = .pos then (g * (e.mult : ℝ) * e.evalProd z / gL) *
          (gL / (gL + u i + g * G.denomSum z i)) else 0).sum := by
    have hsum_nn : 0 ≤ ((G.incoming i).map fun e =>
        if e.sign = .pos then (g * (e.mult : ℝ) * e.evalProd z / gL) *
          (gL / (gL + u i + g * G.denomSum z i)) else 0).sum := by
      apply List.sum_nonneg
      intro x hx
      rcases List.mem_map.mp hx with ⟨e, he, rfl⟩
      split_ifs
      · exact hC e he
      · exact le_refl 0
    linarith
  have hEinh_nn : 0 ≤ ((G.incoming i).map fun e =>
      if e.sign = .zero then (g * (e.mult : ℝ) * e.evalProd z / gL) *
        (gL / (gL + u i + g * G.denomSum z i)) else 0).sum := by
    apply List.sum_nonneg
    intro x hx
    rcases List.mem_map.mp hx with ⟨e, he, rfl⟩
    split_ifs
    · exact hC e he
    · exact le_refl 0
  exact ⟨hEfree, hSum, hEcat_nn, by linarith, hTarget⟩

/-- **CRN-2 (Signed-edge mass-action unrealizability obstruction):**
any node with negative net numerator `u_i + g * S_i < 0` has strictly negative `ol1Target`,
making exact realization by any nonnegative catalytic enzyme fraction `E_cat ≥ 0` impossible. -/
theorem crn_signed_edge_unrealizable_by_nonneg_enzyme
    {N : ℕ} (G : OneLawHypergraph N) (g gL : ℝ) (u z : Fin N → ℝ) (i : Fin N)
    (hg : 0 < g) (hgL : 0 < gL) (hneg : u i + g * G.signedSum z i < 0) :
    ol1Target g gL G u z i < 0 ∧ ∀ E_cat : ℝ, 0 ≤ E_cat → E_cat ≠ ol1Target g gL G u z i :=
  r23_signed_edge_breaks_nonneg_enzyme_fraction G g gL u z i hg hgL hneg

/-- **CRN-3 (Tikhonov fast-enzyme QSS tracking envelope):**
if fast enzyme equilibration satisfies residual bounds `eps * Mf` and `eps * Mc`, catalytic
fraction deviation from the exact divisive target `E_star` is bounded linearly in `eps / gL`. -/
theorem crn_tikhonov_qss_tracking_bound
    (g gL u S D eps Mf Mc E_free E_cat : ℝ)
    (hg : 0 < g) (hgL : 0 < gL) (hu : 0 ≤ u) (hS : 0 ≤ S) (hSD : S ≤ D)
    (heps : 0 < eps) (hMf : 0 ≤ Mf) (hMc : 0 ≤ Mc)
    (hfree : |((gL + u + g * D) * E_free - gL)| ≤ eps * Mf)
    (hcat : |gL * E_cat - (u + g * S) * E_free| ≤ eps * Mc) :
    let E_star := (u + g * S) / (gL + u + g * D)
    |E_cat - E_star| ≤ (eps / gL) * (Mc + E_star * Mf) ∧
    |E_cat - E_star| ≤ (eps / gL) * (Mc + Mf) :=
  r23_mass_action_tikhonov_qss_tracking_error_bound g gL u S D eps Mf Mc E_free E_cat
    hg hgL hu hS hSD heps hMf hMc hfree hcat

/-- **CRN-4 (Linear species & elementary reaction complexity for bounded-degree networks):**
compiling an `N`-node positive-cone hypergraph of max in-degree `d_max` produces at most
`(3 + d_max) * N` chemical species and `(4 + 3 * d_max) * N` elementary mass-action reactions. -/
theorem crn_linear_species_and_reaction_complexity
    {N : ℕ} (G : OneLawHypergraph N) (N_ext d_max : ℕ)
    (hNext : N_ext ≤ N)
    (hpos : ∀ (i : Fin N), ∀ e ∈ G.incoming i, e.sign = .pos ∨ e.sign = .zero)
    (hdeg : ∀ (i : Fin N), (G.incoming i).length ≤ d_max) :
    let E_tot := Finset.univ.sum (fun i : Fin N => (G.incoming i).length)
    let E_pos := Finset.univ.sum (fun i : Fin N => ((G.incoming i).filter (fun e => decide (e.sign = .pos))).length)
    let E_zero := Finset.univ.sum (fun i : Fin N => ((G.incoming i).filter (fun e => decide (e.sign = .zero))).length)
    E_pos + E_zero = E_tot ∧
    2 * N + N_ext + E_tot ≤ (3 + d_max) * N ∧
    N + 3 * N_ext + 3 * E_pos + 2 * E_zero ≤ (4 + 3 * d_max) * N :=
  r23_crn_species_and_reaction_count_exact_linear_bound G N_ext d_max hNext hpos hdeg

end TheiaBiophysics.MassActionCRN
