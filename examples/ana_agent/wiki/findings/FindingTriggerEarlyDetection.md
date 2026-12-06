# Finding: Trigger Early Detection

**Source:** [[sources/Xu-2026-Vigil]]  
**Category:** Monitoring Effectiveness

---

## Finding

**Physics-aware triggers detect simulation failures early** (before complete divergence or crash) across diverse codes and failure modes. **100% detection rate, zero false negatives** in evaluation.

---

## Evidence

**Four codes tested:**

1. **LBM Checkerboard Instability:**
   - Variance spike: 12 orders of magnitude above baseline
   - Detected at timestep 54,000 (before complete divergence)

2. **Gray-Scott Regime Transition:**
   - Variance shift detected
   - Agent **correctly dismissed as feature, not failure** (false positive suppression)

3. **Xcompact3d Numerical Dissipation:**
   - Excessive dissipation: εₙᵤₘ/εₜₒₜₐₗ > 5%
   - Detected early in under-resolved run

4. **LAMMPS Integration Failure:**
   - Temperature spike (velocity variance runaway)
   - Caught **before "Lost atoms" crash**

---

## Cross-Code Generality

**Zero per-application training required:**
- Same agent across 4 codes
- 2 numerical paradigms (grid-based, particle-based)
- 4 failure classes (instability, dissipation, regime shift, integration error)

---

## Implication

**Physics-semantic triggers are domain-portable** when grounded in conservation laws and stability bounds.

Vigil's [[TriggerRenderReason]] architecture enables **early intervention** before dark waste accumulates.

---

**Status:** Core Vigil validation — demonstrates cross-domain monitoring effectiveness
