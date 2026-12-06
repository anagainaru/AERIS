# Computational Steering

**Category:** Interactive HPC Pattern  
**Domain:** Simulation Control

---

## Definition

**Interactive modification of simulation parameters during execution**, enabling real-time exploration and adaptive refinement. User or agent adjusts inputs based on current state without restarting.

---

## Use Cases

1. **Parameter exploration:** Adjust physics parameters to explore regimes
2. **Adaptive refinement:** Increase resolution in regions of interest
3. **Error correction:** Fix parameter mistakes without losing work
4. **Campaign efficiency:** Skip uninteresting parameter ranges early

---

## Implementation Requirements

- **Bidirectional communication:** Simulation ← control signals
- **Checkpoint/restart:** May need intermediate state saves
- **Low-latency feedback:** Real-time visualization + control

---

## Papers Using This

- [[sources/Mehta-2025-CommandControl]] — In-situ workflow steering
- Implicit in [[sources/Xu-2026-Vigil]] future work (steering based on triggers)

---

## Related Concepts

- [[CommandAndControl]] — Broader orchestration pattern
- [[AgentDrivenVisualization]] — Agents steering visualization
- [[ReactiveMonitoring]] — Monitoring enables steering decisions

---

## Steering Agents

**Future direction:** Agents as steering controllers
- Monitor simulation via Vigil
- Decide parameter adjustments
- Issue steering commands
- Close the loop: AI-driven adaptive simulation

---

**Status:** Established HPC capability — potential for agentic control
