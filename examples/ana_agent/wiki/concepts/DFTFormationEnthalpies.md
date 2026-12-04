# DFT Formation Enthalpies

**Category:** Computational Chemistry Property  
**Domain:** Nuclear Materials / Thermochemistry

---

## Definition

**Formation enthalpy (ΔHf) computed via Density Functional Theory (DFT).** Measures energy released/absorbed when compound forms from constituent elements. Critical for predicting phase stability.

---

## Why Important

**Phase stability screening:**
- Negative ΔHf → thermodynamically stable
- Positive ΔHf → unstable (decomposes)
- Screening criterion for nuclear fuel candidates

**Computational approach:**
```
ΔHf(compound) = E(compound) - Σ E(elements)
```

Where E computed via DFT (VASP, Quantum Espresso, etc.).

---

## AERIS Enthalpy

**ML surrogate model** ([[sources/Lopes-2026-AERIS-Enthalpy]]):
- Trained on DFT database
- Predicts ΔHf without running full DFT
- Exposed via MCP server
- Agents query for rapid screening

**Agent workflow:**
1. Extract structure from database
2. Query AERIS Enthalpy MCP
3. Get predicted ΔHf
4. Screen based on stability

---

## Papers Using This

- [[sources/Lopes-2026-AERIS-Enthalpy]] — **ML model for formation enthalpy prediction**
- [[sources/Gainaru-2026-NuclearAgents]] — Agents use in qualification workflows

---

## Related Concepts

- [[AcceleratedFuelQualification]] — Application
- [[PhaseStabilityScreening]] — Use case
- [[ModelContextProtocol]] — Interface to ML model
- [[AutonomousAgentReproduction]] — Agents reproduce DFT studies

---

## Technical Details

**DFT codes:** VASP, Quantum Espresso, CASTEP  
**ML approach:** Graph neural networks on atomic structures  
**Accuracy:** Competitive with DFT at fraction of cost  

---

**Status:** Key property for nuclear materials — AERIS enables agent-driven prediction
