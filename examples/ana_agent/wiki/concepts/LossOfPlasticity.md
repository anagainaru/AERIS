# Loss of Plasticity

**Category:** Machine Learning Phenomenon  
**Domain:** Continual Learning / Neural Networks

---

## Definition

**Degradation of a neural network's ability to learn new information** after extended training or adaptation. Network becomes "rigid" and cannot absorb new patterns effectively.

---

## Key Properties

1. **Cause:** Excessive stability mechanisms (over-regularization, strong constraints)
2. **Symptom:** New task learning is slow or plateaus at poor performance
3. **Opposite of:** [[CatastrophicForgetting]] (can't learn new vs. forgets old)

---

## Mechanism

When continual learning methods over-prioritize stability:
- Weights become "frozen" to protect old knowledge
- Network lacks capacity to represent new patterns
- Gradient flow to important parameters blocked

---

## Papers Using This

- [[sources/Gainaru-2026-Apeiron]] — Mentioned as risk of excess stability in CL

---

## Related Concepts

- [[CatastrophicForgetting]] — Opposite problem (too much plasticity)
- [[ContinualLearning]] — Must balance plasticity and stability
- [[ElasticWeightConsolidation]] — Can cause plasticity loss if too aggressive

---

## Stability-Plasticity Dilemma

```
Too much plasticity → Catastrophic forgetting (forget old)
Too much stability  → Loss of plasticity (can't learn new)
Optimal CL         → Balance both
```

---

## Detection

- Monitor learning curves on new tasks
- If adaptation is unusually slow/flat → possible plasticity loss
- Compare to fresh model performance on new task

---

## Mitigation

1. **Dynamic capacity allocation:** Add new parameters when needed
2. **Selective regularization:** Protect only critical weights, not all
3. **Gradual constraint relaxation:** Reduce stability over time
4. **Reset mechanisms:** Periodically refresh some parameters

---

**Status:** Important CL failure mode — Apeiron's composable strategies help balance
