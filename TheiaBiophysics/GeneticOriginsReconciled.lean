import Mathlib
import Arche

/-!
# Reconciled Pre-Genetic Heredity Laws & Three-Model Dynamical Separation (`TheiaBiophysics.GeneticOriginsReconciled`)

Surgically reconciled and tightened formalization of the nine pre-genetic heredity laws together
with explicit formal theorems separating three distinct dynamical model classes:

  (i) **Unnormalized monomial dynamics** (`y_mono = g * S`),
 (ii) **Hard-clipped recurrences** (`z_clip = max (-1) (min 1 (g * S))`), and
(iii) **Canonical divisive `ARCHĒ` dynamics** (`ol1Step(g, g_L, tau, u, S, D) = shrink_tau((u + g * S) / (g_L + |u| + g * D))`).

Key reconciliations relative to the archived monomial/hard-clip draft:
- **Law 1A (`topologicalPersistence_overlap_bifurcation`):** removed the unused `g ≤ 1` premise in
  the hard-clip saturation conjunct (`0` unused binders).
- **Law 5 (`thermalSolubility_antiPrion_filter`):** replaced unused `dPrion`/`hPrion` placeholders
  with a genuine dynamical trajectory proof that the hard-clipped `dPrion`-wing recurrence
  `hardClipPrionStep dPrion gWarm` stays identically locked at `1` for every tick `T : ℕ`.
- **Law 6 (`isothermalChiralHelicase_saturated_threshold_iff` and
  `isothermalChiralHelicase_unsaturated_threshold_iff`):** eliminated the circular assumption of
  the unzipping inequality and the unused `c > 0` binder, deriving exact `↔` chiral coupling
  thresholds in both saturated (`1 ≤ G * c`) and unsaturated (`0 < G * c ≤ 1`) regimes.
- **Finite `N = 11` point extent (`conformerDegree8_Z11_exact_154_and_twoConformer_165`):**
  preserved strictly at finite `point` extent on `ℤ/11ℤ` (`154 / 165` vs. `165 / 165`); no claim
  is made for arbitrary `N ≠ 11`.
- **Three-model separation theorems (§9):** formal proofs showing exactly which laws transfer
  verbatim to canonical divisive `ARCHĒ` (odd-order parity equivariance, destructive wing reset
  with shunting impedance bonus, exit-tunnel flux ratio) and where monomial/hard-clipped dynamics
  strictly diverge from canonical divisive `ARCHĒ` (2-wing diamond collapse at `m * g < 4 * g_L`,
  strict `|y| < 1` boundedness vs. unbounded monomial drive, and canonical `m = 6` vs. `m = 8`
  `d_shunt = 1/4` anti-prion filtering).

All declarations rest strictly on `[propext, Classical.choice, Quot.sound]` (`0 sorry`).
-/

namespace TheiaBiophysics.GeneticOriginsReconciled

/-- Symmetric hard-clip nonlinearity `clip_{[-1, 1]}(x) = max (-1) (min 1 x)`. -/
def hardClip (x : ℝ) : ℝ := max (-1 : ℝ) (min 1 x)

/-- One tick of the hard-clipped `dPrion`-wing warm prion recurrence `z ↦ hardClip(dPrion * gWarm^2 * z)`. -/
def hardClipPrionStep (dPrion : ℕ) (gWarm : ℝ) (z : ℝ) : ℝ :=
  hardClip ((dPrion : ℝ) * gWarm ^ 2 * z)

/-- Canonical `ARCHĒ` symmetric quiet-floor shrinkage `shrink_tau(y)`. -/
noncomputable def shrinkTauReal (tau y : ℝ) : ℝ :=
  if tau < y then y - tau else if y < -tau then y + tau else 0

/-! ## §1. Law 1 — Topological Persistence Bifurcation & Coherent Wing-Interference Reset -/

/-- **Law 1A (Tightened `1/√2 < g < 1` overlap persistence bifurcation — hard-clip model):**
for `g > 0`, isolated degree-1 wires are contractive (`g^2 < 1`) while 2-triple shared-chord
diamonds are supercritical (`1 < 2 * g^2`) if and only if `1 / √2 < g ∧ g < 1`; whenever
`1 ≤ 2 * g^2`, the hard-clipped chord response `hardClip (g * (g + g))` locks at exact `1`. -/
theorem topologicalPersistence_overlap_bifurcation (g : ℝ) (hg : 0 < g) :
    (g ^ 2 < 1 ∧ 1 < 2 * g ^ 2 ↔ 1 / Real.sqrt 2 < g ∧ g < 1) ∧
    (1 ≤ 2 * g ^ 2 → hardClip (g * (g + g)) = 1) := by
  have hs2_pos : 0 < Real.sqrt 2 := Real.sqrt_pos.mpr (by norm_num)
  have hs2_sq : Real.sqrt 2 ^ 2 = 2 := Real.sq_sqrt (by norm_num)
  have hs2_ne : Real.sqrt 2 ≠ 0 := ne_of_gt hs2_pos
  constructor
  · constructor
    · rintro ⟨h1, h2⟩
      constructor
      · by_contra hle
        have hle' : g ≤ 1 / Real.sqrt 2 := le_of_not_gt hle
        have hmul : g * Real.sqrt 2 ≤ (1 / Real.sqrt 2) * Real.sqrt 2 :=
          mul_le_mul_of_nonneg_right hle' (le_of_lt hs2_pos)
        rw [one_div_mul_cancel hs2_ne] at hmul
        have hpos : 0 < g * Real.sqrt 2 := mul_pos hg hs2_pos
        have hsq : (g * Real.sqrt 2) ^ 2 ≤ 1 := by nlinarith
        have hexp : (g * Real.sqrt 2) ^ 2 = 2 * g ^ 2 := by
          calc
            (g * Real.sqrt 2) ^ 2 = g ^ 2 * Real.sqrt 2 ^ 2 := by ring
            _ = 2 * g ^ 2 := by rw [hs2_sq]; ring
        linarith
      · by_contra hge
        have hge' : 1 ≤ g := le_of_not_gt hge
        nlinarith
    · rintro ⟨hlo, hhi⟩
      constructor
      · nlinarith
      · have hmul : (1 / Real.sqrt 2) * Real.sqrt 2 < g * Real.sqrt 2 :=
          mul_lt_mul_of_pos_right hlo hs2_pos
        rw [one_div_mul_cancel hs2_ne] at hmul
        have hsq : 1 < (g * Real.sqrt 2) ^ 2 := by nlinarith
        have hexp : (g * Real.sqrt 2) ^ 2 = 2 * g ^ 2 := by
          calc
            (g * Real.sqrt 2) ^ 2 = g ^ 2 * Real.sqrt 2 ^ 2 := by ring
            _ = 2 * g ^ 2 := by rw [hs2_sq]; ring
        linarith
  · intro hge
    unfold hardClip
    have hprod : 1 ≤ g * (g + g) := by nlinarith
    rw [min_eq_left hprod, max_eq_right (by norm_num : (-1 : ℝ) ≤ 1)]

/-- **Law 1B (Coherent destructive wing-interference reset):** opposing wing states `w2 = -w1`
annihilate net restoring torque on both shared chord sites `{a, b}` identically without weight
plasticity, whereas aligned wings `w2 = w1 ≠ 0` produce nonzero reinforcement. -/
theorem destructiveWingInterference_exact_zero_reset (g a b w1 : ℝ) :
    g * (b * w1 + b * (-w1)) = 0 ∧
    g * (a * w1 + a * (-w1)) = 0 ∧
    (g ≠ 0 → b ≠ 0 → w1 ≠ 0 → g * (b * w1 + b * w1) ≠ 0) := by
  refine ⟨by ring, by ring, ?_⟩
  intro hg hb hw1
  have h2 : g * (b * w1 + b * w1) = 2 * g * b * w1 := by ring
  rw [h2]
  exact mul_ne_zero (mul_ne_zero (mul_ne_zero (by norm_num) hg) hb) hw1

/-! ## §2. Laws 2 & 4 — Multi-Wing Ghost Cliff & Finite `N = 11` Degree-8 Conformer Coverage (`extent = point`) -/

/-- **Law 4A (Multi-wing ghost-triple quadratic explosion):** `m` wings sharing an excited chord
generate `2 * (m * (m - 1) / 2) = m * (m - 1)` chord-wing-wing ghost triples, vanishing iff `m ≤ 1`
and reaching `≥ 12` spurious welds per chord once `m ≥ 4`. -/
theorem multiWing_ghostTriple_quadratic_explosion (m : ℕ) :
    (2 * (m * (m - 1) / 2) = 0 ↔ m ≤ 1) ∧ (4 ≤ m → 12 ≤ m * (m - 1)) := by
  constructor
  · rcases m with _ | _ | k
    · simp
    · simp
    · constructor
      · intro h
        have hsub : k + 1 + 1 - 1 = k + 1 := by omega
        have h' : 2 * ((k + 2) * (k + 1) / 2) = 0 := by simpa [hsub] using h
        have hpos : 0 < (k + 2) * (k + 1) / 2 := Nat.div_pos (by nlinarith) (by norm_num)
        omega
      · intro h
        omega
  · intro hm
    obtain ⟨d, rfl⟩ : ∃ d, m = d + 4 := ⟨m - 4, by omega⟩
    have hsub : d + 4 - 1 = d + 3 := by omega
    rw [hsub]
    nlinarith

/-- Symmetric circular ring distance in `{1, .., 5}` between `u` and `v` on `ℤ/11ℤ`. -/
def ringDist11 (u v : ℕ) : ℕ :=
  let d := if u < v then v - u else u - v
  if d ≤ 5 then d else 11 - d

/-- Two distinct sites `u, v ∈ {0, .., 10}` are adjacent in the 4-offset `1D` helical conformer
`(o1, o2, o3, o4)` on `ℤ/11ℤ`. -/
def helicalAdj11 (o1 o2 o3 o4 u v : ℕ) : Bool :=
  (u != v) &&
    let r := ringDist11 u v
    (r == o1 || r == o2 || r == o3 || r == o4)

/-- A 3-subset `{a, b, c}` contains a 2-hop wedge in helical conformer `(o1, o2, o3, o4)` on `ℤ/11ℤ`. -/
def hasTwoHopWedge11 (o1 o2 o3 o4 a b c : ℕ) : Bool :=
  (helicalAdj11 o1 o2 o3 o4 a b && helicalAdj11 o1 o2 o3 o4 a c) ||
  (helicalAdj11 o1 o2 o3 o4 b a && helicalAdj11 o1 o2 o3 o4 b c) ||
  (helicalAdj11 o1 o2 o3 o4 c a && helicalAdj11 o1 o2 o3 o4 c b)

/-- Right-nested finite sum `∑_{i < n} f i` with bounded kernel WHNF depth `O(n)`. -/
def sumUpTo : ℕ → (ℕ → ℕ) → ℕ
  | 0, _ => 0
  | n + 1, f => f n + sumUpTo n f

/-- Count strictly ordered 3-subsets `0 ≤ a < b < c < 11` satisfying `p`. -/
def countTriples11 (p : ℕ → ℕ → ℕ → Bool) : ℕ :=
  sumUpTo 11 fun a =>
    sumUpTo 11 fun b =>
      if a < b then
        sumUpTo 11 fun c =>
          if b < c && p a b c then 1 else 0
      else 0

/-- **Law 2B (`extent: point`, strictly finite `N = 11` instance on `ℤ/11ℤ`):**
among all `165` strictly ordered 3-subsets of `{0, .., 10}`, a single static degree-8 conformer
`{1, 2, 4, 5}` covers exact `154` triples (`14 / 15`, missing the `11` equilateral distance-3
triangles), whereas two breathing conformers `{1, 2, 4, 5}` and `{1, 2, 3, 4}` cover all
`165 / 165` triples. Scope boundary: proved strictly for `N = 11` (`point` extent). -/
theorem conformerDegree8_Z11_exact_154_and_twoConformer_165 :
    countTriples11 (fun _ _ _ => true) = 165 ∧
    countTriples11 (hasTwoHopWedge11 1 2 4 5) = 154 ∧
    countTriples11 (fun a b c =>
      hasTwoHopWedge11 1 2 4 5 a b c || hasTwoHopWedge11 1 2 3 4 a b c) = 165 := by
  decide

/-! ## §3. Law 3 — Odd-Order Complementary Parity Alternation (`+Sense ↔ -Antisense`) -/

/-- **Law 3A (Odd-order complementary parity duality & 1-step transcriptional asymmetry):**
under complementary pairing `z ↦ -z`, any odd-cardinality hyperedge product inverts sign while
4-hop `AB` relational polarity is invariant (`(-w)^4 = w^4`), 5-port wing consistency flips parity,
and `-Antisense` templates transcribe `+Sense` workers in one complementary step (`-(-w) = w`). -/
theorem oddOrder_complementaryParity_duality {α : Type} [DecidableEq α]
    (e : Finset α) (z : α → ℝ) (hOdd : Odd e.card) :
    (∏ i ∈ e, (-z i)) = -(∏ i ∈ e, z i) ∧
    ∀ w a0 a1 a2 b0 b1 x : ℝ,
      (-w) ^ 4 * (a0 * a1 * b0 * b1 * x) = w ^ 4 * (a0 * a1 * b0 * b1 * x) ∧
      ((-w) * (a0 * a1) = a2 ↔ w * (a0 * a1) = -a2) ∧
      -(-w) = w := by
  constructor
  · have hmul : (∏ i ∈ e, (-z i)) = (∏ _i ∈ e, (-1 : ℝ)) * (∏ i ∈ e, z i) := by
      rw [← Finset.prod_mul_distrib]
      refine Finset.prod_congr rfl ?_
      intro i _hi
      ring
    rw [hmul, Finset.prod_const]
    rcases hOdd with ⟨k, hk⟩
    rw [hk, pow_add, pow_mul]
    norm_num
  · intro w a0 a1 a2 b0 b1 x
    refine ⟨by ring, ?_, by ring⟩
    constructor <;> intro h <;> linarith

/-- **Law 3B Adversary (Even-order pairwise coupling loses `+Sense / -Antisense` strand polarity):**
for any even-cardinality hyperedge (such as pairwise `k = 2`), anti-aligned pairing `z ↦ -z` leaves
the co-activity product unchanged (`+∏ z_i`), erasing sense-vs-antisense strand distinction. -/
theorem evenOrder_pairwise_loses_strandPolarity {α : Type} [DecidableEq α]
    (e : Finset α) (z : α → ℝ) (hEven : Even e.card) :
    (∏ i ∈ e, (-z i)) = (∏ i ∈ e, z i) := by
  have hmul : (∏ i ∈ e, (-z i)) = (∏ _i ∈ e, (-1 : ℝ)) * (∏ i ∈ e, z i) := by
    rw [← Finset.prod_mul_distrib]
    refine Finset.prod_congr rfl ?_
    intro i _hi
    ring
  rw [hmul, Finset.prod_const]
  rcases hEven with ⟨k, hk⟩
  have h2k : k + k = 2 * k := by ring
  rw [hk, h2k, pow_mul]
  norm_num

/-! ## §4. Law 5 (Tightened) — Thermal Denaturation Solubility Anti-Prion Filter -/

/-- **Law 5 (Tightened thermal solubility anti-prion filter — hard-clipped trajectory proof):**
a poised diamond with `2 * gWarm^2 < 1` melts below any occlusion threshold `θ_occ ∈ (0, 1)` in
finite warm ticks `T`, whereas a dense `dPrion`-wing hard-clipped prion (`1 ≤ dPrion * gWarm^2`)
starting at `z = 1` remains identically fixed at `1` across every tick `T : ℕ` (never satisfying
`|z(T)| ≤ θ_occ`), while an artificial `z := 0` reset smuggles `|0| ≤ θ_occ`. Zero unused binders. -/
theorem thermalSolubility_antiPrion_filter (gWarm thetaOcc z0 : ℝ) (dPrion : ℕ)
    (hMelt : 2 * gWarm ^ 2 < 1)
    (hTheta0 : 0 < thetaOcc) (hTheta1 : thetaOcc < 1)
    (hPrion : 1 ≤ (dPrion : ℝ) * gWarm ^ 2) :
    (∃ T : ℕ, |(2 * gWarm ^ 2) ^ T * z0| ≤ thetaOcc) ∧
    (∀ T : ℕ, (hardClipPrionStep dPrion gWarm)^[T] 1 = 1 ∧
      ¬ (|(hardClipPrionStep dPrion gWarm)^[T] 1| ≤ thetaOcc)) ∧
    |(0 : ℝ)| ≤ thetaOcc := by
  have hStepFix : hardClipPrionStep dPrion gWarm 1 = 1 := by
    unfold hardClipPrionStep hardClip
    have hge : (1 : ℝ) ≤ (dPrion : ℝ) * gWarm ^ 2 * 1 := by linarith
    rw [min_eq_left hge, max_eq_right (by norm_num : (-1 : ℝ) ≤ 1)]
  have hIterFix : ∀ T : ℕ, (hardClipPrionStep dPrion gWarm)^[T] 1 = 1 := by
    intro T
    induction T with
    | zero => rfl
    | succ k ih =>
      rw [Function.iterate_succ_apply', ih, hStepFix]
  refine ⟨?_, ?_, ?_⟩
  · by_cases hz : z0 = 0
    · refine ⟨0, ?_⟩
      rw [hz]
      simp [le_of_lt hTheta0]
    · have hzPos : 0 < |z0| := abs_pos.mpr hz
      have hrNonneg : 0 ≤ 2 * gWarm ^ 2 := by positivity
      obtain ⟨T, hT⟩ := exists_pow_lt_of_lt_one (div_pos hTheta0 hzPos) hMelt
      refine ⟨T, ?_⟩
      rw [abs_mul, abs_of_nonneg (pow_nonneg hrNonneg T)]
      have hmul : (2 * gWarm ^ 2) ^ T * |z0| < (thetaOcc / |z0|) * |z0| :=
        mul_lt_mul_of_pos_right hT hzPos
      rw [div_mul_cancel₀ thetaOcc (ne_of_gt hzPos)] at hmul
      exact le_of_lt hmul
  · intro T
    rw [hIterFix T]
    refine ⟨rfl, ?_⟩
    norm_num
    linarith
  · norm_num
    exact le_of_lt hTheta0

/-! ## §5. Law 6 (Tightened, Non-Circular) — Isothermal Chiral Helicase Denaturation vs. Equilibrium H-Bond Lockup -/

/-- **Law 6A (Tightened saturated chiral helicase unzipping threshold `↔`, `1 ≤ G * c`):**
at supercritical cold gain (`1 < 2 * (G * w3)`, `G > 0`):
1. Equilibrium symmetric base-pairing (`wPair ≥ 0`) reinforces template drive weakly above
   `2 * (G * w3)` and strictly above `1` (locking the template),
2. Saturated chiral `O2` coupling (`1 ≤ G * c`) pulls template drive strictly below the cubic
   latch saddle `1 / (2 * (G * w3))` **if and only if** `2 * w3 - 1 / (2 * G^2 * w3) < c`.
Zero unused binders and zero circular hypotheses. -/
theorem isothermalChiralHelicase_saturated_threshold_iff (G w3 wPair c : ℝ)
    (hG : 0 < G) (hLatch : 1 < 2 * (G * w3)) (hwP : 0 ≤ wPair) (hSat : 1 ≤ G * c) :
    let zD_eq := -min 1 (G * wPair)
    let zD_ch := -min 1 (G * c)
    2 * (G * w3) ≤ G * (2 * w3 - wPair * zD_eq) ∧
    1 < G * (2 * w3 - wPair * zD_eq) ∧
    (G * (2 * w3 + c * zD_ch) < 1 / (2 * (G * w3)) ↔
      2 * w3 - 1 / (2 * G ^ 2 * w3) < c) := by
  dsimp only
  have hminEq : 0 ≤ min 1 (G * wPair) :=
    le_min (by norm_num) (mul_nonneg (le_of_lt hG) hwP)
  have hfbEq : 0 ≤ G * (wPair * min 1 (G * wPair)) :=
    mul_nonneg (le_of_lt hG) (mul_nonneg hwP hminEq)
  have hidEq : G * (2 * w3 - wPair * -min 1 (G * wPair)) =
      2 * (G * w3) + G * (wPair * min 1 (G * wPair)) := by ring
  have hminCh : min 1 (G * c) = 1 := min_eq_left hSat
  have hGne : G ≠ 0 := ne_of_gt hG
  have hw3Pos : 0 < w3 := by nlinarith
  have hw3ne : w3 ≠ 0 := ne_of_gt hw3Pos
  refine ⟨by linarith, by linarith, ?_⟩
  rw [hminCh]
  have hdivId : G * (1 / (2 * G ^ 2 * w3)) = 1 / (2 * (G * w3)) := by
    field_simp [hGne, hw3ne]
  constructor
  · intro hlt
    have hmul : G * (2 * w3 - 1 / (2 * G ^ 2 * w3)) < G * c := by
      have : G * (2 * w3 - 1 / (2 * G ^ 2 * w3)) = 2 * G * w3 - G * (1 / (2 * G ^ 2 * w3)) := by ring
      rw [this, hdivId]
      linarith
    exact lt_of_mul_lt_mul_left hmul (le_of_lt hG)
  · intro hlt
    have hmul : G * (2 * w3 - 1 / (2 * G ^ 2 * w3)) < G * c :=
      mul_lt_mul_of_pos_left hlt hG
    have : G * (2 * w3 - 1 / (2 * G ^ 2 * w3)) = 2 * G * w3 - G * (1 / (2 * G ^ 2 * w3)) := by ring
    rw [this, hdivId] at hmul
    linarith

/-- **Law 6B (Tightened unsaturated chiral helicase unzipping threshold `↔`, `0 < G * c ≤ 1`):**
in the unsaturated regime (`0 < c`, `G * c ≤ 1`) at supercritical cold gain (`1 < 2 * (G * w3)`),
non-equilibrium chiral `O2` coupling strictly lowers template drive below `2 * (G * w3)` and
pulls drive strictly below the cubic latch saddle `1 / (2 * (G * w3))` **if and only if**
`(2 * w3 - 1 / (2 * G^2 * w3)) / G < c^2`. -/
theorem isothermalChiralHelicase_unsaturated_threshold_iff (G w3 c : ℝ)
    (hG : 0 < G) (hLatch : 1 < 2 * (G * w3)) (hc0 : 0 < c) (hUnsat : G * c ≤ 1) :
    let zD_ch := -min 1 (G * c)
    G * (2 * w3 + c * zD_ch) < 2 * (G * w3) ∧
    (G * (2 * w3 + c * zD_ch) < 1 / (2 * (G * w3)) ↔
      (2 * w3 - 1 / (2 * G ^ 2 * w3)) / G < c ^ 2) := by
  dsimp only
  have hminCh : min 1 (G * c) = G * c := min_eq_right hUnsat
  rw [hminCh]
  have hGne : G ≠ 0 := ne_of_gt hG
  have hw3Pos : 0 < w3 := by nlinarith
  have hw3ne : w3 ≠ 0 := ne_of_gt hw3Pos
  have hG2pos : 0 < G ^ 2 := sq_pos_of_pos hG
  have hdivId : G ^ 2 * ((2 * w3 - 1 / (2 * G ^ 2 * w3)) / G) =
      2 * G * w3 - 1 / (2 * (G * w3)) := by
    field_simp [hGne, hw3ne]
  constructor
  · have hpos : 0 < G ^ 2 * c ^ 2 := mul_pos hG2pos (sq_pos_of_pos hc0)
    linarith
  · constructor
    · intro hlt
      have hmul : G ^ 2 * ((2 * w3 - 1 / (2 * G ^ 2 * w3)) / G) < G ^ 2 * c ^ 2 := by
        rw [hdivId]
        linarith
      exact lt_of_mul_lt_mul_left hmul (le_of_lt hG2pos)
    · intro hlt
      have hmul : G ^ 2 * ((2 * w3 - 1 / (2 * G ^ 2 * w3)) / G) < G ^ 2 * c ^ 2 :=
        mul_lt_mul_of_pos_left hlt hG2pos
      rw [hdivId] at hmul
      linarith

/-! ## §6. Law 7 — Exit-Tunnel `ε` vs. `ε²` Shielding & Coprime Vernier Scan Completeness -/

/-- **Law 7A (Exit-tunnel `ε` vs. `ε²` nascent misfolding shielding):** at cold gain `G > 0`, linear
template H-bond drive `G * ε * sT` strictly dominates `M`-pathway premature quadratic 3D
self-folding `M * (G * w3 * ε^2)` by factor `K > 0` if and only if `ε < sT / (K * M * w3)`. -/
theorem exitTunnel_linearVsQuadratic_shielding_iff (G w3 sT eps K M : ℝ)
    (hG : 0 < G) (hw3 : 0 < w3) (heps : 0 < eps) (hK : 0 < K) (hM : 0 < M) :
    K * (M * (G * w3 * eps ^ 2)) < G * eps * sT ↔ eps < sT / (K * M * w3) := by
  have hDen : 0 < K * M * w3 := mul_pos (mul_pos hK hM) hw3
  have hGeps : 0 < G * eps := mul_pos hG heps
  constructor
  · intro hlt
    have h1 : (G * eps) * (eps * (K * M * w3)) < (G * eps) * sT := by linarith
    have h2 : eps * (K * M * w3) < sT := lt_of_mul_lt_mul_left h1 (le_of_lt hGeps)
    have h3 : (eps * (K * M * w3)) * (K * M * w3)⁻¹ < sT * (K * M * w3)⁻¹ :=
      mul_lt_mul_of_pos_right h2 (inv_pos.mpr hDen)
    rw [mul_assoc, mul_inv_cancel₀ (ne_of_gt hDen), mul_one, ← div_eq_mul_inv] at h3
    exact h3
  · intro hlt
    have h1 : eps * (K * M * w3) < (sT / (K * M * w3)) * (K * M * w3) :=
      mul_lt_mul_of_pos_right hlt hDen
    rw [div_mul_cancel₀ sT (ne_of_gt hDen)] at h1
    have h2 : (G * eps) * (eps * (K * M * w3)) < (G * eps) * sT :=
      mul_lt_mul_of_pos_left h1 hGeps
    linarith

/-- **Law 7B (Coprime vernier pair-scanning completeness vs. equal-period diagonal stall):**
two autonomous rotating pulse clocks with coprime periods `M1, M2` (`gcd(M1, M2) = 1`) visit every
pair `(a, b) ∈ Fin M1 × Fin M2` within `M1 * M2` ticks, whereas equal-period phase-locked clocks
(`M1 = M2 = M`) never visit any off-diagonal pair `a ≠ b`. -/
theorem coprimeVernier_allPairs_completeness_vs_equalPeriod_stall
    (M1 M2 : ℕ) [NeZero M1] [NeZero M2] (hCop : Nat.Coprime M1 M2) :
    (∀ (a : Fin M1) (b : Fin M2), ∃ t : ℕ, t < M1 * M2 ∧ t % M1 = a.val ∧ t % M2 = b.val) ∧
    ∀ (M : ℕ) (a b : Fin M), a ≠ b → ¬ ∃ t : ℕ, t % M = a.val ∧ t % M = b.val := by
  constructor
  · intro a b
    let crt := Nat.chineseRemainder hCop a.val b.val
    let t := crt.val % (M1 * M2)
    have hM1 : 0 < M1 := NeZero.pos M1
    have hM2 : 0 < M2 := NeZero.pos M2
    refine ⟨t, Nat.mod_lt _ (Nat.mul_pos hM1 hM2), ?_, ?_⟩
    · dsimp [t]
      rw [Nat.mod_mul_right_mod, crt.property.1, Nat.mod_eq_of_lt a.isLt]
    · dsimp [t]
      rw [Nat.mul_comm M1 M2, Nat.mod_mul_right_mod, crt.property.2, Nat.mod_eq_of_lt b.isLt]
  · intro M a b hne ⟨t, ha, hb⟩
    apply hne
    ext
    omega

/-! ## §7. Law 8 — Internalized Honeycomb Multi-Domain Scaling (`d_K → 12/11 < 4`) -/

/-- **Law 8 (Internalized honeycomb multi-domain incidence scaling):** ligating `K ≥ 1` 11-site
domains across 2-triple allosteric linkers (`N = 11K`, `|E| = 4K + 2`) produces strictly decreasing
mean site incidence `d(K) = 3(4K + 2)/(11K)` satisfying `12/11 < d(K) ≤ 18/11 < 4` for all `K ≥ 1`,
permanently avoiding the `d ≥ 4` serialization cliff. -/
theorem internalizedHoneycomb_multiDomain_incidence_bound (K : ℕ) (hK : 1 ≤ K) :
    let d := fun k : ℕ => (3 * (4 * (k : ℝ) + 2)) / (11 * (k : ℝ))
    12 / 11 < d K ∧ d K ≤ 18 / 11 ∧ d K < 4 ∧ d (K + 1) < d K := by
  dsimp only
  have hKr1 : (1 : ℝ) ≤ (K : ℝ) := by exact_mod_cast hK
  have hKrPos : (0 : ℝ) < (K : ℝ) := by linarith
  have hDen1 : (0 : ℝ) < 11 * (K : ℝ) := by linarith
  have hK1Cast : ((K + 1 : ℕ) : ℝ) = (K : ℝ) + 1 := by push_cast; ring
  have hDen2 : (0 : ℝ) < 11 * ((K + 1 : ℕ) : ℝ) := by rw [hK1Cast]; linarith
  refine ⟨?_, ?_, ?_, ?_⟩
  · rw [div_lt_div_iff₀ (by norm_num : (0 : ℝ) < 11) hDen1]
    linarith
  · rw [div_le_div_iff₀ hDen1 (by norm_num : (0 : ℝ) < 11)]
    linarith
  · rw [div_lt_iff₀ hDen1]
    linarith
  · rw [div_lt_div_iff₀ hDen2 hDen1, hK1Cast]
    nlinarith

/-! ## §8. Law 9 — Sub-Saddle Diploid Complementation SNR & Hydrolytic Error-Threshold Rescue -/

/-- **Law 9A (Sub-saddle diploid complementation SNR criterion):** under homologous diploid
co-templating (`gEff, AT, c > 0`), single-parent true complementation `(1/2) * gEff * AT^4 * c^3`
strictly exceeds 2-parent 2-wing ghost crosstalk `gEff^2 * AT^5 * c^3` if and only if
`AT < 1 / (2 * gEff)`. -/
theorem subSaddle_diploidComplementation_snr_iff (gEff AT c : ℝ)
    (hg : 0 < gEff) (hA : 0 < AT) (hc : 0 < c) :
    gEff ^ 2 * AT ^ 5 * c ^ 3 < (1 / 2) * gEff * AT ^ 4 * c ^ 3 ↔ AT < 1 / (2 * gEff) := by
  have hCommon : 0 < gEff * AT ^ 4 * c ^ 3 :=
    mul_pos (mul_pos hg (pow_pos hA 4)) (pow_pos hc 3)
  have h2g : 0 < 2 * gEff := by linarith
  constructor
  · intro hlt
    have h1 : (gEff * AT ^ 4 * c ^ 3) * (gEff * AT) < (gEff * AT ^ 4 * c ^ 3) * (1 / 2) := by
      linarith
    have h2 : gEff * AT < 1 / 2 := lt_of_mul_lt_mul_left h1 (le_of_lt hCommon)
    rw [lt_div_iff₀ h2g]
    linarith
  · intro hlt
    rw [lt_div_iff₀ h2g] at hlt
    have h2 : gEff * AT < 1 / 2 := by linarith
    have h1 : (gEff * AT ^ 4 * c ^ 3) * (gEff * AT) < (gEff * AT ^ 4 * c ^ 3) * (1 / 2) :=
      mul_lt_mul_of_pos_left h2 hCommon
    linarith

/-- **Law 9B (Zero-oracle diploid survival dominance over haploid under bond hydrolysis):**
for `E ≥ 1` essential triples and per-triple hydrolysis probability `p ∈ (0, 1)`, diploid homologous
co-templating survival `(1 - p^2)^E` strictly exceeds haploid survival `(1 - p)^E`, with exact
single-triple survival gain `p * (1 - p) > 0`. -/
theorem diploidHydrolysis_survivalDominance_over_haploid (E : ℕ) (p : ℝ)
    (hE : 1 ≤ E) (hp0 : 0 < p) (hp1 : p < 1) :
    (1 - p) ^ E < (1 - p ^ 2) ^ E ∧ (1 - p ^ 2) - (1 - p) = p * (1 - p) := by
  refine ⟨?_, by ring⟩
  have h1p_pos : 0 < 1 - p := by linarith
  have hlt_base : 1 - p < 1 - p ^ 2 := by nlinarith
  have h1p2_pos : 0 < 1 - p ^ 2 := by linarith
  rcases E with _ | n
  · omega
  · clear hE
    induction n with
    | zero =>
      simpa using hlt_base
    | succ k ih =>
      rw [pow_succ, pow_succ]
      have hpow_pos : 0 < (1 - p ^ 2) ^ (k + 1) := pow_pos h1p2_pos (k + 1)
      calc
        (1 - p) ^ (k + 1) * (1 - p) < (1 - p ^ 2) ^ (k + 1) * (1 - p) :=
          mul_lt_mul_of_pos_right ih h1p_pos
        _ < (1 - p ^ 2) ^ (k + 1) * (1 - p ^ 2) :=
          mul_lt_mul_of_pos_left hlt_base hpow_pos

/-! ## §9. Formal Three-Model Separation & Transfer Laws (Monomial vs. Hard-Clip vs. Canonical Divisive `ARCHĒ`) -/

/-- **Model Separation 1 (Monomial/Hard-Clip vs. Canonical Divisive `ARCHĒ` diamond persistence):**
in canonical divisive `ARCHĒ` dynamics (`g > 0, gL > 0, m > 0`), the quadratic self-latch update
`F(z) = (m * g * z^2) / (gL + m * g * z^2)` NEVER reaches `1` (strictly `< 1`, unlike hard-clip
saturation at `1`), and contracts strictly (`F(z) < z`) on all `z > 0` whenever `m * g < 4 * gL`. -/
theorem monomial_vs_arche_divisive_diamond_separation (g gL : ℝ) (m : ℕ)
    (hg : 0 < g) (hgL : 0 < gL) (hm : 0 < m) :
    (∀ z : ℝ, 0 < z → ((m : ℝ) * g * z ^ 2) / (gL + (m : ℝ) * g * z ^ 2) < 1) ∧
    ((m : ℝ) * g < 4 * gL → ∀ z : ℝ, 0 < z → ((m : ℝ) * g * z ^ 2) / (gL + (m : ℝ) * g * z ^ 2) < z) := by
  have hmR : (0 : ℝ) < (m : ℝ) := by exact_mod_cast hm
  have hmg : 0 < (m : ℝ) * g := mul_pos hmR hg
  constructor
  · intro z hz
    have hden : 0 < gL + (m : ℝ) * g * z ^ 2 := by positivity
    rw [div_lt_one hden]
    linarith
  · intro hsub z hz
    have hden : 0 < gL + (m : ℝ) * g * z ^ 2 := by positivity
    rw [div_lt_iff₀ hden]
    have hsq : 0 ≤ (2 * gL * z - (m : ℝ) * g * z / 2) ^ 2 := sq_nonneg _
    have hquad : 0 < gL + (m : ℝ) * g * z ^ 2 - (m : ℝ) * g * z := by
      have h1 : (m : ℝ) * g * (z - 1 / 2) ^ 2 ≥ 0 := mul_nonneg (le_of_lt hmg) (sq_nonneg _)
      nlinarith
    nlinarith

/-- **Model Separation 1 Concrete Witness (`g = 3/4, g_L = 1/2, m = 2`):**
at identical coupling `g = 3/4`, the hard-clipped 2-wing diamond saturates at exact `1`
(`2 * (3/4)^2 = 9/8 > 1`), whereas canonical divisive `ARCHĒ` (`g_L = 1/2, m = 2`) has
`2 * (3/4) = 3/2 < 4 * (1/2) = 2` and contracts every `z > 0` strictly toward `0`. -/
theorem monomial_vs_arche_divisive_separation_witness :
    hardClip ((3 / 4 : ℝ) * ((3 / 4 : ℝ) + (3 / 4 : ℝ))) = 1 ∧
    ∀ z : ℝ, 0 < z → ((2 : ℝ) * (3 / 4 : ℝ) * z ^ 2) / ((1 / 2 : ℝ) + (2 : ℝ) * (3 / 4 : ℝ) * z ^ 2) < z := by
  have h1 := (topologicalPersistence_overlap_bifurcation (3 / 4 : ℝ) (by norm_num)).2 (by norm_num)
  have h2 := (monomial_vs_arche_divisive_diamond_separation (3 / 4 : ℝ) (1 / 2 : ℝ) 2
    (by norm_num) (by norm_num) (by norm_num)).2 (by norm_num)
  exact ⟨h1, by simpa using h2⟩

/-- **Model Transfer 2 (Odd-order parity equivariance in canonical divisive `ARCHĒ`):**
because `D(-z) = D(z)` is invariant under sign inversion while `S(-z) = -S(z)` flips on odd-order
hyperedges, canonical divisive `ARCHĒ` with quiet floor `tau ≥ 0` satisfies exact odd equivariance
`shrink_tau((g * (-S)) / (gL + g * D)) = -shrink_tau((g * S) / (gL + g * D))`. -/
theorem arche_divisive_odd_parity_equivariance (g gL tau S D : ℝ)
    (hden : 0 < gL + g * D) (htau : 0 ≤ tau) :
    shrinkTauReal tau ((g * (-S)) / (gL + g * D)) =
      -shrinkTauReal tau ((g * S) / (gL + g * D)) := by
  unfold shrinkTauReal
  have hneg : (g * (-S)) / (gL + g * D) = -((g * S) / (gL + g * D)) := by
    have hne : gL + g * D ≠ 0 := ne_of_gt hden
    field_simp [hne]
  rw [hneg]
  set y : ℝ := (g * S) / (gL + g * D)
  by_cases h1 : tau < y
  · have h2 : ¬(tau < -y) := by linarith
    have h3 : -y < -tau := by linarith
    rw [if_pos h1, if_neg h2, if_pos h3]
    ring
  · by_cases h2 : y < -tau
    · have h3 : tau < -y := by linarith
      rw [if_neg h1, if_pos h2, if_pos h3]
      ring
    · have h3 : ¬(tau < -y) := by linarith
      have h4 : ¬(-y < -tau) := by linarith
      rw [if_neg h1, if_neg h2, if_neg h3, if_neg h4]
      ring

/-- **Model Transfer 3 (Destructive wing-interference reset + divisive shunting impedance bonus):**
in canonical divisive `ARCHĒ`, opposing wings (`w2 = -w1`) zero the unforced target identically
AND strictly attenuate any extraneous perturbation `u ≠ 0` relative to an unshunted site because
the symmetric denominator `gL + |u| + g * (|b * w1| + |b * (-w1)|)` strictly exceeds `gL + |u|`. -/
theorem arche_divisive_wing_reset_with_impedance_bonus (g gL b w1 u : ℝ)
    (hg : 0 < g) (hgL : 0 < gL) (hb : b ≠ 0) (hw1 : w1 ≠ 0) :
    (g * (b * w1 + b * (-w1))) / (gL + g * (|b * w1| + |b * (-w1)|)) = 0 ∧
    (u ≠ 0 →
      |u / (gL + |u| + g * (|b * w1| + |b * (-w1)|))| < |u / (gL + |u|)|) := by
  constructor
  · have hnum : g * (b * w1 + b * (-w1)) = 0 := by ring
    rw [hnum, zero_div]
  · intro hu
    have hbw : 0 < |b * w1| := abs_pos.mpr (mul_ne_zero hb hw1)
    have hsh : 0 < g * (|b * w1| + |b * (-w1)|) := by
      have : |b * (-w1)| = |b * w1| := by
        rw [show b * (-w1) = -(b * w1) by ring, abs_neg]
      rw [this]
      nlinarith
    have huPos : 0 < |u| := abs_pos.mpr hu
    have hden1 : 0 < gL + |u| := by linarith
    have hden2 : 0 < gL + |u| + g * (|b * w1| + |b * (-w1)|) := by linarith
    rw [abs_div, abs_div, abs_of_pos hden1, abs_of_pos hden2]
    exact div_lt_div_of_pos_left huPos hden1 (by linarith)

/-- **Model Transfer/Separation 4 (Exit-tunnel `ε` vs. `ε²` flux ratio transfer & bounded divisive amplitude):**
the linear-vs-quadratic flux shielding criterion `ε < sT / (K * M * w3)` transfers verbatim to
canonical divisive `ARCHĒ` flux ratios, while the canonical divisive target amplitude remains
strictly `< 1` for all `ε > 0` (unlike unnormalized monomial drive, which exceeds `1` for large `ε`). -/
theorem arche_exit_tunnel_ratio_transfer_vs_amplitude_bound (g gL w3 sT eps K M : ℝ)
    (hg : 0 < g) (hgL : 0 < gL) (hw3 : 0 < w3) (hsT : 0 < sT)
    (heps : 0 < eps) (hK : 0 < K) (hM : 0 < M) :
    (K * (g * (M * w3 * eps ^ 2)) < g * (sT * eps) ↔ eps < sT / (K * M * w3)) ∧
    (g * (sT * eps + M * w3 * eps ^ 2)) / (gL + g * (sT * eps + M * w3 * eps ^ 2)) < 1 := by
  constructor
  · have h := exitTunnel_linearVsQuadratic_shielding_iff g w3 sT eps K M hg hw3 heps hK hM
    simpa [mul_assoc, mul_left_comm, mul_comm] using h
  · have hnumPos : 0 < g * (sT * eps + M * w3 * eps ^ 2) := by positivity
    have hdenPos : 0 < gL + g * (sT * eps + M * w3 * eps ^ 2) := by linarith
    rw [div_lt_one hdenPos]
    linarith

/-- **Model Transfer 5 (Canonical divisive `ARCHĒ` anti-prion shunt filter: `m = 6` melts vs. `m = 8` survives):**
at canonical `ARCHĒ` constants `(g, gL) = (11/32, 1/2)` under ambient thermal/chiral shunt load
`dShunt = 1/4`, a poised `m = 6` fold contracts strictly (`F_6(z) < z` for all `z > 0`, since
`dShunt = 1/4 > d_crit(6) = 1/22`), whereas a dense `m = 8` prion sustains a strictly positive
fixed point `z* ∈ (0, 1)` (since `dShunt = 1/4 < d_crit(8) = 6/11`). -/
theorem arche_divisive_prion_m6_vs_m8_shunt_filter :
    let g : ℝ := 11 / 32
    let gL : ℝ := 1 / 2
    let dShunt : ℝ := 1 / 4
    (∀ z : ℝ, 0 < z → (6 * g * z ^ 2) / (gL + g * (6 * z ^ 2 + dShunt)) < z) ∧
    (∃ z : ℝ, 0 < z ∧ z < 1 ∧ (8 * g * z ^ 2) / (gL + g * (8 * z ^ 2 + dShunt)) = z) := by
  dsimp only
  constructor
  · intro z hz
    have hden : 0 < (1 / 2 : ℝ) + (11 / 32 : ℝ) * (6 * z ^ 2 + 1 / 4) := by positivity
    rw [div_lt_iff₀ hden]
    have hsq : 0 ≤ (z - 1 / 2) ^ 2 := sq_nonneg _
    nlinarith
  · refine ⟨(1 + Real.sqrt (13 / 88)) / 2, ?_, ?_, ?_⟩
    · have hs : 0 < Real.sqrt (13 / 88) := Real.sqrt_pos.mpr (by norm_num)
      linarith
    · have hs : Real.sqrt (13 / 88) < 1 := by
        rw [Real.sqrt_lt' (by norm_num)]
        norm_num
      linarith
    · set s : ℝ := Real.sqrt (13 / 88)
      have hsq : s ^ 2 = 13 / 88 := Real.sq_sqrt (by norm_num)
      have hden : (1 / 2 : ℝ) + (11 / 32 : ℝ) * (8 * ((1 + s) / 2) ^ 2 + 1 / 4) ≠ 0 := by
        positivity
      rw [div_eq_iff hden]
      have hpoly :
          8 * (11 / 32 : ℝ) * ((1 + s) / 2) ^ 2 -
            (1 + s) / 2 * ((1 / 2 : ℝ) + (11 / 32 : ℝ) * (8 * ((1 + s) / 2) ^ 2 + 1 / 4)) =
          -((11 / 32 : ℝ) * (1 + s) * (s ^ 2 - 13 / 88)) := by ring
      rw [hsq] at hpoly
      linarith [hpoly]

end TheiaBiophysics.GeneticOriginsReconciled
