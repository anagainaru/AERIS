# The Recycler: In-Transit Machine Learning for Simulation Campaigns

**Citation:** "The Recycler: In-Transit Machine Learning on High-Fidelity Data from Simulation Campaigns as an Optimized Approach for Building Frontier Models."

**Source:** `papers/raw/pap646s2.pdf`  
**Paper Type:** In-transit ML / Exascale computing  
**Date Added:** 2026-12-02

---

## Core Innovation

**Problem:** Simulation campaigns (multiple parallel simulations) produce massive high-fidelity data at rates exceeding storage capacity. Usually requires orders-of-magnitude reduction before storage.

**Solution:** **The Recycler** — stream data from multiple simulations to train ML model in-transit (parallel to simulation), replacing file I/O with in-memory training.

**Result:** Train frontier models on much larger high-fidelity datasets than file-based workflows allow

---

## Key Concepts

**In-Transit ML:** Train ML model while data streams from simulations (before storage)  
**Simulation Campaigns:** Multiple parallel simulations exploring parameter spaces  
**Surrogate Model:** ML model replaces future simulations by interpolating covered parameter space  
**AI-Informed Feedback:** Model identifies where data is missing, steers next simulations

---

## Application

**Example:** Laser wakefield acceleration (LWFA) simulations
- Multiple particle-in-cell simulations stream plasma dynamics data
- ML learns latent space representation
- Model reconstructs electromagnetic fields
- Guides parameter space exploration

---

## Architecture

**Parallel streaming + training:**
- Multiple simulations → in-transit data stream → single ML training
- Data retention: in-memory (not file system)
- Maximizes data throughput
- Reduces overall computation time

---

## Connections

**Relates to [[sources/Brewer-2026-AICoupledHPC]]:**
- This is "AI-out-HPC" (ML orchestrates simulation campaigns)
- Also "AI-in-HPC" (surrogate model replaces simulations)

**Shared theme with other papers:**
- In-transit processing (like [[sources/Cernuda-2024-Hades]])
- Avoid storage bottleneck
- Online coupling of AI and HPC

---

**Tags:** #in-transit #ML #simulation-campaigns #exascale #surrogate-models

**Status:** ✅ Paper #8 — demonstrates in-transit ML at scale
