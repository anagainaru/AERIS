# Replay Methods

**Category:** Continual Learning Technique  
**Domain:** Machine Learning / Catastrophic Forgetting Mitigation

---

## Definition

**Continual learning approach that interleaves past data with new data during training** to prevent catastrophic forgetting. Maintains memory buffer of old examples and mixes them with new training batches.

---

## Key Variants

1. **Experience Replay:** Store actual past examples
2. **Generative Replay:** Use generative model to synthesize past data
3. **Constrained Replay:** Select representative subset (core-sets, clustering)

---

## Mechanism

```
Training on new task:
  For each mini-batch:
    1. Sample new task data (e.g., 80%)
    2. Sample from replay buffer (e.g., 20%)
    3. Train on combined batch
Result: Model sees old examples while learning new → reduces forgetting
```

---

## Papers Using This

- [[sources/Gainaru-2026-Apeiron]] — Replay methods available as CL strategy

---

## Related Concepts

- [[ContinualLearning]] — Broader category
- [[CatastrophicForgetting]] — Problem replay addresses
- [[ElasticWeightConsolidation]] — Alternative (regularization-based)
- [[ArchitectureBasedContinualLearning]] — Another CL category

---

## Advantages / Disadvantages

**Advantages:**
- Effective at preventing forgetting
- Conceptually simple
- Works well empirically

**Disadvantages:**
- Requires storing past data (memory/privacy concerns)
- Computational cost of replaying
- Deciding what/how much to store (buffer size, selection strategy)

---

## Buffer Management Strategies

- **Random reservoir:** Randomly replace old samples
- **Core-set selection:** Keep representative examples
- **Recency-based:** Keep recent examples
- **Importance sampling:** Keep high-loss examples

---

**Status:** Popular CL method — complementary to EWC (data-based vs. regularization)
