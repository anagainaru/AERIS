# Knowledge Vaults

**Category:** AI Agent Architecture  
**Domain:** Scientific AI / AERIS Framework

---

## Definition

**Structured, continuously updated domain repositories** that agents query for factual knowledge. Separates domain facts from reasoning — foundation model provides reasoning, vault provides domain knowledge.

---

## Core Principles

1. **Durable knowledge:** Domain facts outlive foundation models
2. **Queryable:** Agents retrieve relevant context via search/indexing
3. **Updatable:** Synchronized with evolving software/documentation
4. **Specialized:** Domain-specific (nuclear science, thermochemistry, etc.)

---

## AERIS Architecture Role

**6-component AERIS framework** ([[sources/Gainaru-2026-NuclearAgents]]):
1. Foundation LLM (reasoning)
2. **Knowledge Vault** ← (domain facts)
3. Skill Library (procedures)
4. Models (quantitative data)
5. Verification Agent (correctness)
6. Continual Learning Hooks (updates)

**Design philosophy:** Foundation models are **replaceable**, knowledge vaults are **persistent**.

---

## Impact (Measured)

**Cost-benefit analysis:**
- Vaults + skills improve quality **1.2-1.5×** more than they increase cost
- Evaluated across 5 foundation models (model-agnostic benefits)

---

## Papers Using This

- [[sources/Gainaru-2026-NuclearAgents]] — **Primary source:** AERIS framework evaluation
- [[sources/Lopes-2026-AERIS-Enthalpy]] — AERIS Enthalpy uses knowledge vault pattern

---

## Related Concepts

- [[SkillLibrary]] — Companion component (procedures vs. facts)
- [[FoundationModelInterchangeability]] — Vaults enable model replacement
- [[RetrievalAugmentedGeneration]] — Technical implementation pattern
- [[ContinualLearning]] — Vault synchronization mechanism

---

## Contrast with RAG

**Retrieval-Augmented Generation (RAG):** Generic document retrieval  
**Knowledge Vaults:** Structured, domain-validated repositories

Vaults are **curated and maintained**, not just indexed documents.

---

**Status:** Core AERIS concept — appears in 2 Ana Gainaru papers
