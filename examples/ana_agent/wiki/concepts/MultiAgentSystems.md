# Multi-Agent Systems

**Category:** AI Architecture Pattern  
**Domain:** Scientific AI / Collaborative Agents

---

## Definition

**Multiple specialized agents collaborating** on complex tasks through division of labor, cross-validation, and information sharing. Each agent brings domain expertise or procedural capability.

---

## Collaboration Patterns

**Verification workflow:**
1. **Worker agent:** Performs research/computation
2. **Verification agent:** Validates outputs via citation tracing
3. **Result:** Cross-validated findings

**Specialization:**
- Domain-expert agents (thermochemistry, structure optimization)
- Procedural agents (workflow execution)
- Meta-agents (task decomposition, orchestration)

---

## Papers Using This

- [[sources/Gainaru-2026-NuclearAgents]] — **Multi-agent verification** evaluated
- [[sources/Lopes-2026-AERIS-Enthalpy]] — Autonomous agents reproduce DFT studies
- [[sources/Brewer-2026-AICoupledHPC]] — Multi-agent workflows in AI-HPC survey

---

## Related Concepts

- [[CorrectnessVerification]] — Verification agent validates worker outputs
- [[AgenticWorkflows]] — Agents orchestrate complex pipelines
- [[FoundationModelInterchangeability]] — Agents built on replaceable models

---

## Advantages

1. **Specialization:** Each agent focuses on specific domain/task
2. **Validation:** Cross-checking reduces errors
3. **Scalability:** Distribute work across agents
4. **Modularity:** Replace/upgrade individual agents

---

## AERIS Context

**4 specialist nuclear-fuel agents evaluated:**
- Open-ended research
- Deterministic workflows
- Domain-expert benchmarks
- Each with knowledge vault + skills + verification

Multi-agent collaboration path forward for AERIS ecosystem.

---

**Status:** Emerging pattern in scientific AI — AERIS demonstrates nuclear science application
