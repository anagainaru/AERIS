# Operator Dataflow Scheduling

**Category:** Computational Method  
**Domain:** In-Situ Analysis Infrastructure  
**Source:** [[sources/Xu-2026-DerivedOperators]]

---

## Method Description

**Declarative dataflow execution of derived quantity operators** with automatic dependency resolution, shared-subexpression elimination, and metadata-driven optimization.

---

## Procedure

### Phase 1: Operator Graph Definition
1. User declares operators (what to compute)
2. System extracts dependencies (which fields/operators required)
3. Builds directed acyclic graph (DAG)

Example:
```
velocity_field (input)
    ├─> vorticity = curl(velocity)
    │       └─> enstrophy = sum(vorticity²)
    └─> variance = var(velocity)
```

### Phase 2: Optimization
1. **Shared-subexpression elimination:** Identify common subgraphs
2. **Caching:** Compute once, reuse multiple times
3. **Cost-based scheduling:** Prioritize cheap operators

### Phase 3: Execution
1. **Topological sort:** Order operators by dependencies
2. **Parallel evaluation:** Independent operators run concurrently
3. **Result caching:** Store intermediates for downstream operators

---

## Metadata-Driven Scheduling

**Operator metadata guides decisions:**
- **Independent operators:** No temporal state → safe to parallelize
- **Dependent operators:** Requires history → sequential with checkpointing
- **Cost estimates:** Schedule expensive operators conditionally

---

## Applications

- [[sources/Xu-2026-DerivedOperators]] — Infrastructure foundation
- [[sources/Xu-2026-Vigil]] — Trigger evaluation uses operator dataflow

---

## Advantages

1. **Declarative:** User specifies *what*, not *how*
2. **Efficient:** Automatic optimization (no manual tuning)
3. **Scalable:** Sub-10 μs overhead per timestep
4. **Portable:** Same operators across codes

---

## Implementation (COEUS-Adapter)

- ADIOS2 plugin (attaches to I/O path)
- Dataflow engine with coroutine runtime
- ~20 lines of code integration per simulation

---

**Status:** Infrastructure method — enables scalable in-situ operator evaluation
