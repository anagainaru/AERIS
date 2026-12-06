# Xu et al. 2026 — Rich Derived Quantity Operators for In Situ Processing

**Citation:** Hua Xu, Jaime Cernuda, Ana Gainaru, Scott Klasky, Michela Taufer, Nigel Tan, Anthony Kougkas, Xian-He Sun, et al. "Rich I/O-centric Derived Quantity Operators for Advanced In Situ Processing." IEEE eScience 2026.

**Source:** `papers/raw/Rich_I_O-centric_Derived_Quantity_Operators_for_Advanced_In_Situ_Processing.pdf`  
**Paper Type:** In situ processing / I/O systems  
**Date Added:** 2026-12-02

---

## Core Contribution

**Problem:** Embedding analysis into scientific codes is impractical. Existing derived-quantity frameworks don't support **dependent operators** (need data from previous timesteps/runs).

**Solution:** Pluggable operator framework within I/O libraries enabling:
- Cross-timestep analysis (temporal diagnostics)
- Cross-run analysis (correctness validation vs. reference)
- Transparent in situ processing without modifying host application

---

## Two Operator Classes

1. **Independent operators:** `y = f(x)` — compute from current timestep only (lightweight reductions)
2. **Dependent operators:** `y = f(x, g(x'))` — require data from previous timesteps or prior runs

**Examples of dependent:**
- Binary integrity checking vs. validated reference
- Cross-run numerical comparison (precision/compiler effects)
- Temporal diagnostics with sliding window

---

## Key Innovation

**Operator-aware hierarchical storage:**
- Operators declare metadata requirements
- State managed through I/O path (not parallel file system)
- Persistent storage bindings for cross-run access
- No PFS latency penalty

---

## Connection to [[sources/Xu-2026-Vigil]]

**DIRECT OVERLAP:**
- Vigil's [[DerivedQuantityOperators]] (vorticity, Q-criterion, dissipation) are **independent operators** from this paper!
- Vigil's operator graph (Table II in Vigil) uses these concepts
- Both papers by **Hua Xu** + Ana Gainaru + Scott Klasky
- This paper is the **foundational work** for Vigil's trigger layer

**Timeline:** This paper (eScience 2026) → Vigil (SC26 2026) builds on it

---

## Concepts

- [[DerivedQuantities]] — values computed from simulation output (vorticity, divergence, etc.)
- [[IndependentOperators]] — compute from current timestep
- [[DependentOperators]] — require historical/cross-run state
- [[In-SituAnalysis]] — process data during simulation, not post-hoc
- [[OperatorMetadata]] — declarations for data requirements, placement

---

## Technical Details

**Implementation:**
- High-level I/O library integration
- ADIOS2 SST streaming transport
- Hierarchical storage management
- Operator-declared metadata for prefetching

**Use cases:**
- Runtime correctness validation
- Cross-run error norms
- Temporal derivatives with sliding windows

---

## Cross-Paper Synthesis

**This paper provides the infrastructure that Vigil's monitoring uses:**
- Vigil's "derived quantities" (Table II) = independent operators from this paper
- Vigil's trigger phase evaluates these operators every timestep
- Both avoid post-hoc I/O bottleneck by computing in-situ

**Architectural fit:**
```
Derived Operators (this paper)
↓
Vigil Trigger Phase (derived quantities → triggers)
↓
Vigil Render + Reason (agent-based interpretation)
```

---

**Tags:** #derived-quantities #in-situ #ADIOS2 #operators #HPC-IO

**Status:** ✅ **Foundation for Vigil** — Ana Gainaru paper #5, connects to Vigil paper #1!
