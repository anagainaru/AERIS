# Trigger-Render-Reason Architecture

## Overview

**Trigger-Render-Reason** is a three-phase pipeline architecture for LLM-augmented scientific monitoring that separates detection from interpretation ([[sources/Xu-2026-Vigil]]).

**Core principle:** Cheap deterministic checks watch continuously; expensive AI reasoning activates only when needed.

## Three Phases

### Phase 1: Trigger (Detection)

**What:** Deterministic physics-aware conditions evaluated every timestep

**How:**
- [[DerivedQuantityOperators]] compute physics-semantic quantities (vorticity, dissipation, etc.)
- [[BlockLevelReductions]] produce statistics (mean, variance)
- [[PhysicsAwareTriggers]] evaluate boolean expressions over these quantities
- Cost: **O(1) per trigger**, operates on pre-computed reductions

**When fires:**
- Emit alert tuple: (timestep, trigger_name, variables, statistics, violated_condition)
- Signal streaming layer to send flagged data to visualization nodes

**Example triggers:**
- `variance(vorticity) > 1.0` → catch grid-scale oscillations
- `eps_num / eps_total > 0.05` → detect excessive numerical dissipation
- `variance(reactant_V)` rising edge → regime transition onset

### Phase 2: Render (Encoding)

**What:** Convert flagged timestep into agent-ingestible visualizations

**How:**
- Flagged data streams [[In-TransitStreaming]] to visualization nodes (ADIOS2 SST)
- ParaView applies pre-configured pipelines (volumes, isosurfaces, slices)
- Agent can request re-rendering with different views, colormaps, isoValues via [[ParaViewMCP]]

**Key insight:** Agent controls *how* data is rendered, iteratively re-encoding until questions become decidable

**Cost:** Only incurred for flagged timesteps, not every timestep

### Phase 3: Reason (Interpretation)

**What:** [[MultimodalLLMAgents]] inspect visualizations and issue verdicts

**Workflow:**
1. **Observe** — summarize visual features before requesting tools (anchoring in what's present)
2. **Investigate** — probe data via ParaView tool calls (camera, slices, queries, screenshots)
3. **Confirm/Dismiss** — emit structured JSON verdict

**Verdict types:**
- **Confirmed anomaly:** classification, severity, reasoning, recommended action
- **Dismissed false positive:** why trigger fired but it's not a problem
- **Inconclusive:** recommended next action (e.g., "need longer time history")

**Cost:** Seconds of latency per alert, metered API fee

## Why This Design?

**Two motivating constraints:**

1. **VLMs cannot scan for anomalies** — spatial reasoning 27.5%, chart reasoning 47.1% (GPT-4o) vs. 80.5% (humans). Adequate to *confirm* flagged conditions, insufficient to *discover* them. ([[sources/Xu-2026-Vigil]]) [1]

2. **Per-inference cost** — invoking model at every timestep across thousands of jobs costs more than compute it saves. Neither constraint relaxes with foreseeable model improvements.

**Therefore:** Triggers watch (cheap, continuous), agent understands (expensive, selective).

## Separation of Concerns

| Capability | Trigger Phase | Agent Phase |
|------------|---------------|-------------|
| **Coverage** | Every timestep | Only alerts |
| **Latency** | <10μs | Seconds |
| **Semantic depth** | Boolean (yes/no) | Classification + reasoning |
| **False positives** | Cannot filter | Can dismiss with explanation |
| **Spatial reasoning** | None (operates on scalars) | Multi-view, zoom, re-slice |
| **Cost** | Negligible | Metered API fee |

## Generalization Beyond Vigil

The pattern applies wherever:
- Deterministic checks can narrow the search space
- Semantic interpretation requires expensive inference
- Real-time decisions needed (can't wait for batch post-processing)

**Examples:**
- Experimental data streams (telescope, particle detector)
- Medical imaging (flag suspicious regions → radiologist AI reviews)
- Financial fraud (rule-based flags → LLM investigates transaction context)

## Related Concepts

- [[DarkWaste]] — the problem this architecture addresses
- [[PhysicsAwareTriggers]] — the detection layer
- [[VisualizationAsAgentInterface]] — why rendering is the encoding
- [[MultimodalLLMAgents]] — the reasoning layer
- [[TriggerGatedInference]] — invoke expensive models selectively

## Related Methods

- [[DerivedQuantityOperators]] — trigger phase computation
- [[AgentDrivenVisualization]] — reason phase probing
- [[In-TransitStreaming]] — render phase data movement
- [[StructuredVerdictGeneration]] — reason phase output

## Papers

- [[sources/Xu-2026-Vigil]] — introduced and demonstrated the architecture across 4 HPC codes

---

**Why it matters:** This is a reusable architectural pattern for combining deterministic checks with AI reasoning in latency-sensitive, resource-constrained environments. The separation of detection (cheap, always-on) from interpretation (expensive, selective) is key to production viability.
