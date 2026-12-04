# Derived Quantities

**Category:** Scientific Computing Pattern  
**Domain:** In-Situ Analysis / HPC

---

## Definition

**Physics-semantic quantities computed from raw simulation fields.** Not directly output by simulation, but calculated on-demand from primitive variables (velocity, pressure, temperature, etc.).

---

## Examples

**Fluid dynamics:**
- **Vorticity:** ∇ × v (rotation of velocity field)
- **Q-criterion:** Measure of vortex strength
- **Enstrophy:** Squared vorticity
- **Energy dissipation rate:** ε = ν ⟨|∇v|²⟩

**Statistical:**
- **Variance:** σ² = ⟨(x - μ)²⟩
- **Spatial gradients:** ∂u/∂x, ∂T/∂y

**Conservation budgets:**
- **Numerical dissipation:** εₙᵤₘ vs. εₜₒₜₐₗ

---

## Two Categories

**Independent operators** ([[sources/Xu-2026-DerivedOperators]]):
- Compute from current timestep data only
- No temporal coupling
- Example: vorticity, variance

**Dependent operators:**
- Require history (time derivatives, running averages)
- Stateful computation
- Example: Δu/Δt, moving average

---

## Papers Using This

- [[sources/Xu-2026-DerivedOperators]] — **Foundation paper** defining operator framework
- [[sources/Xu-2026-Vigil]] — Uses derived quantities as trigger inputs
- [[sources/Cernuda-2024-Hades]] — Active storage for derived quantity computation

---

## Related Concepts

- [[DerivedQuantityOperators]] — Computational framework
- [[PhysicsAwareTriggers]] — Consumers of derived quantities
- [[IndependentOperators]] — Stateless subset
- [[DependentOperators]] — Stateful subset

---

## Why Important

Raw simulation outputs (velocity, pressure) don't directly reveal physics phenomena. **Derived quantities expose physics-semantic features** (vortices, instabilities, dissipation) that experts care about.

Vigil's triggers operate on derived quantities, not raw fields.

---

**Status:** Foundational concept — connects 3+ papers in knowledge graph
