# Brewer et al. 2026 — AI-Coupled HPC Workflows Survey

**Citation:** W. Brewer et al. "AI-Coupled HPC Workflows Survey." ACM Computing Surveys, Vol. 58, No. 16, Article 424, December 2026.

**Source:** `papers/raw/3844499.pdf`  
**Paper Type:** Survey / AI + HPC workflows  
**Date Added:** 2026-12-02

---

## Core Concept

**AI-coupled HPC workflows:** Concurrent, real-time integrated execution of AI and HPC tasks where AI systems steer/inform HPC tasks and vice versa.

**Key distinction:** Online coupling (bidirectional influence, real-time) vs. decoupled AI and HPC

---

## Three-Mode Taxonomy

1. **AI-in-HPC:** AI model replaces or acts as surrogate for HPC simulation components (accelerate compute)
2. **AI-out-HPC:** AI operates externally but controls/orchestrates HPC workflow progression (active learning, RL)
3. **AI-about-HPC:** AI functions concurrently and couples with HPC simulation

---

## Concepts

- [[AICoupledHPCWorkflows]] — real-time integration of AI and HPC
- [[ComputationalSteering]] — dynamically modify simulation parameters
- [[SurrogateModels]] — AI substitutes expensive simulation components

---

## Connections

**Relates to:**
- [[sources/Xu-2026-Vigil]] — monitoring is "AI-about-HPC" (concurrent, coupled)
- [[sources/Lopes-2026-AERIS-Enthalpy]] — AERIS as surrogate ("AI-in-HPC")
- [[sources/Mehta-2025-CommandControl]] — control mechanisms for coupled workflows

**Shared theme:** Bidirectional influence between AI reasoning and scientific computation

---

**Tags:** #AI #HPC #workflows #survey #surrogate-models

**Status:** ✅ Survey paper — taxonomyuseful for classifying other papers
