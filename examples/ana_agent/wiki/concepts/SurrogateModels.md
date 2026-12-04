# Surrogate Models

**Category:** ML Application Pattern  
**Domain:** Scientific Computing / HPC

---

## Definition

**ML models that approximate expensive computations**, replacing physics solvers or simulations with fast predictions. Trade accuracy for speed — trained on high-fidelity data, used for rapid exploration.

---

## Use Cases

1. **Subroutine replacement:** ML replaces physics solver within simulation
2. **Campaign exploration:** Surrogate covers parameter space, guides next runs
3. **Uncertainty quantification:** Fast ensemble generation
4. **Real-time control:** Online predictions for steering

---

## Training Pattern

**Offline phase:**
1. Run high-fidelity simulations
2. Collect input-output pairs
3. Train ML model

**Online phase:**
1. Query surrogate for predictions
2. Optionally refine with new data

---

## Papers Using This

- [[sources/Recycler-InTransitML]] — Train surrogates in-transit from campaign data
- [[sources/Brewer-2026-AICoupledHPC]] — Surrogates as AI-in-HPC pattern
- [[sources/Lopes-2026-AERIS-Enthalpy]] — AERIS Enthalpy as thermochemistry surrogate

---

## Related Concepts

- [[AICoupledHPCWorkflows]] — Integration pattern
- [[SmartSim]] — Infrastructure for deploying surrogates
- [[DFTFormationEnthalpies]] — Example: ML replaces DFT

---

## Accuracy vs. Speed Trade-off

**High-fidelity (DFT, CFD):** Accurate, expensive  
**Surrogate (ML):** Fast, approximate

**Key question:** Where is accuracy acceptable? Surrogates for exploration, high-fidelity for final validation.

---

**Status:** Core AI-HPC pattern — appears across multiple papers
