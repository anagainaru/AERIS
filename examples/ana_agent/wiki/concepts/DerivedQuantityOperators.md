# Derived Quantity Operators

**Category:** Computational Framework  
**Domain:** In-Situ Analysis Infrastructure

---

## Definition

**Dataflow graph of physics-semantic transformations** that compute derived quantities from raw simulation fields. Declarative operator specification with automatic dependency resolution and shared-subexpression optimization.

---

## Framework Properties

1. **Declarative:** User specifies *what* to compute, not *how*
2. **Dataflow execution:** Operators executed in dependency order
3. **Caching:** Shared subexpressions computed once
4. **Metadata-driven:** Operator dependencies/costs annotated

---

## Operator Classification

**Independent operators:**
- Compute from current timestep only
- Stateless (vorticity, variance, gradients)
- Used in Vigil triggers

**Dependent operators:**
- Require temporal history
- Stateful (time derivatives, running averages)

---

## Example Operator Graph

```
velocity_field (input)
    ├─> vorticity = curl(velocity)
    │       └─> enstrophy = sum(vorticity²)
    └─> variance = var(velocity)
            └─> TRIGGER: variance > threshold
```

Shared velocity field read once, multiple operators consume.

---

## Papers Using This

- [[sources/Xu-2026-DerivedOperators]] — **Foundation paper:** Operator framework
- [[sources/Xu-2026-Vigil]] — **Application:** Vigil triggers use operator framework

---

## Related Concepts

- [[DerivedQuantities]] — What operators compute
- [[IndependentOperators]] — Stateless subset
- [[DependentOperators]] — Stateful subset
- [[OperatorMetadata]] — Enables optimization
- [[BlockLevelReductions]] — Scalable operator pattern

---

## Implementation (COEUS-Adapter)

**Integration:**
- ADIOS2 plugin
- Attaches to I/O path (~20 lines of code)
- Sub-10 μs overhead per timestep
- Dataflow engine schedules operator execution

---

**Status:** Infrastructure foundation — enables Vigil's trigger phase
