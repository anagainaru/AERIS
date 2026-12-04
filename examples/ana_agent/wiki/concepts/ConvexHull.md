# Convex Hull

**Category:** Computational Geometry / Thermodynamics  
**Domain:** Materials Stability Analysis

---

## Definition

**Convex hull in composition-energy space** identifies thermodynamically stable phases. Phases on the lower hull are stable; those above are metastable or unstable.

---

## Application to Phase Stability

**Energy-composition diagram:**
- X-axis: Composition (e.g., fraction of element A)
- Y-axis: Formation energy per atom
- Points: Candidate phases

**Construction:**
1. Plot all candidate phases
2. Construct lower convex hull
3. Phases on hull → stable
4. Phases above hull → energy above hull (Ehull > 0) → unstable

---

## Stability Metric

**Energy above hull (Ehull):**
- Ehull = 0 → On hull (stable)
- Ehull > 0 → Above hull by Ehull (unstable)
- Ehull < threshold (e.g., 25 meV/atom) → Possibly synthesizable

---

## Papers Using This

- [[sources/Lopes-2026-AERIS-Enthalpy]] — Convex hull analysis for fuel screening
- Implicit in [[sources/Gainaru-2026-NuclearAgents]] AERIS workflows

---

## Related Concepts

- [[PhaseStabilityScreening]] — Application
- [[DFTFormationEnthalpies]] — Input energies
- [[ConvexHullConstruction]] — Computational method

---

## Technical Details

**Computational implementation:**
- 2D: O(n log n) via Graham scan or Quickhull
- Higher dimensions: Qhull library

**Materials databases:**
- Materials Project
- OQMD (Open Quantum Materials Database)
- AFLOW

---

**Status:** Standard materials science tool — used in AERIS screening workflows
