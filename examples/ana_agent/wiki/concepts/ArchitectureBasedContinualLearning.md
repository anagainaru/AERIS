# Architecture-Based Continual Learning

**Category:** Continual Learning Approach  
**Domain:** Neural Network Design

---

## Definition

**Continual learning methods that allocate dedicated neural network capacity** for each task or distribution. Avoids forgetting by using separate parameters for different knowledge.

---

## Key Approaches

1. **Progressive Neural Networks:** Add new columns per task, frozen old columns
2. **Dynamic expansion:** Grow network when needed (new neurons/layers)
3. **Task-specific modules:** Route to different sub-networks per task
4. **Mixture of experts:** Specialize experts on different data regions

---

## Mechanism

```
Task A: Use parameters θ_A
Task B: Use parameters θ_B (separate from θ_A)
Test: Route to appropriate parameters or ensemble
```

**Result:** No interference between tasks → no catastrophic forgetting

---

## Papers Using This

- [[sources/Gainaru-2026-Apeiron]] — Architecture-based methods mentioned as CL category

---

## Related Concepts

- [[ContinualLearning]] — Broader field
- [[CatastrophicForgetting]] — Problem architecture-based methods avoid
- [[ElasticWeightConsolidation]] — Alternative (regularization)
- [[ReplayMethods]] — Alternative (data-based)

---

## Advantages / Disadvantages

**Advantages:**
- Strong forgetting prevention (parameters don't interfere)
- Clear task boundaries
- Modular and interpretable

**Disadvantages:**
- Network size grows over time (scalability)
- Requires knowing task boundaries
- Cannot leverage transfer between tasks (isolated parameters)
- Higher memory footprint

---

## When to Use

- Clear task boundaries
- Memory is not limiting factor
- Forgetting prevention is critical
- Tasks are distinct (little transfer expected)

---

**Status:** CL category complementing regularization and replay approaches
