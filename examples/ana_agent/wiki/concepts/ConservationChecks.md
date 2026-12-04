# Conservation Checks

**Category:** Physics-Based Verification  
**Domain:** Scientific Simulation Validation

---

## Definition

Runtime assertions monitoring whether simulations preserve conserved quantities (energy, mass, momentum, charge). Violations indicate numerical error, unphysical dissipation, or implementation bugs.

---

## Examples from Papers

**Energy dissipation budget** (Navier-Stokes):
```
eps_numerical / eps_total > threshold
```
- If numerical dissipation dominates physical dissipation → under-resolved simulation
- Detected in Xcompact3d Taylor-Green vortex test case

**Mass conservation** (generic):
```
|total_mass - initial_mass| / initial_mass > tolerance
```

**Momentum conservation** (particle methods):
```
|total_momentum| > drift_threshold
```

---

## Papers Using This

- [[sources/Xu-2026-Vigil]] — Conservation checks as trigger family
- [[sources/Xu-2026-DerivedOperators]] — Infrastructure for computing conserved quantities

---

## Related Concepts

- [[PhysicsAwareTriggers]] — Broader trigger framework
- [[DerivedQuantities]] — Computed conserved quantities
- [[DarkWaste]] — Failure mode conservation checks detect

---

## Why Important

Simulations can run to completion while violating physics. Conservation checks catch this **during** execution rather than discovering after wasting allocation.

---

**Status:** Specific trigger family — physics-based correctness monitoring
