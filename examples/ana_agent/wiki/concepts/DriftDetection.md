# Drift Detection

**Category:** Machine Learning Method  
**Domain:** Continual Learning / Operational ML

---

## Definition

**Statistical methods to identify when distribution shift or concept drift occurs** in data streams. Monitors incoming data/predictions to detect when model assumptions break.

---

## Key Methods

1. **Adaptive windowing:** Sliding window comparison of statistics
2. **Change-point tests:** Statistical tests for distribution changes (CUSUM, Page-Hinkley)
3. **Performance monitoring:** Track accuracy/error rates over time
4. **Distance metrics:** Compare distributions (KL-divergence, Wasserstein)

---

## Apeiron Implementation

**Three drift detectors provided:**
- Statistical change-point tests
- Adaptive windowing methods
- Pluggable interface for custom detectors

---

## Papers Using This

- [[sources/Gainaru-2026-Apeiron]] — **Primary implementation:** Drift detection triggers continual learning

---

## Related Concepts

- [[ConceptDrift]] — Phenomenon being detected
- [[DistributionShift]] — Underlying cause
- [[ContinualLearning]] — Action taken after detection
- [[DriftTriggeredRetraining]] — Event-driven updates

---

## Detection vs. Adaptation

**Two-phase process:**
1. **Detection:** Identify that drift occurred (statistical test)
2. **Adaptation:** Update model to handle new distribution (continual learning)

Apeiron couples both phases in unified framework.

---

**Status:** Core Apeiron component — enables event-driven model updates
