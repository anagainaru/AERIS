# Trigger-Render-Reason Method

**Category:** Monitoring Methodology  
**Domain:** HPC Simulation Monitoring  
**Source:** [[sources/Xu-2026-Vigil]]

---

## Method Description

Three-phase pipeline for science-aware simulation monitoring combining deterministic physics triggers with multimodal LLM reasoning.

---

## Phases

### Phase 1: Trigger (Detection)
- **Frequency:** Every timestep
- **Cost:** Sub-10 microseconds
- **Mechanism:** Physics-aware predicates over derived quantities
- **Output:** Boolean alert (triggered / not triggered)

### Phase 2: Render (Encoding)
- **Frequency:** Only flagged timesteps
- **Cost:** Seconds (streaming + rendering)
- **Mechanism:** In-transit data flow to ParaView visualization
- **Output:** Pre-configured views (volumes, isosurfaces, slices)

### Phase 3: Reason (Interpretation)
- **Frequency:** Only triggered states
- **Cost:** Seconds (LLM inference)
- **Mechanism:** Multimodal agent inspects renderings, controls visualization
- **Output:** Structured JSON verdict (classification, severity, action)

---

## Workflow

```
Simulation timestep
    ↓
[Trigger Phase] Evaluate physics predicates
    ↓ (if fired)
[Render Phase] Stream data → Generate visualizations
    ↓
[Reason Phase] Agent observes → investigates → confirms/dismisses
    ↓
Structured verdict (continue / alert / terminate)
```

---

## Key Innovation

**Separation of concerns:**
- Cheap monitoring (always-on)
- Expensive reasoning (on-demand)
- Physics grounding (triggers) + semantic understanding (agents)

---

## Applications

- [[sources/Xu-2026-Vigil]] — Simulation correctness monitoring
- Potential: Experimental data streams, telescope observations

---

## Related Methods

- [[MonitorDetectTrigger]] — Conceptual pattern
- [[PhysicsAwareTriggers]] — Trigger design
- [[AgentDrivenVisualization]] — Reason phase technique

---

**Status:** Foundational monitoring methodology — combines HPC, visualization, AI
