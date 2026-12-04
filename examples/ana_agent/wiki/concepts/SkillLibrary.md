# Skill Library

**Category:** AI Agent Architecture  
**Domain:** Scientific AI / AERIS Framework

---

## Definition

**Reusable validated procedural units** that agents invoke to perform domain operations. Encapsulate common workflows, reduce redundant prompting, ensure correctness through validation.

---

## Core Properties

1. **Procedural:** How-to knowledge (vs. factual knowledge in vaults)
2. **Validated:** Tested and verified before library inclusion
3. **Reusable:** Invoked across multiple tasks/sessions
4. **Composable:** Skills can call other skills

---

## AERIS Architecture Role

**6-component AERIS framework:**
1. Foundation LLM (reasoning)
2. Knowledge Vault (domain facts)
3. **Skill Library** ← (validated procedures)
4. Models (quantitative data)
5. Verification Agent (correctness)
6. Continual Learning Hooks (updates)

---

## Examples (Nuclear Science Context)

- Structure optimization workflows
- DFT calculation setup
- Property extraction from databases
- Thermochemistry model invocation via MCP

---

## Impact (Measured)

**AERIS evaluation:**
- Skills + vaults improve quality **1.2-1.5×**
- Cost increase < quality improvement
- Model-agnostic benefits (5 foundation models tested)

---

## Papers Using This

- [[sources/Gainaru-2026-NuclearAgents]] — **Primary source:** AERIS skill evaluation
- Implicit in [[sources/Lopes-2026-AERIS-Enthalpy]] — thermochemistry workflows

---

## Related Concepts

- [[KnowledgeVaults]] — Companion component (facts vs. procedures)
- [[SelfLearningSkills]] — Skills that evolve from agent experience
- [[CorrectnessVerification]] — Validation before library inclusion

---

## Contrast with Ad-Hoc Prompting

**Ad-hoc:** Explain task every time, variable quality  
**Skill:** Invoke tested procedure, consistent results

Skills amortize validation cost across many uses.

---

**Status:** Core AERIS concept — procedural knowledge pattern
