# Lopes et al. 2026 — AERIS Enthalpy: Agentic AI for Nuclear Fuel Qualification

**Citation:** Denise Adorno Lopes, Ana Gainaru, Alicia Raftery, Kory Linton, Andrew Nelson. "Agentic AI for accelerated fuel qualification framework: Demonstrating workflows with the AERIS enthalpy reasoning model." Journal of Nuclear Materials 631 (2026) 156843.

**Source:** `papers/raw/1-s2.0-S0022311526004083-main.pdf`  
**Paper Type:** Nuclear materials / Agentic AI application  
**Date Added:** 2026-12-02

---

## Abstract & Core Problem

**Problem addressed:** Nuclear fuel qualification takes **decades** using sequential integral irradiation testing. The **Accelerated Fuel Qualification (AFQ)** framework aims to shorten this by combining separate-effects testing with multiscale modeling, but faces the **orchestration problem** — connecting atomistic, mesoscale, and engineering-scale simulations requires manual data transfer and expert judgment.

**Key insight:** Deploy **agentic AI workflows** where domain models and datasets are exposed as **Model Context Protocol (MCP) servers**, so validated datasets and ML surrogates become interoperable nodes in an AFQ ecosystem. Agents can autonomously query models on-demand without manual intervention or hard-coded workflows.

**Solution:** **AERIS Enthalpy** — an ML model trained on 48,490 DFT formation enthalpies, exposed as an MCP server. Agents query it autonomously to predict phase stability, screen fuel-cladding interactions, and reproduce published DFT studies without hard-coded workflows.

---

## Main Contributions

1. **Agentic AFQ architecture**: Domain models exposed as MCP servers for autonomous agent access

2. **AERIS Enthalpy framework**: ML-based thermochemical engine (48,490 DFT formation enthalpies) with 3 RAG tools:
   - Composition discovery (enumerate candidate phases)
   - Structural template retrieval (8,742 binary + 31,476 ternary prototypes)
   - Enthalpy prediction (dual-model: RF + NN)

3. **Agent-based DFT reproduction**: Two independent agents autonomously reproduced published DFT studies:
   - **Agent A:** U–Si convex hull (correctly identified U₃Si₂ stability)
   - **Agent B:** UN fuel cladding compatibility (ranked Mo/W most stable, V/Ta least stable)

4. **Self-learning skill library**: Successful agent runs distill into reusable skills for future queries

---

## Methods & System Design

### AERIS MCP Server

**Three retrieval-augmented generation (RAG) tools:**

1. **Composition discovery tool:**
   - Parses datasets to find all candidate phases for a chemical system
   - Example: U-Si system → enumerates all U_xSi_y with x+y ≤ 12 (45 candidates)

2. **Structural template retrieval:**
   - Queries crystallographic descriptor database
   - Returns candidate crystal structures (space group, atomic density, coordination)
   - Database: 8,742 binary + 31,476 ternary prototypes

3. **Enthalpy prediction (dual-model):**
   - **Structure-aware RF** (236 features: Magpie + structural descriptors) — better sign agreement, defect ranking
   - **Composition-only NN** (233 features) — lower formation/reaction enthalpy errors
   - Agents exploit complementary strengths

**Training data:** 48,490 DFT formation enthalpies

**Output:** 0 K formation enthalpies (DFT-derived), valid when entropic contribution is small relative to enthalpic separation

### Agent Workflow

**High-level task description → agent autonomously:**
1. Enumerates candidate stoichiometries
2. Queries structural templates for each composition
3. Predicts ΔHf for all composition–structure combos
4. Retains lowest-energy structure per composition
5. Constructs convex hull (thermodynamically stable phases)
6. Generates validated report
7. Distills into reusable skill

**No hard-coded workflows** — agents determine sequence from task description + tool documentation

---

## Key Results

### Agent A: U–Si Phase Stability ([[sources/Lopes-2026-AERIS-Enthalpy]]) [1]

**Task:** Reproduce U–Si convex hull from Lopes et al. DFT study

**Process:**
- Enumerated 45 candidate stoichiometries (U_xSi_y, x+y ≤ 12)
- Queried 8,742 binary + 31,476 ternary structural prototypes
- Predicted ΔHf for all composition–structure combinations
- Constructed convex hull

**Result:**
- Correctly identified stable phases: U₃Si (x_Si=0.25), U₃Si₂ (0.40), USi (0.50), USi₂ (0.67), USi₃ (0.75)
- **MAE:** 0.205 eV/atom (RF), 0.175 eV/atom (NN) vs. DFT+U reference
- **Reproduced published DFT study autonomously**

### Agent B: UN Fuel Cladding Compatibility ([[sources/Lopes-2026-AERIS-Enthalpy]]) [2]

**Task:** Screen transition metal claddings for UN fuel compatibility

**Method:**
- Evaluated nitride formation enthalpy for candidate cladding elements
- More negative ΔHf → forms stable nitride layer → less compatible

**Result (ranked by predicted stability):**
- **Most stable (best):** Mo, W (least nitride formation tendency)
- **Least stable (worst):** V, Ta (strong nitride formation tendency)
- **Consistent with experimental observations** of nitride-layer formation

**Validation:** Correlates with experimental companion paper findings

---

## Concepts Extracted

Key concepts for nodes:

1. [[AcceleratedFuelQualification]] (AFQ) — framework to shorten decades-long fuel qualification
2. [[MultiscaleOrchestration]] — connecting atomistic/mesoscale/engineering simulations
3. [[ModelContextProtocol]] (MCP) — standardized interface for models/databases/tools (overlaps with [[ParaViewMCP]] from Vigil!)
4. [[AgenticWorkflows]] — autonomous agents querying models on-demand
5. [[DFTFormationEnthalpies]] — quantum mechanical predictions of phase stability
6. [[ConvexHull]] — thermodynamic stability map of phases
7. [[NuclearFuelQualification]] — validation/certification of new fuel forms
8. [[RetrievalAugmentedGeneration]] (RAG) — LLM + external knowledge retrieval
9. [[SelfLearningSkills]] — agents distill successful runs into reusable capabilities

---

## Methods Extracted

1. [[MCPServerDeployment]] — exposing ML models as queryable services
2. [[DualModelArchitecture]] — RF (structure-aware) + NN (composition-only) for complementary strengths
3. [[AutonomousAgentReproduction]] — agents reproducing published studies from task descriptions
4. [[ConvexHullConstruction]] — thermodynamic phase diagram generation
5. [[PhaseStabilityScreening]] — predicting stable phases in chemical systems

---

## Findings Extracted

1. [[FindingAgentsReproduceDFT]] — Agents autonomously reproduced DFT studies without hard-coded workflows
2. [[FindingMCPEnablesOrchestration]] — MCP servers solve multiscale integration bottleneck
3. [[FindingDualModelComplementarity]] — RF better for sign agreement, NN better for MAE

---

## Connections to Other Papers

### Strong overlap with [[sources/Xu-2026-Vigil]]:

**Both papers use:**
- [[ModelContextProtocol]] (MCP) — Vigil for ParaView, AERIS for ML models
- [[AgenticWorkflows]] — autonomous agents with tool-calling
- Domain-specific reasoning modules exposed as services
- Zero manual hard-coding per use case

**Key difference:**
- **Vigil:** MCP for visualization (ParaView) → runtime HPC monitoring
- **AERIS:** MCP for ML models (thermochemistry) → nuclear fuel qualification

**Shared architectural pattern:** [[ServiceOrientedScientificComputing]] — expose capabilities as callable services, let agents orchestrate

### Domain differences:
- **Vigil:** HPC simulation monitoring, [[DarkWaste]] detection
- **AERIS:** Nuclear materials, fuel qualification, thermodynamics

---

## Technical Details

**ML models:**
- Random Forest (RF): 236 features (Magpie compositional + structural descriptors)
- Neural Network (NN): 233 features (composition-only)
- Training: 48,490 DFT formation enthalpies

**Databases:**
- Structural templates: 8,742 binary + 31,476 ternary prototypes
- Crystallographic descriptors: space group, atomic density, coordination

**Use cases demonstrated:**
- U₃Si₂ for light-water reactor ATF (Accident Tolerant Fuel)
- UN (uranium mononitride) for advanced reactors

**Agent implementation:**
- Plain-language task → generic AI assistant
- Agent generates analysis script from AERIS skill documentation
- No pre-determinate workflow

---

## Open Questions

1. How to extend AERIS to temperature-dependent thermodynamics (beyond 0 K DFT)?
2. Can multiple MCP servers (AERIS + other domain models) orchestrate automatically?
3. How does agent performance scale to ternary/quaternary systems?
4. Can agents learn from failed predictions to improve skill library?
5. Integration pathway to full BISON fuel performance code?

---

## My Notes

**Why this matters for Ana Agent knowledge graph:**
- **Second MCP paper!** AERIS uses MCP for ML models, Vigil uses MCP for visualization
- Shows MCP as **general pattern** for exposing scientific capabilities
- **Agentic AFQ** is parallel concept to Vigil's agentic monitoring — both solve orchestration problems with autonomous agents

**Connection insight:**
The "orchestration problem" in nuclear fuel (connecting scales) is analogous to the "dark waste" problem in HPC (connecting monitoring to physics). Both solved with **agentic workflows + tool-calling**.

**Research area:** This is a **different application** of the same AI + HPC + MCP architecture pattern

---

## Citation Map Reference

See `papers/citemaps/Lopes-2026-AERIS-Enthalpy.tsv` for detailed citation locations.

Key citations used:
- [1] Agent A U–Si results (Page 3-4, Fig. 3)
- [2] Agent B UN cladding results (Page 4-5, Table 2)

---

**Tags:** #nuclear-materials #agentic-AI #MCP #fuel-qualification #DFT #thermodynamics #phase-stability #AFQ

**Status:** ✅ Deep-read complete — extracted concepts overlap strongly with Vigil!
