# Reactive Monitoring

**Category:** Monitoring Pattern  
**Domain:** Systems / HPC

---

## Definition

Event-driven monitoring where actions trigger only upon detecting specific conditions. Contrasts with continuous polling or logging of all state.

---

## Key Pattern

```
IF condition_violated THEN alert/analyze
ELSE continue_silently
```

Minimizes overhead by processing only flagged events, not every timestep.

---

## Papers Using This

- [[sources/Xu-2026-Vigil]] — Trigger-gated agent invocation embodies reactive pattern
- [[sources/Mehta-2025-CommandControl]] — Reactive workflow steering

---

## Related Concepts

- [[TriggerRenderReason]] — Specific reactive architecture
- [[PhysicsAwareTriggers]] — Condition detection mechanism
- [[TriggerGatedInference]] — Only invoke expensive models on alerts

---

## Advantages

1. **Scalability:** Cheap monitoring always-on, expensive analysis only when needed
2. **Low overhead:** Most timesteps incur minimal cost
3. **Alert fatigue reduction:** Only surface meaningful events

---

## Vigil Implementation

- **Trigger phase:** Every timestep, negligible cost
- **Render phase:** Only flagged timesteps
- **Reason phase:** Only when triggered

This three-tier reactive design amortizes expensive LLM inference across millions of timesteps.

---

**Status:** General pattern — Vigil applies to HPC simulation monitoring
