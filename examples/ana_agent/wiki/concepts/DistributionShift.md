# Distribution Shift

**Category:** Statistical Phenomenon  
**Domain:** Machine Learning / Data Streams

---

## Definition

**Phenomenon where test/deployment data distribution differs from training data distribution.** Models trained on P_train(x, y) encounter data from P_deploy(x, y) where P_train ≠ P_deploy.

---

## Key Properties

1. **Covariate shift:** P(x) changes, P(y|x) stays same
2. **Concept drift:** P(y|x) changes (relationship evolves)
3. **Label shift:** P(y) changes, P(x|y) stays same
4. **Temporal aspect:** Distribution changes over time in operational systems

---

## Causes in Scientific Systems

- Evolving physical conditions
- Equipment degradation/upgrades
- Measurement calibration changes
- Exploration of new operational regimes
- Seasonal or environmental variations

---

## Papers Using This

- [[sources/Gainaru-2026-Apeiron]] — Addresses distribution shift via continual learning
- Implicit in all surrogate modeling papers (models assume stationarity)

---

## Related Concepts

- [[ConceptDrift]] — Specific type of distribution shift
- [[ContinualLearning]] — Adaptation to distribution shift
- [[DriftDetection]] — Identifying when shift occurs
- [[SurrogateModels]] — Vulnerable to distribution shift

---

## Mitigation Strategies

1. **Detection + adaptation** (Apeiron approach)
2. **Robust training** (domain generalization)
3. **Periodic retraining** (scheduled updates)
4. **Online learning** (continuous small updates)

---

**Status:** Fundamental ML challenge — drives need for continual learning systems
