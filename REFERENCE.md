# theia-biophysics: Technical Reference

Package coordinates, public CLI and Python API reference, three-regime kinetic equations, formal mathematical boundaries, compiled Lean 4 theorem anchors, and extended runnable verification scripts for **`theia-biophysics` (`v0.1.4`)**. For a short plain-English overview, see [README.md](README.md).

---

## 1. Package & Build Coordinates

| Field | Value |
| :--- | :--- |
| PyPI distribution | `theia-biophysics` (`v0.1.4`) |
| Python import | `import theia_biophysics as tb` |
| CLI entry points | `theia-biophysics {demo,version}` / `python -I -B -O -m theia_biophysics demo` |
| GitHub repository | `https://github.com/OperatorPhoenix/theia-biophysics` |
| Python & runtime | Python `>= 3.10` (`3.10–3.12` verified under `-I -B -O`; zero `torch`, zero `.limit_denominator`, zero bare `assert`s) |
| Upstream Python pins | `numpy >= 1.24`, `arche-dynamics >= 0.1.6, < 0.2`, `theia-dynamics >= 0.1.6, < 0.2` |
| Lean 4 root & toolchain | `lake build TheiaBiophysics --wfail` (`leanprover/lean4:v4.32.1`) |
| Compiled Lean inventory | `5` modules, `39` primary theorems (`37 law` + `2 point` per `public_theorem_index.json`), `10` structural definitions, `2` compiler auxiliaries (`49` total declarations), `0 sorry`, standard axioms `[Classical.choice, Quot.sound, propext]` |
| License | `MITNC-1.1` (`LicenseRef-MITNC-1.1`; see `LICENSE` and `CITATION.cff`) |

```bash
pip install arche-dynamics theia-dynamics theia-biophysics
python -I -B -O -m theia_biophysics demo
lake build TheiaBiophysics --wfail
```

---

## 2. Public CLI, Python API & Three-Regime Equations

### 2.1 Three Kinetic Update Regimes (`TheiaBiophysics.GeneticOriginsReconciled`)
For catalytic coupling gain $g > 0$, basal leak conductance $g_L > 0$, multiplicity $m \ge 1$, cooperativity order $k$, dimensionless external shunt $d^0 \ge 0$, and quiet-floor deadzone $\tau \ge 0$:
1. Model A (Unnormalized Monomial): $z_{t+1} = g \, m \, z_t^k$.
2. Model B (Hard-Clipped Recurrence): $z_{t+1} = \mathrm{hardClip}(\text{poly}(z_t))$ clamped to $[-1, 1]$ (2-wing shared-chord diamond has round-trip drive $2 g^2$).
3. Model C (Canonical Divisive `ARCHĒ` Normalization):
   $$F_{\text{ARCHE}}(z) = \mathrm{shrink}_\tau\!\left(\frac{u + g \, S(z)}{g_L + |u| + g\,(d^0 + D(z))}\right),$$
   which reduces for a pure $m$-fold quadratic self-latch ($k = 2, u = 0, d^0 = 0, \tau = 0$) to $F_{\text{ARCHE}}(z) = \frac{m g z^2}{g_L + m g z^2}$.

Positive-cone enzyme compilation (`MassActionCRN`) maps every positive-cone hypergraph ($s_e \in \{0, +1\}, z \ge 0, u \ge 0$) into a conserved pool $E_{\text{free}, i} + E_{\text{cat}, i} + E_{\text{inh}, i} = 1$ with zero quasi-steady-state residual $E_{\text{cat}, i}^* = F_{\text{ARCHE}, i}(z)$.

### 2.2 Public Python API (`theia_biophysics.__all__`)

| Module | Exported Symbols |
| :--- | :--- |
| `semantic_c14.py` | `SEMANTIC_C14_V3_SCHEMA`, `VALID_PROVENANCE_CLASSES`, `VALID_INTERPRETATION_TIERS`, `VALID_EXTENTS`, `TheiaBiophysicsRefusal`, `bio_check`, `exact_dyadic`, `exact_int`, `validate_vector_1d`, `build_biophysics_semantic_c14_v3_receipt`, `verify_biophysics_semantic_c14_v3_receipt` (statuses separate `"exact"` from fail-closed `"bounded_incomplete"` / refusal) |
| `genetic_origins.py` | `hard_clip_exact`, `certify_overlap_persistence_and_model_separation`, `certify_wing_interference_reset_with_impedance`, `certify_conformer_degree8_z11_point_extent`, `certify_odd_parity_duality_arche`, `certify_thermal_antiprion_filter_tight`, `certify_chiral_helicase_threshold_exact`, `certify_exit_tunnel_and_vernier_exact`, `certify_arche_divisive_prion_m6_vs_m8_filter`, `certify_multidomain_and_diploid_scaling` |
| `crn.py` | `compile_hypergraph_to_mass_action_crn`, `certify_tikhonov_qss_tracking_bound_exact` |
| `ecology.py` | `certify_holling_type2_vs_type3_refuge`, `certify_gause_exclusion_vs_keystone_coexistence`, `certify_overharvesting_extinction_threshold` |
| `contagion.py` | `certify_order1_transcritical_contagion`, `certify_simplicial_patient_zero_extinction`, `certify_quarantine_shunt_eradication_exact` |
| `homeostasis.py` | `certify_opponent_shunt_homeostasis_vs_linear_ringing`, `certify_bistable_switch_mismatch_radius` |
| `demos.py` | `run_all_biophysics_demos` (`22` demos: `20` positive cases + `2` fail-closed counterexamples for even-order polarity loss and signed-edge CRN unrealizability) |

---

## 3. Formal Mathematical Boundaries & Key Quantitative Witnesses

### 3.1 Formal Boundary Contracts (`TBIO-B01..TBIO-B05`)

| Boundary ID | Formal Scope & Failure Condition |
| :--- | :--- |
| `TBIO-B01` | Three-regime separation criterion: Model B hard-clipped diamond locking separates from Model C canonical divisive contraction iff `2 g^2 >= 1` and `m g < 4 g_L`. At `g = 3/4, g_L = 1/2, m = 2, z = 1/2`, Model B locks at `1` (`9/8 >= 1`) while Model C contracts `F(1/2) = 3/7 < 1/2` (ratio `<= sqrt(m g / (4 g_L)) < 1`). At `g = 3/5`, `g m = 6/5 >= 1` yet `2 g^2 = 18/25 < 1`, refuting naive `g m >= 1` locking. |
| `TBIO-B02` | Deterministic mean-field / QSS only: all Lean theorems govern deterministic discrete recurrences and deterministic mass-action or Tikhonov-QSS equations (tracking bound `49/1900` on the shunted 2-edge latch: `4` species, `6` reactions, `E_free = 8/41`, `E_cat = 99/164`, `E_inh = 33/164` at `z = 3/4`). No stochastic Gillespie master equation or wet-lab assay claim is made. |
| `TBIO-B03` | Positive-cone enzyme realizability wall: whenever a signed negative edge (`s_e = -1`) drives `u_i + g S_i(z) < 0`, no nonnegative enzyme concentration `E_cat >= 0` can realize the target (`crn_signed_edge_unrealizable_by_nonneg_enzyme`, refused fail-closed). Negative couplings require dual-rail species encoding (`z = z^+ - z^-`). |
| `TBIO-B04` | Finite `point` extent scoping: two primary theorems carry `mathematical_extent = "point"` in `public_theorem_index.json`: (i) `conformerDegree8_Z11_exact_154_and_twoConformer_165` (`154/165` static vs. `165/165` two breathing conformers on `Z/11Z`, never generalized to `N != 11`), and (ii) `arche_divisive_prion_m6_vs_m8_shunt_filter` (at canonical `g = 11/32, g_L = 1/2, d_sleep = 1/4` [`D_sleep = 11/128`]: `m = 6` contracts `F_6(7/8) = 539/739 < 7/8`, while `m = 8` sustains positive fixed point `z* = (1 + sqrt(13/88))/2`, `F_8(7/8) = 539/689`). |
| `TBIO-B05` | Upstream attribution: `TheiaBiophysics.GeneticOriginsReconciled` holds `20` original reconciled theorems; `MassActionCRN` (`4`), `Ecology` (`5`), `Contagion` (`5`), and `Homeostasis` (`5`) hold `19` domain-packaged re-exports of canonical divisive laws proved upstream in `Theia.Steering.*`. |

### 3.2 Selected Quantitative Witnesses Across Sub-Domains

| Sub-Domain | Quantitative Witness & Threshold |
| :--- | :--- |
| Strand polarity | Odd-order motifs satisfy `S(-z) = -S(z)` and `D(-z) = D(z)` for all `tau >= 0`. Even-order pairwise motifs satisfy `(-z_1)(-z_2) = +z_1 z_2` and lose polarity in `1` tick. |
| Wing reset & impedance | Opposing wings (`w_2 = -w_1`) cancel drive to `0` while adding `2 g \|b w_1\| > 0` to the denominator, cutting external perturbation response from `1/3` unshunted to `8/35` shunted. |
| Exit tunnel & vernier | Linear H-bond drive beats `M`-pathway quadratic misfolding by factor `K` iff `eps < s_T / (K M w_3)` (witness `100/289`). Coprime clocks (`gcd(M_1, M_2) = 1`) visit all pairs within `M_1 M_2` ticks; equal-period clocks stall off-diagonal. |
| Anti-prion & helicase | At `g_warm = 3/10, d_prion = 12, theta_occ = 1/10`, poised motif (`9/50`) melts below `1/10` in `2` ticks (`81/2500`) while degree-12 aggregate (`27/25`) stays at `1`. Chiral helicase unzips iff `c > 2 w_3 - 1/(2 G^2 w_3)` (`G c >= 1`, witness `11/60`) or `c^2 > (1/G)(2 w_3 - 1/(2 G^2 w_3))` (`G c <= 1`, witness `11/120`, unzipped at `2/5` vs. zipped at `1/4`). |
| Honeycomb & diploid | `K` 11-site domains linked by 2-triple allosteric linkers keep mean incidence in `(12/11, 18/11] < 4`. Diploid survival `(1 - p^2)^E` dominates haploid `(1 - p)^E` (`0.9227` vs. `0.4305` at `E = 8, p = 1/10`). |
| Ecology, contagion & homeostasis | Holling Type-II per-capita predation drops `20/7 -> 20/9` vs. Type-III refuge rising `5/13 -> 20/29` (keystone lifts rare invader to `40/73 > 1/2`). Order-2 simplicial contagion clears an isolated patient zero to `[0,0,0]` in `1` tick with quarantine shunt `m_quar* = 3/16`. Opponent-shunt integral control converges monotonically for `eta <= 8/143` vs. signed linear integrator ringing to `729/128` (bistable switch mismatch radius `3/19`). |

---

## 4. Compiled Lean 4 Theorem Anchors & Manuscript Crosswalk

All `39` primary theorems below match `public_theorem_index.json` verbatim (`37 law` + `2 point`, `0 sorry`, standard axioms `[Classical.choice, Quot.sound, propext]`), supporting standalone manuscript **`P07C`** (*Three-Regime Pre-Genetic Autocatalysis Reconciliation and Exact Mass-Action Divisive Biophysics in Lean 4*):

| Lean 4 Module | Compiled Primary Theorem FQN | Extent |
| :--- | :--- | :---: |
| `TheiaBiophysics.GeneticOriginsReconciled` | `TheiaBiophysics.GeneticOriginsReconciled.arche_divisive_odd_parity_equivariance` | `law` |
| `TheiaBiophysics.GeneticOriginsReconciled` | `TheiaBiophysics.GeneticOriginsReconciled.arche_divisive_prion_m6_vs_m8_shunt_filter` | `point` |
| `TheiaBiophysics.GeneticOriginsReconciled` | `TheiaBiophysics.GeneticOriginsReconciled.arche_divisive_wing_reset_with_impedance_bonus` | `law` |
| `TheiaBiophysics.GeneticOriginsReconciled` | `TheiaBiophysics.GeneticOriginsReconciled.arche_exit_tunnel_ratio_transfer_vs_amplitude_bound` | `law` |
| `TheiaBiophysics.GeneticOriginsReconciled` | `TheiaBiophysics.GeneticOriginsReconciled.conformerDegree8_Z11_exact_154_and_twoConformer_165` | `point` |
| `TheiaBiophysics.GeneticOriginsReconciled` | `TheiaBiophysics.GeneticOriginsReconciled.coprimeVernier_allPairs_completeness_vs_equalPeriod_stall` | `law` |
| `TheiaBiophysics.GeneticOriginsReconciled` | `TheiaBiophysics.GeneticOriginsReconciled.destructiveWingInterference_exact_zero_reset` | `law` |
| `TheiaBiophysics.GeneticOriginsReconciled` | `TheiaBiophysics.GeneticOriginsReconciled.diploidHydrolysis_survivalDominance_over_haploid` | `law` |
| `TheiaBiophysics.GeneticOriginsReconciled` | `TheiaBiophysics.GeneticOriginsReconciled.evenOrder_pairwise_loses_strandPolarity` | `law` |
| `TheiaBiophysics.GeneticOriginsReconciled` | `TheiaBiophysics.GeneticOriginsReconciled.exitTunnel_linearVsQuadratic_shielding_iff` | `law` |
| `TheiaBiophysics.GeneticOriginsReconciled` | `TheiaBiophysics.GeneticOriginsReconciled.internalizedHoneycomb_multiDomain_incidence_bound` | `law` |
| `TheiaBiophysics.GeneticOriginsReconciled` | `TheiaBiophysics.GeneticOriginsReconciled.isothermalChiralHelicase_saturated_threshold_iff` | `law` |
| `TheiaBiophysics.GeneticOriginsReconciled` | `TheiaBiophysics.GeneticOriginsReconciled.isothermalChiralHelicase_unsaturated_threshold_iff` | `law` |
| `TheiaBiophysics.GeneticOriginsReconciled` | `TheiaBiophysics.GeneticOriginsReconciled.monomial_vs_arche_divisive_diamond_separation` | `law` |
| `TheiaBiophysics.GeneticOriginsReconciled` | `TheiaBiophysics.GeneticOriginsReconciled.monomial_vs_arche_divisive_separation_witness` | `law` |
| `TheiaBiophysics.GeneticOriginsReconciled` | `TheiaBiophysics.GeneticOriginsReconciled.multiWing_ghostTriple_quadratic_explosion` | `law` |
| `TheiaBiophysics.GeneticOriginsReconciled` | `TheiaBiophysics.GeneticOriginsReconciled.oddOrder_complementaryParity_duality` | `law` |
| `TheiaBiophysics.GeneticOriginsReconciled` | `TheiaBiophysics.GeneticOriginsReconciled.subSaddle_diploidComplementation_snr_iff` | `law` |
| `TheiaBiophysics.GeneticOriginsReconciled` | `TheiaBiophysics.GeneticOriginsReconciled.thermalSolubility_antiPrion_filter` | `law` |
| `TheiaBiophysics.GeneticOriginsReconciled` | `TheiaBiophysics.GeneticOriginsReconciled.topologicalPersistence_overlap_bifurcation` | `law` |
| `TheiaBiophysics.MassActionCRN` | `TheiaBiophysics.MassActionCRN.crn_linear_species_and_reaction_complexity` | `law` |
| `TheiaBiophysics.MassActionCRN` | `TheiaBiophysics.MassActionCRN.crn_positive_cone_qss_conservation_and_target` | `law` |
| `TheiaBiophysics.MassActionCRN` | `TheiaBiophysics.MassActionCRN.crn_signed_edge_unrealizable_by_nonneg_enzyme` | `law` |
| `TheiaBiophysics.MassActionCRN` | `TheiaBiophysics.MassActionCRN.crn_tikhonov_qss_tracking_bound` | `law` |
| `TheiaBiophysics.Ecology` | `TheiaBiophysics.Ecology.ecology_gause_competitive_exclusion` | `law` |
| `TheiaBiophysics.Ecology` | `TheiaBiophysics.Ecology.ecology_holling_functional_response_isomorphism` | `law` |
| `TheiaBiophysics.Ecology` | `TheiaBiophysics.Ecology.ecology_holling_type2_vs_type3_prey_refuge` | `law` |
| `TheiaBiophysics.Ecology` | `TheiaBiophysics.Ecology.ecology_keystone_predator_invasion_permanence` | `law` |
| `TheiaBiophysics.Ecology` | `TheiaBiophysics.Ecology.ecology_overharvesting_global_extinction` | `law` |
| `TheiaBiophysics.Contagion` | `TheiaBiophysics.Contagion.contagion_critical_quarantine_shunt_eradication` | `law` |
| `TheiaBiophysics.Contagion` | `TheiaBiophysics.Contagion.contagion_order1_transcritical_threshold` | `law` |
| `TheiaBiophysics.Contagion` | `TheiaBiophysics.Contagion.contagion_quarantine_all_time_suppression` | `law` |
| `TheiaBiophysics.Contagion` | `TheiaBiophysics.Contagion.contagion_simplicial_order2_critical_mass` | `law` |
| `TheiaBiophysics.Contagion` | `TheiaBiophysics.Contagion.contagion_simplicial_patient_zero_extinction` | `law` |
| `TheiaBiophysics.Homeostasis` | `TheiaBiophysics.Homeostasis.homeostasis_bistable_switch_mismatch_radius_iff` | `law` |
| `TheiaBiophysics.Homeostasis` | `TheiaBiophysics.Homeostasis.homeostasis_dale_opponent_balance_and_scale_invariance` | `law` |
| `TheiaBiophysics.Homeostasis` | `TheiaBiophysics.Homeostasis.homeostasis_opponent_shunt_integral_contraction` | `law` |
| `TheiaBiophysics.Homeostasis` | `TheiaBiophysics.Homeostasis.homeostasis_overdamped_pure_shunt_no_overshoot` | `law` |
| `TheiaBiophysics.Homeostasis` | `TheiaBiophysics.Homeostasis.homeostasis_signed_integrator_ringing_converse` | `law` |

Phoenix directed the scientific questions, biophysical architecture, and adversarial falsification standards. Formal Lean 4 proofs and exact-rational Python verifiers were co-developed with AI research agents and checked independently by the Lean 4 kernel (`0 sorry`, standard axioms) and counterexample suites. Software and Lean 4 sources are licensed under `MITNC-1.1` (`LicenseRef-MITNC-1.1`); explanatory prose and companion manuscript `P07C` under `MITNC-1.1`.




### Citation and External Literature

Cite this repository via [`CITATION.cff`](CITATION.cff) (or GitHub's *Cite this repository* sidebar) as `Phoenix (2027), theia-biophysics, https://github.com/OperatorPhoenix/theia-biophysics`. Primary external literature engaged across this package and companion manuscript P07C (and integrated P07) includes Michaelis and Menten (1913), Gause (1934), Tikhonov (1952), Holling (1959, DOI `10.4039/Ent91293-5`), Paine (1966, DOI `10.1086/282400`), Eigen (1971, DOI `10.1007/BF00623322`), Carandini and Heeger (2012, DOI `10.1038/nrn3136`), Feinberg (2019, DOI `10.1007/978-3-030-03858-8`), and Iacopini et al. (2019, DOI `10.1038/s41467-019-10431-6`). Full bibliographic records and BibTeX templates live in [`open-library/REFERENCES.md`](https://github.com/OperatorPhoenix/open-library/blob/main/REFERENCES.md).

---

## 5. Extended Verification Recipes

All snippets below run offline under `python -B -O` (`exit 0`, zero bare `assert`s).

### 5.1 Full 22-Demo `Semantic C14 v3` Suite & Counterexample Verification
```python
import theia_biophysics as tb

summary = tb.run_all_biophysics_demos()
if not (
    summary["demos_executed"] == 22
    and summary["c14_v3_receipts_verified"] == 22
    and summary["counterexamples_refuted"] == 2
):
    raise RuntimeError(f"Unexpected biophysics demo summary: {summary}")
print("demos =", summary["demos_executed"], "verified =", summary["c14_v3_receipts_verified"], "refuted =", summary["counterexamples_refuted"])
```

### 5.2 Three-Regime Separation, `Z/11Z` Point Extent & Tikhonov CRN Tracking
```python
from fractions import Fraction
import theia_biophysics as tb

sep = tb.certify_overlap_persistence_and_model_separation(
    g=Fraction(3, 4), g_l=Fraction(1, 2), m_arche=2, probe_z=Fraction(1, 2)
)
z11 = tb.certify_conformer_degree8_z11_point_extent()
tik = tb.certify_tikhonov_qss_tracking_bound_exact(E_free=Fraction(16, 38), E_cat=Fraction(11, 38))
if not (
    sep["models_strictly_separate"]
    and z11["single_conformer_covered"] == 154
    and z11["two_conformer_covered"] == 165
    and z11["mathematical_extent"] == "point"
    and tik["bound_holds"]
    and tb.verify_biophysics_semantic_c14_v3_receipt(tik["semantic_c14_v3"])
):
    raise RuntimeError("Biophysics certifier verification failed")
print("sep =", sep["models_strictly_separate"], "z11 =", (z11["single_conformer_covered"], z11["two_conformer_covered"]), "tikhonov_ok =", tik["bound_holds"])
```
