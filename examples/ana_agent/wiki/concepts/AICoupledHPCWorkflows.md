# AI-Coupled HPC Workflows

**Category:** Integration Pattern  
**Domain:** AI + HPC Convergence

---

## Definition

**Workflows integrating AI/ML models with HPC simulations** for steering, surrogate modeling, online analysis, or decision-making. Bidirectional coupling: simulations feed ML, ML guides simulations.

---

## Taxonomy (Brewer et al.)

**Three coupling modes:**

1. **AI-in-HPC:** ML embedded within simulation
   - Example: Surrogate models replace physics subroutines
   
2. **AI-out-HPC:** ML orchestrates simulation campaigns
   - Example: Adaptive sampling, parameter space exploration

3. **AI-alongside-HPC:** Online co-processing
   - Example: In-transit analysis, monitoring

---

## Papers Using This

- [[sources/Brewer-2026-AICoupledHPC]] — **Primary taxonomy paper**
- [[sources/Xu-2026-Vigil]] — AI-alongside (monitoring)
- [[sources/Recycler-InTransitML]] — AI-out (campaign orchestration)
- [[sources/Lopes-2026-AERIS-Enthalpy]] — AI-out (agentic research)

---

## Related Concepts

- [[AgenticWorkflows]] — Agent-driven orchestration
- [[SurrogateModels]] — AI-in-HPC use case
- [[In-TransitStreaming]] — Infrastructure for coupling
- [[MultiscaleOrchestration]] — Multi-resolution AI-HPC integration

---

## Infrastructure Requirements

- **Data exchange:** In-memory (SmartSim), in-transit (ADIOS2)
- **Co-deployment:** Models run on same allocation
- **Synchronization:** Coordinated execution
- **Fault tolerance:** Handle failures in coupled system

---

**Status:** Foundational taxonomy — connects multiple AI-HPC papers
