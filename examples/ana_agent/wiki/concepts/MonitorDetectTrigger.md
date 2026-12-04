# Monitor-Detect-Trigger

**Category:** Monitoring Pattern  
**Domain:** Systems Monitoring / HPC

---

## Definition

**Three-phase monitoring paradigm:** continuously monitor state, detect anomalies, trigger responses. Separates always-on watching from conditional action.

---

## Pattern

```
Monitor (continuous) → Detect (condition evaluation) → Trigger (action)
```

**Key property:** Only trigger phase incurs action cost — monitor and detect are low-overhead.

---

## Vigil Implementation

**Trigger-Render-Reason** embodies this:
1. **Monitor:** Every timestep evaluation (via derived quantities)
2. **Detect:** Trigger condition fires (physics-aware predicates)
3. **Trigger:** Render + agent reasoning (expensive actions)

---

## Papers Using This

- [[sources/Xu-2026-Vigil]] — Explicit three-phase architecture
- [[sources/Xu-2026-DerivedOperators]] — Infrastructure for monitor/detect
- Implicit in [[sources/Mehta-2025-CommandControl]] — workflow steering

---

## Related Concepts

- [[TriggerRenderReason]] — Specific implementation
- [[PhysicsAwareTriggers]] — Detection mechanism
- [[ReactiveMonitoring]] — Conditional action pattern
- [[TriggerGatedInference]] — Only invoke expensive models on trigger

---

## Design Principle

**Cheap always-on, expensive on-demand:**
- Monitor: Sub-10 μs per timestep
- Detect: Boolean evaluation (negligible)
- Trigger: Seconds (but rare — only flagged states)

---

**Status:** Foundational monitoring pattern — enables scalable runtime assessment
