# Gainaru et al. 2026 — AI Agents for Nuclear Science

**Citation:** Ana Gainaru, Togo Odbadrakh, Cade Finney, Angel Diaz Abreu, Miguel Kirby, Kory Linton, Denise Adorno Lopes. "AI Agents for Nuclear Science: Evaluation of Vaults, Skills, and Multi-Agent Verification." SC26 Workshops, November 15-20, 2026, Chicago, Illinois, USA.

**Source:** `papers/raw/TPC_SC26_agents.pdf`  
**Paper Type:** Scientific AI agents / Nuclear science  
**Date Added:** 2026-12-02

---

## Core Contribution

**Evaluation of scientific agents for nuclear fuel research** across 4 specialist agents, measuring impact of:
1. **Knowledge vaults** (structured domain repositories)
2. **Reusable skills** (validated procedural units)
3. **Correctness verification** (citation tracing, multi-agent validation)

**Key finding:** Knowledge vaults + skills improve quality 1.2-1.5x more than they increase cost (across 5 foundation models)

---

## AERIS Framework Architecture

**6 components (see Fig. 1):**

1. **Foundation LLM** — interchangeable reasoning core (plans, decomposes, decides)
2. **Knowledge Vault** — structured, continuously updated domain references
3. **Skill Library** — reusable validated operations
4. **Models** — domain/surrogate models (quantitative data generation/validation)
5. **Verification Agent** — traces citations, validates outputs
6. **Continual Learning Hooks** — keep agents synchronized with evolving software/docs

**Design principle:** Separate general reasoning (foundation model) from domain knowledge (vault/skills). Foundation models are replaceable; domain knowledge is durable.

---

## Evaluation Scope

**Four nuclear-fuel specialist agents:**
- Open-ended research
- Deterministic workflow execution
- Domain-expert benchmarks
- Cost-performance analysis (5 foundation models tested)

**Verification approach:**
- Correctness-verification agent traces cited references
- Reduces relative grading error vs. manual evaluation
- Path toward collaborative multi-agent systems

---

## Connection to [[sources/Lopes-2026-AERIS-Enthalpy]]

**THIS IS THE SAME AERIS FRAMEWORK!**
- AERIS Enthalpy = thermochemistry reasoning model
- This paper = broader AERIS agent architecture
- Both papers share authors (Ana Gainaru, Denise Adorno Lopes, Kory Linton)
- AERIS framework spans multiple nuclear science applications

**AERIS = Accelerated Research Infrastructure for Science**

---

## Key Concepts

- [[KnowledgeVaults]] — structured domain repositories for agents
- [[SkillLibrary]] — reusable validated operations
- [[CorrectnessVerification]] — trace citations, validate outputs
- [[MultiAgentSystems]] — collaborative agents with verification
- [[ContinualLearning]] — agents adapt to evolving software/docs
- [[FoundationModelInterchangeability]] — reasoning core is replaceable

---

## Related Benchmarks (mentioned)

- ScienceAgentBench — data-driven discovery
- DiscoveryBench — hypothesis discovery
- CORE-Bench — computational reproducibility
- GPQA — graduate-level reasoning

---

## Connections Across Papers

**AERIS appears in TWO papers now:**
1. [[sources/Lopes-2026-AERIS-Enthalpy]] — AERIS Enthalpy (thermochemistry MCP server)
2. [[sources/Gainaru-2026-NuclearAgents]] — AERIS framework architecture (this paper)

**Shared pattern:** Domain knowledge exposed as services/vaults, foundation model orchestrates

**Team:** Oak Ridge National Laboratory Nuclear Energy division

---

## Technical Details

**Cost-benefit analysis:**
- Vaults + skills improve quality 1.2-1.5x
- Cost increase < quality improvement (favorable trade-off)
- Evaluated across 5 foundation models (model-agnostic benefits)

**Verification:**
- Citation tracing reduces grading error
- Validates against trusted sources
- Multi-agent cross-validation

---

## Significance for Ana Agent

**This paper documents the broader AERIS ecosystem** that multiple nuclear science agents (including AERIS Enthalpy) are built on.

**Architecture lessons:**
- Separate reasoning from domain knowledge
- Vaults + skills improve reliability cost-effectively
- Verification agents crucial for scientific correctness
- Multi-agent collaboration > single-agent

---

**Tags:** #AERIS #nuclear-science #AI-agents #knowledge-vaults #verification #multi-agent

**Status:** ✅ **FINAL PAPER** — Ana Gainaru first author, AERIS framework paper!
