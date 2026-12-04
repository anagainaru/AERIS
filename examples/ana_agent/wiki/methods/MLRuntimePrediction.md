# ML Runtime Prediction

**Category:** Scheduling Method  
**Domain:** HPC Job Scheduling  
**Source:** [[sources/Sun-2026-RuntimePrediction]]

---

## Method Description

**Machine learning-based prediction of HPC job runtimes** to improve scheduler decisions, replacing inaccurate user-provided estimates with learned predictions from historical data.

---

## Procedure

### Phase 1: Data Collection
- **Historical job logs:** Completed jobs with actual runtimes
- **Features extracted:**
  - Application/code name
  - Allocation size (nodes, cores)
  - Input parameters (when available)
  - User identity
  - Submission time/queue

### Phase 2: Model Training
1. **Feature engineering:** Encode categorical variables, normalize numerical
2. **Regression model:** Predict continuous runtime value
3. **Models tested:** Random Forest, Gradient Boosting, Neural Networks
4. **Validation:** Hold-out test set

### Phase 3: Scheduler Integration
1. **Job submission:** User provides estimate (optional)
2. **ML prediction:** Model predicts runtime from features
3. **Scheduler uses prediction:** EASY backfilling with predicted runtimes
4. **Online learning:** Update model as jobs complete

---

## Challenges

**Input-sensitive workloads:**
- Runtime varies dramatically with input data
- Hard to predict without input characterization
- Solution: Workload classification, input profiling

**Estimation bias:**
- Users systematically over/underestimate
- Solution: ML learns actual patterns, not user guesses

---

## Applications

- [[sources/Sun-2026-RuntimePrediction]] — EASY backfilling scheduler
- General: Any HPC scheduler using runtime estimates

---

## Evaluation Metrics

- **Prediction error:** MAE, RMSE vs. actual runtime
- **Scheduler performance:** Queue wait time, utilization
- **Comparison baseline:** User-provided estimates

---

## Related Methods

- [[EASYBackfilling]] — Consumer of predictions
- [[RuntimePrediction]] — Concept
- [[InputSensitiveWorkloads]] — Challenge case

---

**Status:** ML-for-HPC method — improves scheduling efficiency
