# Xu et al. 2026 — Vigil: Multimodal LLM Agents for Scientific Simulation Monitoring

**Citation:** Hua Xu, Jaime Cernuda, Ana Gainaru, Scott Klasky, Anthony Kougkas, Xian-He Sun. "Trigger, Render, Reason: Multimodal LLM Agents for Science-Aware Scientific Simulation Monitoring." SC26, November 15-20, 2026, Chicago, Illinois, USA.

**Source:** `papers/raw/478900b708.pdf`  
**Paper Type:** Systems paper / HPC + AI  
**Date Added:** 2026-12-02

---

## Abstract & Core Problem

**Problem addressed:** Scientific simulations on HPC systems waste millions of core-hours producing scientifically invalid results (**"dark waste"**) — simulations that run to completion but compute the wrong answer. No production monitoring tool detects whether a running simulation computes valid science; existing tools monitor *how* simulations run, not *what* they compute.

**Key insight:** Multimodal LLM agents cannot ingest raw scientific data (too large for context windows), but they *can* ingest visualizations — lossy encodings that preserve structure. By giving the agent control of the visualization (slices, isosurfaces, viewpoints), it can iteratively re-encode data until questions become decidable.

**Solution:** **Vigil**, a trigger-render-reason pipeline that uses deterministic physics-aware triggers to watch every timestep, renders only flagged states, and deploys LLM agents to reason over visualizations and issue structured verdicts.

---

## Main Contributions

1. **Visualization as agent interface**: Establishes that control of representation, not raw visual acuity, is the binding constraint on agent understanding of scientific data

2. **Trigger-render-reason architecture**: A three-phase pipeline combining deterministic physics triggers (cheap, every timestep) with multimodal LLM reasoning (expensive, only when triggered)

3. **Cross-domain generality**: Single agent, zero per-application training, demonstrated across 4 codes (LBM, Gray-Scott, Xcompact3d, LAMMPS), 4 failure classes, 2 numerical paradigms

4. **100% detection rate**: Vigil detected every induced failure, correctly labeled a regime transition, and dismissed a deliberately misconfigured trigger on a healthy run

---

## Methods & System Design

### Architecture Overview

**Three-phase pipeline:**

1. **Trigger Phase (Detection)**
   - Deterministic derived-quantity operators evaluated in-situ every timestep
   - Physics constraints (stability bounds, conservation checks, statistical measures)
   - Cost: negligible (O(1) per trigger, operates on block-level reductions)
   - Fires alert when condition violated

2. **Render Phase (Encoding)**
   - Only flagged timesteps stream to visualization nodes (in-transit via ADIOS2 SST)
   - ParaView renders pre-configured pipelines (volumes, isosurfaces, slices)
   - Agent-controlled re-rendering through [[ParaViewMCP]] tool calls

3. **Reason Phase (Interpretation)**
   - Multimodal LLM agent inspects renderings + metadata
   - Three-step workflow: **observe** → **investigate** → **confirm/dismiss**
   - Structured JSON verdict: classification, severity, reasoning, recommended action

### Key Components

**Derived Quantities & Triggers:**
- Declarative operator graph (vorticity, Q-criterion, variance, pooled statistics)
- Dataflow execution with shared-subexpression caching
- Three trigger families:
  - **Stability bounds** (variance thresholds → catch numerical divergence)
  - **Conservation checks** (physical ratios → detect unphysical dissipation)
  - **Statistical measures** (variance vs. baseline → detect regime shifts)

**Agent Reasoning:**
- Connected to ParaView via [[ModelContextProtocol]] (MCP)
- 20+ visualization tool categories (camera, slices, isosurfaces, queries)
- Streaming-control tools (pause, resume, advance_step) for multi-turn inspection
- Provider-agnostic (Claude Haiku 4.5 default, also GPT-4o, Gemini)

**Deployment:**
- Attaches via I/O library plugin (~20 lines on existing I/O path)
- No recompilation of simulation code required
- Four cooperating processes: instrumented simulation, ParaView pvserver, streaming bridge, LLM agent

---

## Key Findings

### 1. VLM Figure Understanding Benchmark ([[FindingSciVisReasoningGap]])

- **Dataset:** 683 figures, 3,947 QA pairs from 114 papers, 9 question categories, 10 domains
- **Models:** Gemma4-31B, Qwen3.5-35B-A3B, Gemini 3.1 Flash Lite
- **Result:** Uniform collapse on multi-step causal reasoning (L4 category: 0% / 0% / 21%)
- **Implication:** VLMs can recognize scientific visuals but struggle to reason over them → justifies "confirm flagged conditions" design rather than "scan and discover" ([[sources/Xu-2026-Vigil]]) [1]

### 2. Agent Tool Use on Synthetic Volumes ([[FindingParaViewMCPCapability]])

- **Task:** 30 synthetic 64³ VTK volumes with planted anomalies (hotspot, cavity, blobs)
- **Agent:** Claude Sonnet 4.6, 20-turn cap
- **Hit rate:** 27/30 cases solved (90%) ([[sources/Xu-2026-Vigil]]) [2]
- **Tool efficiency:** 7.8 avg calls per case; converges quickly on accessible targets, explores when uncertain

### 3. Trigger Detection Effectiveness ([[FindingTriggerEarlyDetection]])

Across 4 codes:
- **LBM checkerboard instability:** Variance spike 12 orders of magnitude above baseline, detected at timestep 54,000 (before complete divergence)
- **Gray-Scott regime transition:** Variance shift correctly identified as *feature, not failure* — agent dismissed false positive
- **Xcompact3d numerical dissipation:** Excessive dissipation (eps_num/eps_total > 5%) detected early in under-resolved run
- **LAMMPS integration failure:** Temperature spike (velocity variance runaway) caught before "Lost atoms" crash

**Key result:** Every parameter-induced failure detected, zero false negatives, false positive correctly dismissed ([[sources/Xu-2026-Vigil]]) [3]

### 4. Overhead & Performance

- **Trigger overhead:** Sub-10 microsecond latency per timestep (negligible vs. simulation cost)
- **Agent invocation:** Seconds of latency per alert (acceptable because only triggered states invoke)
- **In-transit streaming:** Only flagged timesteps incur data movement cost
- **Wall-time impact:** Minimal for unmonitored runs (triggers alone), agent cost amortized over saved dark waste

---

## Concepts Extracted

Key concepts to create/update nodes for:

1. [[DarkWaste]] — simulations running to completion while producing scientifically invalid results
2. [[TriggerRenderReason]] — three-phase architecture separating detection from interpretation
3. [[DerivedQuantities]] — physics-semantic operators (vorticity, Q-criterion, dissipation budget)
4. [[PhysicsAwareTriggers]] — deterministic boolean expressions over derived quantities
5. [[VisualizationAsAgentInterface]] — lossy encoding that agents can ingest and control
6. [[MultimodalLLMAgents]] — vision-language models reasoning over scientific visualizations
7. [[ParaViewMCP]] — Model Context Protocol interface to ParaView for agentic visualization control
8. [[CheckerboardInstability]] — grid-scale oscillation in lattice Boltzmann methods
9. [[In-SituMonitoring]] — runtime monitoring executing alongside simulation without post-processing
10. [[ConservationChecks]] — physics-based triggers monitoring conserved quantity drift

---

## Methods Extracted

1. [[DerivedQuantityOperators]] — dataflow graph of physics-semantic transformations
2. [[BlockLevelReductions]] — pooled statistics (mean, variance, sum) for scalable trigger evaluation
3. [[TriggerGatedInference]] — invoke expensive models only on deterministic alerts, not every timestep
4. [[AgentDrivenVisualization]] — LLM controlling camera, slices, isosurfaces via tool calls
5. [[In-TransitStreaming]] — ADIOS2 SST publish-subscribe for real-time data to vis nodes
6. [[StructuredVerdictGeneration]] — JSON output with classification, reasoning, recommended action

---

## Connections to Other Work

**Builds on:**
- [[ParaViewMCP]] (LLNL) — MCP interface to ParaView
- [[SciVisAgentBench]] (Ai et al.) — expert-authored visualization agent benchmark
- Trigger systems (Ascent, Yes-No Machine) — but adds semantic interpretation
- In-situ infrastructure (ADIOS2, SENSEI, ParaView Catalyst) — but adds physics-aware assessment

**Differs from:**
- Hardware monitoring (LDMS, XDMoD) — monitors *execution*, not *science*
- SDC detectors (Cappello et al.) — catch bit-flips via smoothness, miss converging-to-wrong-answer
- Domain-specific ML (requires training data) — Vigil is zero-shot across domains
- MetaOpenFOAM, ChatCFD (simulation lifecycle automation) — focus on setup/execution, not runtime correctness

---

## Related Concepts

- [[HPCMonitoring]] — existing production stacks (LDMS, XDMoD)
- [[SilentDataCorruption]] — hardware-induced errors vs. physics-level incorrectness
- [[SmartSim]] — ML coupling platform (but for surrogate inference, not monitoring)
- [[ReactiveMonitoring]] — deterministic triggers without semantic understanding
- [[VisionLanguageModels]] — multimodal LLMs (GPT-4o, Gemini, Claude)

---

## Technical Details

**Codes evaluated:**
- D2Q9 Lattice-Boltzmann (C++/MPI) — BGK stability boundary, checkerboard patterns
- Gray-Scott (C/MPI) — reaction-diffusion, F/k phase diagram
- Xcompact3d v5.0 (Fortran/MPI) — 6th-order compact Navier-Stokes, Taylor-Green Vortex
- LAMMPS (C++/MPI) — molecular dynamics, Lennard-Jones fluid, velocity-Verlet timestep

**Software stack:**
- CLIO Core (I/O manager with sub-10μs coroutine runtime)
- ADIOS2 2.11 (in-transit SST streaming)
- ParaView 5.13.3 (OSMesa headless rendering)
- FastMCP 3.0 (stdio transport for Model Context Protocol)
- COEUS-Adapter (ADIOS2 plugin for derived quantities & triggers)

**Models tested:**
- Anthropic Claude Haiku 4.5 (primary), Claude Sonnet 4.6 (MCP benchmark)
- OpenAI GPT-4o
- Google Gemini 3.1 Flash Lite
- Open weights: Gemma4-31B, Qwen3.5-35B-A3B (VLM benchmark)

---

## Open Questions

1. How does Vigil scale to leadership-class runs (100K+ cores)? Trigger overhead measured, but agent-side bottleneck?
2. Can trigger conditions be learned from past agent verdicts (close the loop)?
3. What happens when multiple triggers fire simultaneously across different physics domains?
4. How to handle streaming costs at scale when many jobs trigger concurrently?
5. Can the architecture generalize to experimental (not just simulated) data streams?

---

## My Notes

**Why this matters:** This is the first system combining physics semantics, multimodal LLM reasoning, and runtime HPC integration with zero per-application training. It directly addresses the "dark waste" problem — silent failures that waste allocations.

**Key insight I find compelling:** The separation of concerns (cheap triggers watch, expensive agents understand) is architecturally elegant and mirrors how human monitoring works. The triggers are like junior scientists flagging "this looks weird," and the agent is the senior scientist who investigates.

**Potential extension:** Could this pattern apply to other scientific domains beyond simulation? E.g., experimental data streams, telescope observations, particle accelerators?

**Connection to my interests:** Intersection of AI + HPC + scientific workflows. The trigger-render-reason pattern might generalize as a template for LLM-augmented scientific automation.

---

## Citation Map Reference

See `papers/citemaps/Xu-2026-Vigil.tsv` for detailed citation locations.

Key citations used in this summary:
- [1] VLM reasoning limitations (Section IV-D, Table III)
- [2] Agent tool-use hit rate (Section IV-E, Figure 2)
- [3] Cross-code detection results (Section IV-F, Table IV)

---

**Tags:** #HPC #AI #monitoring #simulation #multimodal-LLM #in-situ #visualization #ParaView #ADIOS2 #dark-waste

**Status:** ✅ Deep-read complete — ready for concept/method/finding extraction
