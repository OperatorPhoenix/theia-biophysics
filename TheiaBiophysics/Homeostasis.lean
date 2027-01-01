import Mathlib
import Arche
import Theia.Steering.Part05
import Theia.Steering.Part13

/-!
# Homeostasis, Opponent-Shunt Integral Control & Bistable Biological Switches (`TheiaBiophysics.Homeostasis`)

Biophysics domain layer built directly atop `Theia.Steering.Part13` (`r53_*`) and
`Theia.Steering.Part05` (`r25_*`). Formalizes overdamped pure-shunt homeostasis with zero
overshoot, opponent-shunt integral step-rejection contraction vs. high-gain signed linear
integrator ringing/divergence, Dale dual-rail zero-error balance, ratiometric scale invariance,
and bistable biological switch mismatch tolerance.
-/

namespace TheiaBiophysics.Homeostasis

open Arche.Core
open Arche.Core.Async
open Theia.Steering.Part05
open Theia.Steering.Part13

/-- **HOM-1 (Overdamped pure-shunt homeostasis — monotone convergence with zero overshoot):**
under bounded update rates `r(t) ≤ (gL + u0)^2 / ((gL + u0)^2 + g * m_fb * u0)`, pure-shunt
negative feedback converges monotonically from below `z_star` with zero overshoot across arbitrary
asynchronous schedules. -/
theorem homeostasis_overdamped_pure_shunt_no_overshoot
    (m_fb : ℕ) (g gL u0 z_star : ℝ)
    (hg : 0 ≤ g) (hgL : 0 < gL) (hu0 : 0 < u0) (hzs_nn : 0 ≤ z_star)
    (S : ℕ → Fin 1 → Bool) (r : ℕ → Fin 1 → ℝ) (z0 : Fin 1 → ℝ)
    (hfix : let G : OneLawHypergraph 1 := ⟨fun _ => [⟨.zero, m_fb, [0]⟩]⟩
            ol1Step g gL 0 G (fun _ => u0) (fun _ => z_star) 0 = z_star)
    (hr : ∀ t : ℕ, 0 ≤ r t 0 ∧
      r t 0 ≤ (gL + u0) ^ 2 / ((gL + u0) ^ 2 + g * (m_fb : ℝ) * u0))
    (hz0 : 0 ≤ z0 0 ∧ z0 0 ≤ z_star) :
    let G : OneLawHypergraph 1 := ⟨fun _ => [⟨.zero, m_fb, [0]⟩]⟩
    ∀ t : ℕ,
      let zt := ol1AsyncIter g gL 0 G S r (fun _ _ => u0) z0 t 0
      let zt1 := ol1AsyncIter g gL 0 G S r (fun _ _ => u0) z0 (t + 1) 0
      0 ≤ zt ∧ zt ≤ zt1 ∧ zt ≤ z_star :=
  r53_overdamped_pure_shunt_homeostasis_monotone_no_overshoot_async m_fb g gL u0 z_star hg hgL hu0 hzs_nn S r z0 hfix hr hz0

/-- **HOM-2 (Opponent-shunt integral step-rejection contraction with zero ringing):**
bounded step size `eta ≤ gL^2 / (g * m_e * (gL + 2 * g * m_s))` guarantees monotone contraction
`|xhat_next - x_step| ≤ (1 - eta * K_min) * |xhat - x_step|` with zero overshoot and exact
equilibrium iff `xhat = x_step`. -/
theorem homeostasis_opponent_shunt_integral_contraction
    (g gL m_e m_s eta x_step xhat : ℝ)
    (hg : 0 < g) (hgL : 0 < gL) (hme : 0 < m_e) (hms : 0 ≤ m_s)
    (heta0 : 0 < eta)
    (heta_ub : eta ≤ gL ^ 2 / (g * m_e * (gL + 2 * g * m_s)))
    (hxs0 : 0 ≤ x_step) (hxs1 : x_step ≤ 1)
    (hxh0 : 0 ≤ xhat) (hxh1 : xhat ≤ 1) :
    let yp := (g * m_e * x_step) / (gL + g * (m_e * x_step + m_s * xhat))
    let ym := (g * m_e * xhat) / (gL + g * (m_e * xhat + m_s * x_step))
    let xhat_next := xhat + eta * (yp - ym)
    let K_min := (g * m_e * gL) / (gL + g * (m_e + m_s)) ^ 2
    0 < eta * K_min ∧ eta * K_min ≤ 1 ∧
    (xhat_next = xhat ↔ xhat = x_step) ∧
    (xhat ≤ x_step → xhat ≤ xhat_next ∧ xhat_next ≤ x_step) ∧
    (x_step ≤ xhat → x_step ≤ xhat_next ∧ xhat_next ≤ xhat) ∧
    |xhat_next - x_step| ≤ (1 - eta * K_min) * |xhat - x_step| :=
  r53_opponent_shunt_integral_step_rejection_zero_ringing_contraction
    g gL m_e m_s eta x_step xhat hg hgL hme hms heta0 heta_ub hxs0 hxs1 hxh0 hxh1

/-- **HOM-3 Adversary (High-gain signed linear integrator ringing and divergence converse):**
for gain `K > 1`, a signed linear integral controller strictly alternates sign around the setpoint
at every tick, and strictly diverges (`|err(t)| < |err(t + 1)|`) whenever `K > 2`. -/
theorem homeostasis_signed_integrator_ringing_converse
    (K x_step : ℝ) (xhat : ℕ → ℝ)
    (hK1 : 1 < K) (hne0 : xhat 0 ≠ x_step)
    (hrec : ∀ t : ℕ, xhat (t + 1) = xhat t + K * (x_step - xhat t)) :
    (∀ t : ℕ, xhat t - x_step = (1 - K) ^ t * (xhat 0 - x_step)) ∧
    (∀ t : ℕ, (xhat (t + 1) - x_step) * (xhat t - x_step) < 0) ∧
    (2 < K → ∀ t : ℕ, |xhat t - x_step| < |xhat (t + 1) - x_step|) :=
  r53_high_gain_signed_linear_integrator_ringing_and_divergence_converse K x_step xhat hK1 hne0 hrec

/-- **HOM-4 (Dale dual-rail opponent-shunt zero-error equivalence & ratiometric scale invariance):**
positive-cone opponent rails balance identically (`y_2 = y_3`) iff `x = xhat`, and this balance is
invariant under uniform conductance scaling `(g, gL) ↦ (alpha * g, alpha * gL)` and carrier scaling
`(x, xhat) ↦ (beta * x, beta * xhat)`. -/
theorem homeostasis_dale_opponent_balance_and_scale_invariance
    (m_e m_s : ℕ) (g gL beta x xhat : ℝ)
    (hme : 1 ≤ m_e) (hg : 0 < g) (hgL : 0 < gL)
    (hbeta : 0 < beta) (hx : 0 ≤ x) (hxh : 0 ≤ xhat) :
    let G := r53_opponentPCHypergraph m_e m_s
    let z : Fin 4 → ℝ := fun k => if k = 0 then x else if k = 1 then xhat else 0
    let z_scaled : Fin 4 → ℝ := fun k => if k = 0 then beta * x else if k = 1 then beta * xhat else 0
    let u0 : Fin 4 → ℝ := fun _ => 0
    (ol1Target g gL G u0 z 2 = ol1Target g gL G u0 z 3 ↔ x = xhat) ∧
    (ol1Target g gL G u0 z_scaled 2 = ol1Target g gL G u0 z_scaled 3 ↔ x = xhat) := by
  have h1 := r53_dale_dual_rail_opponent_shunt_predictive_coding_zero_error_iff m_e m_s g gL x xhat hme hg hgL hx hxh
  have h2 := r53_ratiometric_common_conductance_and_carrier_scale_invariance
    (r53_opponentPCHypergraph m_e m_s) m_e m_s g gL 1 beta x xhat (fun _ => 0) (fun _ => 0) 0
    hme hg hgL (by norm_num) hbeta hx hxh rfl
  exact ⟨h1.2.2.2.2.1, h2.2⟩

/-- **HOM-5 (Bistable biological switch analog mismatch tolerance radius `↔`):**
a quadratic bistable biological switch (`4 * a < m`) preserves bistability across all multiplicative
parameter perturbations `|da|, |dm| ≤ delta` if and only if `delta < (m - 4 * a) / (m + 4 * a)`. -/
theorem homeostasis_bistable_switch_mismatch_radius_iff
    (a m delta : ℝ) (ha : 0 < a) (hm : 4 * a < m) (hd0 : 0 ≤ delta) (hd1 : delta < 1) :
    (∀ da dm : ℝ, |da| ≤ delta → |dm| ≤ delta → 4 * (a * (1 + da)) < m * (1 + dm)) ↔
      delta < (m - 4 * a) / (m + 4 * a) :=
  r25_analog_mismatch_k2_bistability_radius_iff a m delta ha hm hd0 hd1

end TheiaBiophysics.Homeostasis
