# Correctness Verification

**Category:** AI Agent Quality Control  
**Domain:** Scientific AI / AERIS Framework

---

## Definition

**Automated validation of agent outputs** through citation tracing, source verification, and multi-agent cross-validation. Ensures scientific claims are grounded in trusted references.

---

## AERIS Implementation

**Verification Agent** (component #5 of AERIS framework):
- Traces citations to source papers/databases
- Validates quantitative claims against references
- Reduces relative grading error vs. manual evaluation
- Flags unsupported claims

---

## Verification Approaches

1. **Citation tracing:** Every claim → referenced source
2. **Multi-agent validation:** Independent agents cross-check results
3. **Quantitative checks:** Compare computed values to databases
4. **Source credibility:** Verify citation validity

---

## Impact

**Nuclear agents evaluation:**
- Reduces grading error (qualitative assessment)
- Enables collaborative multi-agent systems (trust via verification)
- Path toward autonomous research workflows

---

## Papers Using This

- [[sources/Gainaru-2026-NuclearAgents]] — **Primary source:** AERIS verification agent
- [[sources/Lopes-2026-AERIS-Enthalpy]] — Agents reproduce published DFT studies (implicit verification)

---

## Related Concepts

- [[MultiAgentSystems]] — Verification enables collaboration
- [[KnowledgeVaults]] — Trusted reference sources
- [[AutonomousAgentReproduction]] — Verification validates reproduced results

---

## Why Critical for Science

**Hallucination risk:** Foundation models can generate plausible-sounding falsehoods  
**Scientific standard:** Claims must be verifiable and cited  
**Verification layer:** Bridges foundation model outputs to scientific rigor

---

**Status:** Core AERIS quality control mechanism
