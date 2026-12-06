# Trigger-Gated Inference

**Category:** Performance Optimization Pattern  
**Domain:** AI + HPC / Vigil Architecture

---

## Definition

**Invoke expensive ML/LLM inference only when deterministic triggers fire**, not every timestep. Amortizes inference cost across millions of monitored timesteps.

---

## Vigil Pattern

**Without gating:**
- LLM agent inspects every timestep
- Cost: O(timesteps) × (seconds per inference)
- Infeasible for long simulations

**With trigger gating:**
- Cheap triggers watch every timestep (sub-10 μs)
- Expensive agent invoked only on alerts
- Cost: O(timesteps) × (μs) + O(alerts) × (seconds)
- Feasible: typical runs have 0-10 alerts across millions of steps

---

## Cost Comparison

**Simulation:** 1M timesteps  
**Trigger overhead:** 10 μs/timestep = 10 seconds total  
**Agent invocation:** 10 seconds/alert  
**Alerts:** ~5 per run  

**Total monitoring cost:** 10s (triggers) + 50s (agents) = 60s  
**Without gating:** 1M × 10s = 11,000 hours (infeasible)

---

## Papers Using This

- [[sources/Xu-2026-Vigil]] — **Core design principle:** Triggers gate agent invocation

---

## Related Concepts

- [[TriggerRenderReason]] — Architecture implementing gating
- [[PhysicsAwareTriggers]] — Deterministic gate
- [[ReactiveMonitoring]] — Only process flagged events
- [[MonitorDetectTrigger]] — Cheap monitoring, expensive reasoning

---

**Status:** Fundamental Vigil optimization — enables scalable AI monitoring
