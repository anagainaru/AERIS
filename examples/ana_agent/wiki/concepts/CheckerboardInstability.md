# Checkerboard Instability

**Category:** Numerical Phenomenon  
**Domain:** Lattice Boltzmann Methods / CFD

---

## Definition

Grid-scale oscillation pattern in lattice Boltzmann simulations where adjacent cells alternate in value, creating a checkerboard visual pattern. Indicates numerical instability, typically from violating stability bounds on relaxation time (BGK parameter τ).

---

## Physical Manifestation

- **Visual:** Alternating high/low values on spatial grid
- **Statistical signature:** Variance spike (12+ orders of magnitude)
- **Cause:** Under-relaxation (τ too small) → non-physical oscillations
- **Consequence:** Simulation diverges, produces invalid results

---

## Detection

**Trigger condition:**
```
variance(velocity_field) > 10^12 * baseline_variance
```

Detected early (timestep ~54,000 in LBM test case) before complete divergence.

---

## Papers Using This

- [[sources/Xu-2026-Vigil]] — Example failure mode detected by physics-aware triggers

---

## Related Concepts

- [[PhysicsAwareTriggers]] — Detection mechanism
- [[DarkWaste]] — Type of failure this represents
- [[In-SituMonitoring]] — Runtime detection approach

---

## Domain Context

Specific to **D2Q9 Lattice Boltzmann Method** (2D, 9-velocity BGK collision model). Stability condition: τ > 0.5. Violations manifest as this instability pattern.

---

**Status:** Domain-specific failure mode — illustrative example of dark waste detection
