# Elastic Weight Consolidation (EWC)

**Category:** Continual Learning Method  
**Domain:** Machine Learning / Neural Networks

---

## Definition

**Regularization-based continual learning method** that protects important weights from large updates when learning new tasks. Uses Fisher information to identify which parameters are critical for old tasks.

---

## Key Mechanism

1. **After learning task A:** Compute Fisher information matrix (which weights matter for A)
2. **When learning task B:** Add regularization penalty preventing large changes to important weights
3. **Result:** New task learned while preserving old task performance

**Mathematical formulation:**
```
Loss = Loss_new_task + λ Σ F_i (θ_i - θ*_i)²
```
Where F_i = Fisher information, θ*_i = old optimal weights

---

## Properties

- **Regularization-based:** No data replay needed
- **Selective protection:** Only important weights constrained
- **Trade-off:** Balance λ (too high → [[LossOfPlasticity]], too low → [[CatastrophicForgetting]])

---

## Papers Using This

- [[sources/Gainaru-2026-Apeiron]] — EWC available as continual learning strategy

---

## Related Concepts

- [[ContinualLearning]] — Broader field
- [[CatastrophicForgetting]] — Problem EWC addresses
- [[ReplayMethods]] — Alternative CL approach
- [[ArchitectureBasedContinualLearning]] — Another CL category

---

## Advantages / Disadvantages

**Advantages:**
- No past data storage needed
- Computationally efficient
- Theoretically grounded (Fisher information)

**Disadvantages:**
- Must compute/store Fisher matrix
- Can cause plasticity loss if over-regularized
- Assumes quadratic loss landscape

---

**Status:** Classic CL method — available in Apeiron framework
