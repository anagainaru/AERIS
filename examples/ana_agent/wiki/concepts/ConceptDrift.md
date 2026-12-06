# Concept Drift

**Category:** Machine Learning Phenomenon  
**Domain:** Continual Learning / Model Degradation

---

## Definition

**Distribution shift where incoming data diverges from training distribution**, causing model performance degradation. Umbrella term covering various forms of non-stationarity in data streams.

---

## Key Properties

1. **Causes:** Changing operating conditions, equipment aging, calibration drift, new regimes
2. **Impact:** Trained models become inaccurate as reality evolves beyond training data
3. **Operational consequence:** Surrogates, digital twins, control models degrade silently

---

## Types

**Gradual drift:** Slow distribution changes  
**Abrupt drift:** Sudden regime shifts  
**Incremental drift:** Step-wise changes  
**Recurring drift:** Cyclical patterns

---

## Papers Using This

- [[sources/Gainaru-2026-Apeiron]] — **Primary source:** Apeiron framework for drift detection + adaptation
- Applies to: Particle accelerators, fusion devices, climate models, nuclear reactors

---

## Related Concepts

- [[DistributionShift]] — Broader category (concept drift is specific type)
- [[DriftDetection]] — Methods to identify when drift occurs
- [[ContinualLearning]] — Adaptation strategy for drifting distributions
- [[CatastrophicForgetting]] — Risk when adapting to drift

---

## Detection Methods

- Statistical change-point tests
- Adaptive windowing
- Performance monitoring
- Distribution comparison metrics

---

**Status:** Core Apeiron concept — operational ML challenge in scientific facilities
