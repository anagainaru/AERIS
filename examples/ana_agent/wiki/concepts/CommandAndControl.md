# Command and Control

**Category:** Workflow Pattern  
**Domain:** HPC Simulation Steering

---

## Definition

**Interactive runtime control of scientific simulations**, enabling parameter changes, adaptive refinement, and workflow steering without restarting. Separates orchestration logic from simulation execution.

---

## Key Capabilities

1. **Runtime steering:** Change simulation parameters mid-flight
2. **Adaptive workflows:** Conditional branching based on intermediate results
3. **Resource reallocation:** Adjust compute based on current needs
4. **Campaign management:** Orchestrate multiple coupled simulations

---

## Papers Using This

- [[sources/Mehta-2025-CommandControl]] — **Primary paper:** In-situ workflow control

---

## Related Concepts

- [[In-SituMonitoring]] — Monitoring enables steering decisions
- [[ComputationalSteering]] — Interactive parameter control
- [[AgenticWorkflows]] — Agent-driven orchestration
- [[AutomatedFeedbackLoops]] — Closed-loop adaptation

---

## Vigil Connection

**Potential future capability:**
- Vigil detects simulation issues (monitor)
- Command-and-control steers to recovery (control)
- Example: Adjust timestep when trigger fires

---

**Status:** Workflow steering pattern — complements monitoring systems
