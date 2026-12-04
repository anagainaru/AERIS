# Phase Stability Screening

**Category:** Materials Science Process  
**Domain:** Nuclear Fuel Qualification

---

## Definition

**Computational screening to identify thermodynamically stable material phases.** Predicts whether candidate compounds will decompose or remain stable under reactor conditions.

---

## Screening Criterion

**Formation enthalpy:**
- ΔHf < 0 → Stable phase
- ΔHf > 0 → Unstable (decomposes to elements/other phases)

**Convex hull analysis:**
- Phase on lower convex hull → stable
- Phase above hull → metastable or unstable

---

## Application to Fuel Qualification

**Early-stage screening:**
1. Generate candidate fuel compositions
2. Compute formation enthalpies (DFT or ML)
3. Filter unstable phases
4. Proceed to detailed testing for stable candidates only

**Value:** Avoid expensive testing of unstable materials.

---

## AERIS Implementation

**Agents automate screening** ([[sources/Lopes-2026-AERIS-Enthalpy]]):
- Query materials databases for structures
- Compute ΔHf via AERIS Enthalpy MCP
- Apply stability criteria
- Generate ranked candidate list

---

## Papers Using This

- [[sources/Lopes-2026-AERIS-Enthalpy]] — Automated phase stability screening
- [[sources/Gainaru-2026-NuclearAgents]] — AERIS agents for qualification workflows

---

## Related Concepts

- [[DFTFormationEnthalpies]] — Key input property
- [[AcceleratedFuelQualification]] — Application goal
- [[ConvexHull]] — Stability analysis method
- [[NuclearFuelQualification]] — Broader process

---

**Status:** Computational screening workflow — AERIS automates with agents
