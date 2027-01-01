import TheiaBiophysics.GeneticOriginsReconciled
import TheiaBiophysics.MassActionCRN
import TheiaBiophysics.Ecology
import TheiaBiophysics.Contagion
import TheiaBiophysics.Homeostasis

/-!
# `TheiaBiophysics` — Biophysics, Pre-Genetic Heredity, Mass-Action CRNs, Ecology, Contagion & Homeostasis

Standalone dependent Lean 4 library built atop `Arche` (`arche-dynamics`) and `Theia`
(`theia-dynamics`). All declarations rest exclusively on standard axioms
`[Classical.choice, Quot.sound, propext]` with `0 sorry`.

Modules:
1. `TheiaBiophysics.GeneticOriginsReconciled` — Surgically reconciled and tightened pre-genetic
   heredity laws (`0` unused binders, non-circular chiral helicase thresholds, explicit `N = 11`
   finite `point` extent, and formal separation of unnormalized monomial, hard-clipped, and
   canonical divisive `ARCHĒ` dynamics).
2. `TheiaBiophysics.MassActionCRN` — Elementary competitive-inhibition mass-action CRN compilation,
   Tikhonov QSS tracking bounds, and signed-edge negative-enzyme obstructions (`Theia.Steering.Part05`).
3. `TheiaBiophysics.Ecology` — Holling Type II vs. Type III functional responses, Gause competitive
   exclusion, order-3 keystone predator permanence, and overharvesting thresholds (`Theia.Steering.Part12`).
4. `TheiaBiophysics.Contagion` — Order-1 transcritical thresholds, simplicial order-2 backward
   bifurcations, patient-zero extinction, and quarantine shunt eradication (`Theia.Steering.Part11`).
5. `TheiaBiophysics.Homeostasis` — Overdamped pure-shunt homeostasis, opponent-shunt integral
   control without overshoot, signed-integrator ringing converse, and bistable switch mismatch
   margins (`Theia.Steering.Part13`, `Theia.Steering.Part05`, `Theia.Rev4Laws`).
-/
