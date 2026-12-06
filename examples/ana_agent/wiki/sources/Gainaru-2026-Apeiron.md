# Gainaru et al. 2026 — Apeiron: Agentic Framework for Drift Detection and Continual Learning

**Citation:** Ana Gainaru, Steffen Schotthofer, Krishnan Raghavan, Andrew Ayers, Rafael Zamora-Resendiz, Zilinghan Li, Anna Quach, Auralee Edelen, Alvaro Sanchez-Villar, Sara Miskovich, Pablo Moriano, Denise Adorno Lopes. "Apeiron: An Agentic Framework for Drift Detection and Continual Learning for Scientific Models." SoftwareX, 2026.

**Source:** `papers/raw/APEIRON_SoftwareX.pdf`  
**Paper Type:** Software framework / ML systems  
**Date Added:** 2026-12-02

---

## Abstract & Core Problem

**Problem:** Scientific ML models deployed as surrogates and digital twins suffer **distribution shift** as operating conditions evolve. Models trained offline degrade when real-world data diverges from training distributions.

**Solution:** **Apeiron** — open-source agentic framework for continual self-improvement of scientific ML models. Integrates PyTorch models, monitors data streams, detects drift, and triggers continual-learning updates autonomously.

**Key domains:** Formation-enthalpy prediction (AERIS), free-electron laser control (MOAT), fusion plasma modeling (IGNOS)

---

## Main Contributions

1. **Unified framework** integrating drift detection + continual learning + orchestration
2. **Agentic orchestration layer** — autonomous adaptation decisions
3. **Model harness interface** — standardized wrapping of PyTorch models
4. **Composable components** — drift detectors, CL algorithms, logging backends
5. **Real scientific applications** — beyond computer vision benchmarks

---

## Core Concepts

### [[ConceptDrift]]
**Umbrella term** for distribution shift where incoming data diverges from training distribution, degrading model performance.

**Causes:**
- Changing operating conditions
- Equipment aging
- Calibration changes
- Previously unseen regimes

### [[ContinualLearning]]
Methods that adapt models to non-stationary streams without retraining from scratch.

**Key challenge:** Balance plasticity (absorb new distributions) vs. stability (preserve existing knowledge)
- Excess plasticity → [[CatastrophicForgetting]]
- Excess stability → [[LossOfPlasticity]]

### [[DriftDetection]]
Statistical methods to identify when distribution shift occurs:
- Adaptive windowing
- Change-point tests
- Monitoring metrics over time

---

## Apeiron Architecture

**Components (see Figure 1):**

1. **Model Harness** (`BaseModelHarness`)
   - Standardized interface wrapping PyTorch models
   - Methods: construction, inference, training, checkpointing
   - `update_data_stream()` — connects to live data sources

2. **Continuous Monitor** (`ContinuousMonitor`)
   - Observes data streams and model outputs
   - Computes monitoring metrics
   - Orchestrates monitoring-detection-adaptation loop

3. **Drift Detectors** (pluggable)
   - Statistical change-point tests
   - Adaptive windowing
   - Three methods currently provided

4. **Continual Learning Strategies** (pluggable)
   - [[ElasticWeightConsolidation]] (EWC) — regularization-based
   - [[ReplayMethods]] — interleave past and new data
   - Architecture-based methods — dedicated capacity per task

5. **Logging Backends**
   - MLflow integration
   - Weights & Biases integration
   - Reproducibility tracking

6. **Execution Paradigms**
   - **Deterministic:** TOML config files + APIs (reproducible)
   - **Autonomous:** Agents monitor, select strategies, dispatch jobs

---

## Key Findings

### AERIS Deployment (Nuclear Fuel Qualification)
- **Domain:** Formation-enthalpy prediction
- **Result:** Continual learning reduced false-stable predictions from **14% → 6%**
- **Impact:** Prevented viable fuel candidates from being discarded

### MOAT Deployment (Free-Electron Laser)
- **Domain:** FEL pulse prediction and control
- **Result:** Adaptation enabled reliable model-based control across **6 regime shifts per month**
- **Impact:** Maintained control fidelity under evolving beam conditions

### IGNOS Deployment (Fusion Plasma)
- **Domain:** Plasma surrogate modeling
- **Result:** Drift-triggered updates maintained fidelity as simulations explored regimes **61% beyond training distribution**
- **Impact:** Surrogate remained valid across operational envelope

---

## Connections to Other Papers

**AERIS appears again!** This is the **continual learning infrastructure** for the AERIS framework:

- [[sources/Lopes-2026-AERIS-Enthalpy]] — AERIS Enthalpy uses Apeiron for drift adaptation
- [[sources/Gainaru-2026-NuclearAgents]] — AERIS agents framework (Apeiron provides the continual learning layer)

**Pattern:** AERIS ecosystem has multiple components:
- **Knowledge vaults + skills** (Nuclear Agents paper)
- **MCP servers** (Enthalpy paper)
- **Continual learning** (Apeiron — this paper)

---

## Technical Details

**Software stack:**
- Python 3.13+
- PyTorch 2.0+ (GPU-enabled recommended)
- MLflow (experiment tracking)
- Weights & Biases (logging)
- river, evidently, transformers
- Poetry (dependency management)

**GitHub:** https://github.com/AI-ModCon/BaseSIM_APEIRON  
**Docs:** https://apeiron.readthedocs.io  
**License:** Apache-2.0

**Configuration:** TOML files define:
- Monitoring intervals
- Drift detectors
- CL strategies
- Logging backends
- Execution policies

---

## Methods Extracted

Key procedural techniques:

1. **[[ModelHarnessPattern]]** — Standardized interface for integrating models
2. **[[MonitorDetectAdapt]]** — Three-phase continual learning loop
3. **[[DriftTriggeredRetraining]]** — Event-driven model updates (not scheduled)
4. **[[ComposableAgenticOrchestration]]** — Modular agent components

---

## Related Concepts

**Continual learning frameworks (mentioned):**
- [[Avalanche]] — CL framework (image classification focus)
- [[Continuum]] — CL framework
- [[PyCIL]] — CL framework
- [[Mammoth]] — CL framework
- [[Renate]] — CL framework

**Gap Apeiron fills:** None of these couple CL with drift detection + orchestration for operational scientific models.

**Mitigation strategies:**
- [[ElasticWeightConsolidation]] — Regularization-based CL
- [[ReplayMethods]] — Interleave past/new data
- [[ArchitectureBasedContinualLearning]] — Dedicated capacity per task

---

## Cross-Paper Insights

**Ana Gainaru collaboration network expands:**
- 8 of 10 papers now feature Ana Gainaru
- Spans: HPC monitoring (Vigil), nuclear science (AERIS), continual learning (Apeiron)
- **Apeiron is infrastructure** enabling other systems (AERIS, MOAT, IGNOS)

**Connection to [[sources/Xu-2026-Vigil]]:**
- Vigil detects dark waste via triggers
- Apeiron detects drift via statistical tests
- Both are **runtime monitoring + adaptation** systems
- Potential integration: Vigil triggers could inform Apeiron drift detection

**Connection to [[sources/Lopes-2026-AERIS-Enthalpy]]:**
- AERIS Enthalpy predicts formation enthalpies
- Apeiron enables AERIS to adapt as new materials are explored
- Formation-enthalpy case study in Apeiron uses AERIS deployment

---

## Software Design Principles

1. **Composability:** Components communicate via interfaces (plug-and-play)
2. **Model-agnostic:** Works with any PyTorch model via harness
3. **Operational focus:** Designed for facility-scale deployments, not just benchmarks
4. **Reproducibility:** All events/checkpoints logged
5. **Autonomy:** Supports both deterministic and agentic execution

---

## Concepts to Extract

- [[ConceptDrift]] — distribution shift phenomenon
- [[ContinualLearning]] — adaptation without full retraining
- [[CatastrophicForgetting]] — loss of old knowledge when learning new
- [[LossOfPlasticity]] — inability to absorb new information
- [[DriftDetection]] — statistical change-point identification
- [[ModelHarness]] — standardized ML model interface
- [[AgenticOrchestration]] — autonomous workflow management
- [[DistributionShift]] — incoming data diverges from training
- [[ElasticWeightConsolidation]] — regularization CL method
- [[ReplayMethods]] — past data interleaving CL method
- [[ArchitectureBasedContinualLearning]] — dedicated capacity CL
- [[Avalanche]] — existing CL framework
- [[MLflowIntegration]] — experiment tracking
- [[WandBIntegration]] — logging backend
- [[PyTorchHarness]] — PyTorch-specific interface

---

## Open Questions

1. How does Apeiron scale to hundreds of models in operational facilities?
2. Can drift detectors be learned from past adaptation events (meta-learning)?
3. How to handle simultaneous drift across multiple coupled models?
4. What is optimal balance between autonomous vs. human-in-loop for high-stakes systems?
5. Can Vigil-style physics triggers augment statistical drift detection?

---

## My Notes

**Why this matters:** This fills a critical infrastructure gap — operational scientific ML needs continual adaptation, but existing CL frameworks don't integrate detection + orchestration. Apeiron provides the missing "agentic plumbing."

**Key insight:** Separation of model from orchestration (via harness) enables domain scientists to maintain models while Apeiron handles lifecycle management. This is good software engineering for scientific AI.

**AERIS connection:** Apeiron appears to be the **continual learning engine** for AERIS. The AERIS papers focused on knowledge vaults + agents, this paper provides the adaptation layer.

**Potential Vigil integration:** Vigil's physics triggers could inform Apeiron's drift detection — trigger fires → check if distribution shifted → adapt model. Complementary systems!

---

**Tags:** #continual-learning #drift-detection #agentic-AI #scientific-ML #AERIS #surrogate-models #PyTorch #MLflow

**Status:** ✅ **10th paper** — Ana Gainaru infrastructure paper, connects to AERIS ecosystem
