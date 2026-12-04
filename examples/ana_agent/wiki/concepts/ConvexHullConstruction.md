# Convex Hull Construction

**Category:** Computational Geometry Algorithm  
**Domain:** Materials Stability Analysis

---

## Definition

**Algorithm for computing the convex hull** of points in energy-composition space. Identifies thermodynamically stable phases (points on lower hull).

---

## Algorithms

**2D:**
- Graham scan: O(n log n)
- Quickhull: O(n log n) average

**Higher dimensions:**
- Qhull library (standard implementation)
- O(n^(d/2)) where d = dimension

---

## Application

**Phase stability screening:**
1. Plot candidate phases in composition-energy space
2. Construct lower convex hull
3. Phases on hull → energy above hull (Ehull) = 0 → stable
4. Phases above hull → Ehull > 0 → unstable

---

## Papers Using This

- [[sources/Lopes-2026-AERIS-Enthalpy]] — Convex hull for fuel screening
- Implicit in [[sources/Gainaru-2026-NuclearAgents]] AERIS workflows

---

## Related Concepts

- [[ConvexHull]] — Geometric concept
- [[PhaseStabilityScreening]] — Application
- [[DFTFormationEnthalpies]] — Input energies

---

## Implementation

**Libraries:**
- Qhull (C++)
- Scipy.spatial.ConvexHull (Python)
- pymatgen (materials science toolkit)

---

**Status:** Computational method — enables automated stability analysis
