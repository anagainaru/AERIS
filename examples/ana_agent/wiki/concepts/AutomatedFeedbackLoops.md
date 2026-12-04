# Automated Feedback Loops

**Category:** Control Pattern  
**Domain:** Scientific Workflows / AI-HPC

---

## Definition

**Closed-loop systems where computational results automatically inform next actions** without human intervention. Sensor → analysis → decision → action → repeat.

---

## Examples

**Vigil (potential future):**
```
Trigger fires → Agent diagnoses → Steering adjusts parameters → Continue
```

**Recycler:**
```
Simulation data → ML training → Surrogate identifies gap → Launch next simulation
```

**AERIS:**
```
Agent computes property → Validates → Updates vault → Informs next query
```

---

## Components

1. **Sensor:** Monitor state (triggers, metrics)
2. **Analyzer:** Interpret state (agent reasoning, ML model)
3. **Decider:** Choose action (rule-based or learned)
4. **Actuator:** Execute action (steering, launch jobs)

---

## Papers Using This

- [[sources/Recycler-InTransitML]] — AI-informed feedback steers campaign
- [[sources/Mehta-2025-CommandControl]] — Workflow steering loops
- Future direction for [[sources/Xu-2026-Vigil]] — trigger → steer

---

## Related Concepts

- [[CommandAndControl]] — Infrastructure for loops
- [[ComputationalSteering]] — Actuation mechanism
- [[ReactiveMonitoring]] — Sensor component
- [[AgenticWorkflows]] — Agents as loop controllers

---

## Autonomy Levels

**Manual:** Human in loop  
**Semi-automated:** Human approves actions  
**Fully automated:** Loop runs autonomously

**Trend:** Scientific computing → automated loops

---

**Status:** Emerging pattern — AI agents enable autonomous closed-loop science
