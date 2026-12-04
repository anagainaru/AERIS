# Convex Hull Phase Screening

**Category:** Computational Chemistry Method  
**Domain:** Materials Stability Analysis  
**Source:** [[sources/Lopes-2026-AERIS-Enthalpy]]

---

## Method Description

**Computational method to identify thermodynamically stable material phases** by constructing convex hull in composition-energy space and computing energy above hull (Ehull).

---

## Procedure

### Step 1: Data Collection
- Gather candidate phases (structures + compositions)
- Compute formation energies (DFT or ML surrogate)
- Example: 100+ nuclear fuel candidates

### Step 2: Convex Hull Construction
1. Plot phases in composition-energy space
   - X-axis: Composition (e.g., fraction of element A)
   - Y-axis: Formation energy per atom
2. Construct lower convex hull (computational geometry)
3. Algorithm: Qhull, Scipy.spatial.ConvexHull

### Step 3: Stability Assessment
For each phase:
- **On hull (Ehull = 0):** Thermodynamically stable
- **Above hull (Ehull > 0):** Unstable by Ehull amount
- **Threshold:** Ehull < 25 meV/atom → potentially synthesizable

### Step 4: Screening Decision
- **Accept:** Ehull = 0 (proceed to detailed testing)
- **Reject:** Ehull >> 0 (eliminate from candidate pool)
- **Marginal:** Small Ehull (flag for expert review)

---

## AERIS Automation

**Agent workflow:**
1. Query materials databases for structures
2. Compute ΔHf via AERIS Enthalpy MCP
3. Run convex hull algorithm
4. Generate ranked candidate list
5. Flag stable phases for qualification pipeline

---

## Applications

- [[sources/Lopes-2026-AERIS-Enthalpy]] — Fuel qualification screening
- General: Any materials discovery/screening workflow

---

## Related Methods

- [[PhaseStabilityScreening]] — Application
- [[ConvexHull]] — Geometric concept
- [[DFTFormationEnthalpies]] — Input data

---

## Software Tools

- **pymatgen:** Python materials analysis library
- **Qhull:** Convex hull computation
- **Materials Project API:** Database access

---

**Status:** Standard materials science method — AERIS automates with agents
