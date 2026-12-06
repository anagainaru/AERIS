# Catastrophic Forgetting

**Category:** Machine Learning Phenomenon  
**Domain:** Continual Learning / Neural Networks

---

## Definition

**Abrupt loss of previously learned knowledge** when neural networks are trained on new tasks or data distributions. Models "forget" old tasks while learning new ones.

---

## Key Properties

1. **Cause:** Neural network weights optimized for new task overwrite information needed for old tasks
2. **Severity:** Can be complete (100% accuracy drop on old tasks)
3. **Stability-plasticity dilemma:** Trade-off between retaining old knowledge vs. learning new

---

## Example

```
Task A: Classify images of cats/dogs → 95% accuracy
Train on Task B: Classify images of cars/trucks
Test on Task A again → 20% accuracy (forgot cats/dogs!)
```

---

## Papers Using This

- [[sources/Gainaru-2026-Apeiron]] — Mitigation via continual learning strategies
- Mentioned in context of continual learning frameworks (Avalanche, Continuum, etc.)

---

## Related Concepts

- [[ContinualLearning]] — Field addressing catastrophic forgetting
- [[LossOfPlasticity]] — Opposite problem (can't learn new)
- [[ElasticWeightConsolidation]] — Mitigation method
- [[ReplayMethods]] — Mitigation method

---

## Mitigation Strategies

**Regularization-based:**
- [[ElasticWeightConsolidation]] (EWC) — Protect important weights
- Synaptic intelligence

**Replay-based:**
- [[ReplayMethods]] — Interleave past data with new
- Generative replay (synthesize past data)

**Architecture-based:**
- Dedicated capacity per task
- Progressive neural networks

---

## Trade-off

**Excess stability → Avoids forgetting but loses [[LossOfPlasticity]]**  
**Excess plasticity → Learns new well but causes catastrophic forgetting**

Optimal continual learning balances both.

---

**Status:** Core challenge in continual learning — Apeiron provides mitigation strategies
