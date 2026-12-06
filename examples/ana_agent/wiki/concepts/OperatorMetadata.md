# Operator Metadata

**Category:** System Design Element  
**Domain:** Derived Quantity Infrastructure

---

## Definition

**Metadata attached to derived quantity operators** describing dependencies, computational cost, statefulness, and usage patterns. Enables runtime scheduling and optimization.

---

## Metadata Fields (from Xu-2026-DerivedOperators)

**Dependency information:**
- Input fields required
- Other operators depended on
- Independent vs. dependent classification

**Computational properties:**
- Operation type (spatial derivative, reduction, etc.)
- Expected cost (FLOPs, memory)
- Parallelization hints

**State requirements:**
- Stateless (independent operator)
- Stateful (requires history/accumulation)

---

## Use Cases

1. **Dataflow scheduling:** Order operator evaluation based on dependencies
2. **Shared-subexpression elimination:** Reuse computed intermediates
3. **Trigger optimization:** Identify cheap triggers for always-on evaluation
4. **State management:** Checkpoint dependent operators for restart

---

## Papers Using This

- [[sources/Xu-2026-DerivedOperators]] — Operator framework with metadata
- [[sources/Xu-2026-Vigil]] — Triggers use independent operators (metadata-informed)

---

## Related Concepts

- [[DerivedQuantities]] — What metadata describes
- [[IndependentOperators]] — Classified via metadata
- [[DependentOperators]] — Classified via metadata
- [[BlockLevelReductions]] — Cost metadata guides placement

---

**Status:** Infrastructure detail — enables scalable operator systems
