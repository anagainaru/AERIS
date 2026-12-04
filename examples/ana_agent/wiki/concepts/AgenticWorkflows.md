# Agentic Workflows

**Category:** Orchestration Pattern  
**Domain:** AI Agents + Scientific Computing

---

## Definition

**Autonomous agents managing complex multi-step scientific workflows** through planning, tool invocation, and adaptive decision-making. Agents decompose tasks, invoke tools, and iterate toward goals.

---

## Characteristics

1. **Autonomous:** Minimal human intervention after task specification
2. **Tool-using:** Agents invoke computational tools (databases, models, simulators)
3. **Adaptive:** Adjust strategy based on intermediate results
4. **Multi-step:** Coordinate sequences of operations

---

## Examples from Papers

**AERIS Enthalpy** ([[sources/Lopes-2026-AERIS-Enthalpy]]):
- Agents autonomously reproduce published DFT formation enthalpy studies
- Query databases → extract structures → compute properties → validate

**Nuclear Science Agents** ([[sources/Gainaru-2026-NuclearAgents]]):
- Open-ended research workflows
- Deterministic workflow execution
- Multi-agent verification

---

## Papers Using This

- [[sources/Lopes-2026-AERIS-Enthalpy]] — Thermochemistry workflows
- [[sources/Gainaru-2026-NuclearAgents]] — AERIS framework workflows
- [[sources/Brewer-2026-AICoupledHPC]] — AI-out-HPC category

---

## Related Concepts

- [[MultiAgentSystems]] — Collaborative agent workflows
- [[KnowledgeVaults]] — Knowledge source for workflows
- [[SkillLibrary]] — Procedural units agents invoke
- [[AICoupledHPCWorkflows]] — Broader HPC integration

---

## Infrastructure Pattern

```
Task → Agent (plan) → Tool calls → Validation → Iteration
```

**Key capability:** Agents plan dynamically, not following rigid scripts.

---

**Status:** Emerging pattern in scientific AI — AERIS demonstrates nuclear science application
