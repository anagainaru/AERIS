# Sun et al. 2026 — Runtime Prediction for Scheduling

**Citation:** Sai Rithvik Gundla, Heagen Bell, Mary Jeevana Pudota, Ana Gainaru, Hongyang Sun. "Beyond Regression Accuracy: Evaluating Runtime Prediction for Scheduling Input-Sensitive Workloads." 2026.

**Source:** `papers/raw/hongyang26_Scheduling_with_Runtime_Prediction.pdf`  
**Paper Type:** HPC scheduling / ML for runtime prediction  
**Date Added:** 2026-12-02

---

## Core Question

**Does improved runtime prediction accuracy necessarily translate into improved scheduling performance?**

Answer: **No.** Regression accuracy alone doesn't determine scheduling performance. **Estimation bias** matters more than MAE/R² for EASY Backfilling.

---

## Key Findings

**Workload:** MRI brain segmentation (input-sensitive — runtime varies 5000-9000s despite identical configs)

**Result:** Mild multiplicative calibration of ML predictions stabilizes scheduler, outperforms raw accuracy. Underestimation causes cascading failures.

---

## Concepts

- [[InputSensitiveWorkloads]] — runtime varies by input structure, not metadata
- [[RuntimePrediction]] — estimating job execution time for scheduling
- [[EASYBackfilling]] — reservation-based HPC scheduling policy
- [[EstimationBias]] — systematic over/underestimation affects scheduling dynamics

---

## Connections

**Relates to HPC theme:**
- Runtime prediction complements [[DarkWaste]] detection (both address job completion)
- Scheduling decisions based on predictions (similar to trigger-based monitoring)

---

**Tags:** #HPC #scheduling #ML #runtime-prediction #backfilling

**Status:** ✅ Ana Gainaru paper #4
