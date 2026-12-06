# SciVisAgentBench

**Category:** Benchmark / Dataset  
**Domain:** Scientific Visualization + AI

---

## Definition

**Expert-authored benchmark for evaluating agents on scientific visualization tasks.** Tests agent ability to construct visualization pipelines, interpret results, and answer domain questions.

---

## Context

Referenced in [[sources/Xu-2026-Vigil]] as prior work on visualization agents. Vigil builds on this by:
- Adding tool-use capability (agent controls visualization)
- Applying to runtime monitoring (not just analysis)
- Focusing on simulation correctness, not exploration

---

## Related Work

**Vigil contributions beyond SciVisAgentBench:**
1. Agent-controlled rendering (not fixed pipelines)
2. Trigger-gated invocation (not every frame)
3. Physics-aware triggers (domain semantics)
4. Cross-domain generality (4 codes, zero training)

---

## Papers Referencing This

- [[sources/Xu-2026-Vigil]] — Builds on SciVisAgentBench foundation

---

## Related Concepts

- [[VisualizationAsAgentInterface]] — Agents reasoning over vis
- [[AgentDrivenVisualization]] — Agents control rendering
- [[MultimodalLLMAgents]] — VLMs for scientific visuals

---

**Status:** Prior benchmark — Vigil extends to runtime monitoring context
