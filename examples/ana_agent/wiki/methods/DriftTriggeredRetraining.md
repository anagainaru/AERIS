# Drift-Triggered Retraining

**Category:** Event-Driven Model Update Method  
**Domain:** Operational ML / Continual Learning  
**Source:** [[sources/Gainaru-2026-Apeiron]]

---

## Method Description

**Event-driven model update strategy** where retraining is triggered by detected distribution shift, not scheduled calendar events. Adapts only when drift occurs.

---

## Procedure

### Step 1: Baseline Monitoring
- Establish baseline distribution metrics
- Define drift detection thresholds
- Configure monitoring frequency

### Step 2: Continuous Monitoring
- Monitor incoming data/predictions
- Apply drift detection tests
- Compare to baseline

### Step 3: Drift Detection Event
- When drift test fires:
  - Log drift event
  - Assess drift magnitude/type
  - Determine if adaptation needed

### Step 4: Triggered Retraining
- Dispatch retraining job
- Apply continual learning strategy
- Update model with new data
- Validate adapted model

### Step 5: Redeployment
- Checkpoint adapted model
- Replace operational model
- Reset baseline (new distribution becomes reference)

---

## Advantages

1. **Efficiency:** Only retrain when needed
2. **Responsiveness:** Adapt to actual distribution changes
3. **Resource savings:** No wasted computation on stable periods

---

## Applications

- [[sources/Gainaru-2026-Apeiron]] — Apeiron core paradigm (vs. scheduled updates)

---

## Related Methods

- [[MonitorDetectAdapt]] — Full workflow including drift triggering
- [[DriftDetection]] — Detection mechanism

---

## Comparison to Alternatives

**Drift-triggered vs. Scheduled:**
- More efficient (adapts only when needed)
- Requires drift detection infrastructure

**Drift-triggered vs. Online learning:**
- Less frequent updates (batch not streaming)
- Lower computational overhead
- Better for abrupt drift

---

**Status:** Core Apeiron update strategy — event-driven model lifecycle
