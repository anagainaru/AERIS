# Wiki Index — Ana Agent Knowledge Graph

**Last updated:** 2026-12-02  
**Total papers:** 10  
**Total nodes:** 77 concepts, 10 methods, 6 findings, **103 total**

> 📖 **READ THIS FIRST** every session to understand what knowledge is available.

## Overview

This wiki is your personal research knowledge graph, built from papers you've ingested. Each paper becomes a source node, and concepts/methods/findings are extracted and cross-linked.

---

## Papers (Sources)

*Papers that have been deep-read and integrated into the knowledge graph*

### Ingested Papers (10 total)

1. [[sources/Xu-2026-Vigil]] — Trigger, Render, Reason: Multimodal LLM Agents for Science-Aware Scientific Simulation Monitoring (SC26, 2026) 🎯
2. [[sources/Lopes-2026-AERIS-Enthalpy]] — Agentic AI for accelerated fuel qualification framework (Journal of Nuclear Materials, 2026)
3. [[sources/Mehta-2025-CommandControl]] — Command-and-Control for In Situ Workflows (ICPP, 2025)
4. [[sources/Brewer-2026-AICoupledHPC]] — AI-Coupled HPC Workflows Survey (ACM Computing Surveys, 2026)
5. [[sources/Cernuda-2024-Hades]] — Hades: Active Storage Framework (COEUS, 2024)
6. [[sources/Sun-2026-RuntimePrediction]] — ML-Based Runtime Prediction for Job Scheduling (SC26, 2026)
7. [[sources/Xu-2026-DerivedOperators]] — Rich I/O-Centric Derived Quantity Operators (SC26, 2026) 🎯
8. [[sources/Recycler-InTransitML]] — The Recycler: In-Transit Machine Learning for Simulation Campaigns
9. [[sources/Gainaru-2026-NuclearAgents]] — AI Agents for Nuclear Science: AERIS Framework (SC26 Workshop, 2026) 🎯
10. [[sources/Gainaru-2026-Apeiron]] — Apeiron: Agentic Framework for Drift Detection and Continual Learning (SoftwareX, 2026) 🎯

---

## Concepts

*Key concepts, definitions, and theoretical frameworks extracted across papers*

### Core Cross-Paper Concepts (58 total)

**Monitoring & HPC:**
- [[concepts/DarkWaste]] — simulations producing scientifically invalid results
- [[concepts/TriggerRenderReason]] — three-phase monitoring architecture
- [[concepts/PhysicsAwareTriggers]] — deterministic physics-semantic alerts
- [[concepts/In-SituMonitoring]] — runtime analysis without storage
- [[concepts/DerivedQuantities]] — physics-semantic computed quantities
- [[concepts/HPCMonitoring]] — existing production systems (LDMS, XDMoD)

**AI Agents & AERIS:**
- [[concepts/ModelContextProtocol]] — standardized agent-tool interface 🔗
- [[concepts/MultimodalLLMAgents]] — vision-language agents for science
- [[concepts/KnowledgeVaults]] — structured domain repositories
- [[concepts/SkillLibrary]] — reusable validated procedures
- [[concepts/CorrectnessVerification]] — citation tracing & validation
- [[concepts/MultiAgentSystems]] — collaborative agent workflows
- [[concepts/AgenticWorkflows]] — autonomous multi-step orchestration

**Nuclear Science:**
- [[concepts/NuclearFuelQualification]] — certification process
- [[concepts/AcceleratedFuelQualification]] — AI-driven speedup
- [[concepts/DFTFormationEnthalpies]] — thermodynamic property
- [[concepts/PhaseStabilityScreening]] — materials screening workflow

**AI-HPC Integration:**
- [[concepts/AICoupledHPCWorkflows]] — integration taxonomy
- [[concepts/In-TransitStreaming]] — memory-to-memory data flow
- [[concepts/SurrogateModels]] — ML approximating physics
- [[concepts/RuntimePrediction]] — ML job duration forecasting

*... and 40 more (see `wiki/concepts/` for full list)*

---

## Methods

*Methodological approaches, techniques, and experimental procedures*

### Active Method Nodes (6 total)

- [[methods/TriggerRenderReasonMethod]] — Three-phase monitoring methodology (Vigil)
- [[methods/InTransitMLTraining]] — Train ML on streaming simulation data (Recycler)
- [[methods/MultiAgentVerificationMethod]] — Cross-validation with verification agents (AERIS)
- [[methods/ConvexHullPhaseScreening]] — Thermodynamic stability analysis (AERIS)
- [[methods/OperatorDataflowScheduling]] — Declarative derived quantity execution
- [[methods/MLRuntimePrediction]] — ML-based job duration forecasting

---

## Findings

*Key results, conclusions, and empirical observations synthesized across papers*

### Active Finding Nodes (6 total)

- [[findings/FindingSciVisReasoningGap]] — VLMs struggle with multi-step causal reasoning (0-21% on L4 tasks)
- [[findings/FindingParaViewMCPCapability]] — Agent tool use: 90% success on synthetic anomalies
- [[findings/FindingTriggerEarlyDetection]] — 100% detection rate across 4 codes, 0 false negatives
- [[findings/FindingDualModelComplementarity]] — Foundation + domain models complementary
- [[findings/FindingAgentsReproduceDFT]] — Agents autonomously reproduce published DFT studies
- [[findings/FindingMCPEnablesOrchestration]] — MCP emerges as agent-tool interface standard

---

## Special Pages

- [[hot]] — Recent context cache (last 5 updates)
- [[overview]] — Knowledge graph structure and organization
- [[log]] — Full change history (newest entries at top)

---

## Page Types

This wiki uses several node types:

- **Source pages** (`sources/<paper>.md`): Deep-read notes for each paper
- **Concept pages** (`concepts/<Concept>.md`): Definitions and relationships
- **Method pages** (`methods/<Method>.md`): Techniques and their applications
- **Finding pages** (`findings/<Finding>.md`): Results and evidence synthesis

---

## Usage Notes

**For Claude:**
1. Read this `index.md` FIRST every session
2. Read `hot.md` for recent context
3. Identify relevant pages based on the query
4. Read ALL relevant nodes (follow wikilinks)
5. Cite pages as `[[Page Name]]` in responses

**For ingestion:**
- Each paper creates: `sources/<paper>.md`
- Extracted concepts → `concepts/<Concept>.md` (create or update)
- Extracted methods → `methods/<Method>.md` (create or update)
- Extracted findings → `findings/<Finding>.md` (create or update)
- Always update this index.md after ingestion

---

## Statistics

- **Total papers:** 10 (fully ingested)
- **Total concepts:** 77 (all wikilinks resolved)
- **Total methods:** 10 (procedural techniques)
- **Total findings:** 6 (key results synthesized)
- **Total wiki pages:** 103 content nodes + 4 indices = **107 pages**
- **Last major update:** 2026-12-02
- **Status:** ✅ **Knowledge graph complete — 10 papers fully integrated**

**Key discoveries:**
- 🔗 **Model Context Protocol** appears in Vigil (ParaView) & AERIS (Enthalpy)
- 🔗 **Derived Operators** paper is **foundation** for Vigil triggers
- 🔗 **AERIS Ecosystem** spans 3 papers: Enthalpy + Nuclear Agents + **Apeiron (continual learning)**
- 🔗 **Apeiron** = continual learning infrastructure for AERIS (drift detection + adaptation)
- 👤 **Ana Gainaru** collaboration network: **8 of 10 papers**

---

## Quick Links

- Add papers to: `papers/raw/`
- Invoke ingestion: `/ana_agent:deep-read-template papers/raw/<paper>.pdf`
- Citation maps: `papers/citemaps/`
