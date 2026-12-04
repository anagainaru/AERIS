# Cernuda et al. 2024 — Hades: Context-Aware Active Storage Framework

**Citation:** Jaime Cernuda, Luke Logan, Ana Gainaru, Scott Klasky, Jay Lofstead, Anthony Kougkas, Xian-He Sun. "Hades: A Context-Aware Active Storage Framework for Accelerating Large-Scale Data Analysis." IEEE CCGrid 2024.

**Source:** `papers/raw/COEUS-cernuda2024hades.pdf`  
**Paper Type:** Active storage / In-transit computing  
**Date Added:** 2026-12-02

---

## Abstract

**Problem:** Analysis phase in HPC workflows faces I/O bottlenecks — queries require iterative traversals of large files, constrained by low I/O performance.

**Solution:** **Hades** — context-aware I/O layer that actively computes derived quantities asynchronously during data production (in-transit) and caches them for fast queries during analysis.

**Result:** 3-4x performance improvement for producer-consumer workflows

---

## Key Concepts

**Active Storage:** Compute derived quantities (statistics, integrals) during data production phase rather than waiting for analysis  
**In-Transit Computing:** Process data while it moves from producer to storage  
**Hierarchical Buffering:** Intelligent placement across storage tiers with access-aware prefetching  
**SQL-based Query API:** Scientists query pre-computed quantities instead of raw data

---

## Technical Details

**Implementation:**
- Adios2 plugin engine
- Hermes buffering platform
- Transparent to Adios-powered applications

**Features:**
- Calculator language for defining derived quantities
- Metadata tracking
- Context-aware data placement
- Reduces superfluous I/O movements

---

## Connections

**Relates to [[sources/Xu-2026-Vigil]]:**
- Vigil computes [[DerivedQuantities]] in-situ (vorticity, Q-criterion)
- Hades pre-computes derived quantities in-transit
- Both avoid post-hoc processing bottleneck

**Shared pattern:** Push computation to where data is generated/flows

---

**Tags:** #active-storage #in-transit #ADIOS2 #derived-quantities #HPC-IO

**Status:** ✅ Ana Gainaru paper #3
