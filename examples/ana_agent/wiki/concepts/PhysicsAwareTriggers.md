# Physics-Aware Triggers

**Category:** Scientific Computing / Monitoring  
**Domain:** HPC Simulation Monitoring

---

## Definition

Deterministic boolean expressions evaluated over physics-semantic derived quantities to detect anomalous simulation behavior. Trigger conditions encode domain knowledge (stability bounds, conservation laws, statistical baselines) as runtime assertions.

---

## Three Trigger Families

1. **Stability Bounds**
   - Variance thresholds to catch numerical divergence
   - Example: `variance(velocity) > 10^6 * baseline`

2. **Conservation Checks**
   - Physical ratio constraints (energy, mass, momentum)
   - Example: `eps_numerical / eps_total > 0.05` (excessive dissipation)

3. **Statistical Measures**
   - Distributional shifts from baseline
   - Example: `abs(mean - baseline_mean) > 3 * baseline_stddev`

---

## Key Properties

- **Deterministic:** No ML training required
- **Low overhead:** Sub-10 microsecond evaluation per timestep
- **Physics-grounded:** Encode domain expert knowledge
- **Scalable:** Operate on block-level reductions, not full fields

---

## Papers Using This

- [[sources/Xu-2026-Vigil]] — Trigger phase of Trigger-Render-Reason architecture
- [[sources/Xu-2026-DerivedOperators]] — Infrastructure for computing trigger inputs

---

## Related Concepts

- [[DerivedQuantities]] — Computed inputs to trigger conditions
- [[TriggerRenderReason]] — Architecture using physics triggers + LLM agents
- [[ConservationChecks]] — Specific trigger family
- [[MonitorDetectTrigger]] — Broader monitoring paradigm

---

## Advantages Over ML-Based Detection

- No training data required
- Interpretable conditions
- Portable across codes
- Negligible runtime cost

---

**Status:** Core concept from Vigil — combines physics domain knowledge with runtime monitoring
