# Runtime Prediction

**Category:** Scheduling / Performance Modeling  
**Domain:** HPC Job Scheduling

---

## Definition

**ML-based prediction of job runtime** to improve scheduler decisions. Predicts how long a job will execute based on code, input, allocation, and historical patterns.

---

## Motivation

**Problem:** Users provide inaccurate runtime estimates
- Too short → job killed before completion
- Too long → wasted allocation, poor scheduler decisions

**Solution:** ML models learn actual runtimes from history

---

## Application (Sun et al.)

**EASY backfilling scheduler** ([[sources/Sun-2026-RuntimePrediction]]):
- Predict runtime for queued jobs
- Improve backfilling decisions
- Reduce wait times
- Better resource utilization

---

## Papers Using This

- [[sources/Sun-2026-RuntimePrediction]] — **ML-based runtime prediction for EASY scheduling**

---

## Related Concepts

- [[EASYBackfilling]] — Scheduling algorithm using predictions
- [[InputSensitiveWorkloads]] — Workloads where runtime varies by input
- [[EstimationBias]] — Problem prediction addresses

---

## Technical Approach

**Features:**
- Job code/application name
- Input size/parameters
- Allocation size (nodes, cores)
- Historical patterns

**ML models:** Regression (predict continuous runtime value)

---

## Challenges

**Input-sensitive workloads:**
- Runtime varies dramatically with input data
- Hard to predict without input characterization
- Requires fine-grained feature engineering

---

**Status:** ML-for-HPC application — improves scheduling efficiency
