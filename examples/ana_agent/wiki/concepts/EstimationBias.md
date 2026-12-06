# Estimation Bias

**Category:** Human Factors / Scheduling  
**Domain:** HPC Resource Management

---

## Definition

**Systematic errors in user-provided job runtime estimates.** Users consistently overestimate (to avoid job kills) or underestimate (unrealistic expectations), degrading scheduler performance.

---

## Patterns

**Overestimation:**
- Users add "safety margin" to avoid kills
- Result: Wasted allocations, poor backfilling

**Underestimation:**
- Optimistic guess
- Result: Jobs killed before completion, wasted work

**Round numbers:**
- Users pick 1 hour, 2 hours, 24 hours
- Actual runtimes: 42 min, 1h13m, 18h → estimates poorly calibrated

---

## Impact on Scheduling

**EASY backfilling:**
- Conservative due to inflated estimates
- Miss backfilling opportunities
- Lower utilization

**ML prediction** ([[sources/Sun-2026-RuntimePrediction]]):
- Learn actual runtimes, not user estimates
- Correct for systematic bias
- Improve scheduler decisions

---

## Papers Using This

- [[sources/Sun-2026-RuntimePrediction]] — Motivation for ML-based prediction

---

## Related Concepts

- [[RuntimePrediction]] — Addresses bias via ML
- [[EASYBackfilling]] — Degraded by poor estimates
- [[InputSensitiveWorkloads]] — Makes estimation harder

---

## Why Users Struggle

1. **Input-sensitivity:** Runtime varies by input (hard to predict)
2. **Risk aversion:** Prefer overestimate to job kill
3. **Lack of feedback:** Don't see actual vs. estimated
4. **Copy-paste:** Reuse old estimates without updating

---

**Status:** Fundamental scheduler challenge — ML provides correction mechanism
