# Monitor-Detect-Adapt Method

**Category:** Continual Learning Workflow  
**Domain:** Operational ML / Model Lifecycle  
**Source:** [[sources/Gainaru-2026-Apeiron]]

---

## Method Description

**Three-phase continual learning loop** for operational ML systems: continuously monitor performance, detect drift when it occurs, adapt model to new distribution.

---

## Procedure

### Phase 1: Monitor
- Observe data streams and model outputs
- Compute monitoring metrics (accuracy, loss, distribution statistics)
- Log performance over time
- **Continuous:** Always-on monitoring

### Phase 2: Detect
- Apply drift detection tests (change-point, windowing)
- Evaluate if distribution shift occurred
- Trigger adaptation event when drift detected
- **Event-driven:** Fires on threshold violation

### Phase 3: Adapt
- Select continual learning strategy (EWC, replay, architecture-based)
- Dispatch retraining job
- Update model with new data
- Checkpoint adapted model
- Redeploy into operational workflow

---

## Loop Execution

```
while operational:
    1. Monitor → Collect metrics
    2. If drift detected:
        3. Adapt → Update model
        4. Redeploy → Replace operational model
    5. Continue monitoring
```

---

## Applications

- [[sources/Gainaru-2026-Apeiron]] — Core Apeiron workflow via ContinuousMonitor
- AERIS deployment: 14% → 6% false predictions
- MOAT deployment: 6 regime shifts/month handled
- IGNOS deployment: 61% distribution expansion maintained

---

## Related Methods

- [[DriftTriggeredRetraining]] — Event-driven updates
- [[TriggerRenderReasonMethod]] — Similar monitoring pattern (Vigil)

---

## Comparison to Scheduled Retraining

| **Monitor-Detect-Adapt** | **Scheduled Retraining** |
|---------------------------|--------------------------|
| Event-driven (drift triggers) | Time-driven (calendar) |
| Adapts when needed | Adapts periodically |
| Efficient (no wasted retraining) | May retrain unnecessarily |
| Requires drift detection | Simpler to implement |

---

**Status:** Apeiron core methodology — operational continual learning pattern
