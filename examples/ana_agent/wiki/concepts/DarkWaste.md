# Dark Waste

## Definition

**Dark waste** refers to scientific simulations that run to completion, report success, and consume their full allocation while producing scientifically meaningless results ([[sources/Xu-2026-Vigil]]).

This contrasts with visible waste (crashed jobs, timeouts, hangs) that HPC facilities already measure.

## Characteristics

- Simulations complete normally without crashes
- Report "success" exit codes
- Consume millions of core-hours
- Produce **scientifically invalid results**:
  - Wrong boundary conditions
  - Insufficient resolution
  - Stability violations
  - Floating-point drift
  - Converging to incorrect steady states
  - Generating unphysical values (negative densities, etc.)

## Why It's Invisible

No production HPC monitoring system detects dark waste because:

1. **System monitors measure execution, not science** — CPU util, I/O throughput, node health
2. **Exit codes report computational success** — "completed 100,000 timesteps" ≠ "computed valid physics"
3. **Post-hoc analysis comes too late** — hours/days after completion, misaligned with runtime decisions
4. **Domain expertise required** — only scientists examining visualizations can judge validity

## Magnitude of the Problem

From [[sources/Xu-2026-Vigil]]:
- Failed apps consumed **9%** of Blue Waters node-hours (1.5% of runs)
- Timeout failures took **32.86%** of Mira's 32.44 billion core-hours
- **98%** of failures originated in software/user behavior, not hardware
- Dark waste is likely **more prevalent** than visible failures (unquantified)

## Examples

**CFD run converging to incorrect steady state:**  
Solver reports convergence, residuals drop below threshold, but boundary conditions were wrong. Result is physically meaningless.

**Climate model generating negative densities:**  
Simulation runs 10,000 timesteps successfully, but grid cells develop negative atmospheric density due to insufficient resolution. No crash, just nonsense.

**Reduced-precision shock capture:**  
Sod shock tube benchmark passes convergence checks but corrupted shock profiles due to FP32 instead of FP64 (Xu et al. cite prior work [1]).

## Solution Approach ([[TriggerRenderReason]])

Vigil addresses dark waste via:
1. **Physics-aware triggers** — detect unphysical states (negative values, conservation violations)
2. **Semantic interpretation** — LLM agents assess whether flagged states are truly failures
3. **Early intervention** — halt runs before full allocation consumed

## Related Concepts

- [[PhysicsAwareTriggers]] — the detection mechanism
- [[In-SituMonitoring]] — runtime (not post-hoc) assessment
- [[MultimodalLLMAgents]] — the interpretation layer
- [[SilentDataCorruption]] — hardware-induced errors (narrower than dark waste)

## Papers

- [[sources/Xu-2026-Vigil]] — introduced and named the concept

---

**Why it matters:** Dark waste represents a massive, unmeasured inefficiency in HPC resource usage. If even 5% of jobs produce invalid science, that's hundreds of millions of wasted core-hours annually across DOE facilities.
