# SmartSim

**Category:** Software Framework  
**Domain:** AI + HPC Integration

---

## Definition

ML coupling platform for HPC simulations. Enables online inference by deploying ML models alongside running simulations, typically for surrogate modeling or steering.

---

## Core Capabilities

- **Co-deployment:** ML models run on same allocation as simulation
- **In-memory exchange:** Redis-based data sharing (no file I/O)
- **Online inference:** Surrogates replace expensive subroutines
- **Workflow orchestration:** Launch and coordinate coupled components

---

## Use Cases

- **Surrogate models:** Replace physics solvers with ML approximations
- **Adaptive sampling:** ML guides parameter space exploration
- **Online training:** Update models during campaign

---

## Papers Referencing This

- [[sources/Xu-2026-Vigil]] — Mentioned as ML coupling platform (but Vigil focuses on monitoring, not inference)
- [[sources/Brewer-2026-AICoupledHPC]] — Likely included in AI-HPC workflow survey

---

## Related Concepts

- [[AICoupledHPCWorkflows]] — Broader category
- [[SurrogateModels]] — Primary use case
- [[In-SituAnalysis]] — Shared pattern of co-located computation

---

## Distinction from Vigil

- **SmartSim:** Forward inference (simulation → ML prediction)
- **Vigil:** Monitoring/assessment (simulation → LLM reasoning)

Both deploy AI alongside simulation, but serve different roles.

---

**Status:** Established framework — provides context for AI-HPC integration landscape
