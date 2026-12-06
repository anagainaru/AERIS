# In-Transit ML Training

**Category:** ML Training Method  
**Domain:** Simulation Campaigns + ML  
**Source:** [[sources/Recycler-InTransitML]]

---

## Method Description

**Train ML models on data streaming from multiple parallel simulations** before data reaches storage. Replaces file-based training with in-memory data flow.

---

## Architecture

```
Simulation 1 ──┐
Simulation 2 ──┼──> In-transit stream ──> ML training process
Simulation 3 ──┘
```

**Key property:** Data flows through memory/network, not file system.

---

## Procedure

1. **Campaign launch:** Multiple simulations explore parameter space
2. **In-transit streaming:** Each simulation publishes data (ADIOS2 SST)
3. **Online training:** ML model subscribes, trains on streamed data
4. **Model updates:** Periodically checkpoint trained model
5. **Campaign steering:** Model identifies gaps → launch next simulations

---

## Advantages

1. **Scale:** Train on much larger datasets (don't need to store all data)
2. **Speed:** No I/O bottleneck
3. **Efficiency:** Maximal data throughput
4. **Adaptation:** Can steer campaign based on early training

---

## Applications

- [[sources/Recycler-InTransitML]] — Laser wakefield acceleration surrogate training
- General: Any simulation campaign producing massive data

---

## Related Methods

- [[In-TransitStreaming]] — Infrastructure
- [[SurrogateModels]] — Training target
- [[AutomatedFeedbackLoops]] — Campaign steering

---

## Technical Requirements

- **Streaming infrastructure:** ADIOS2, SENSEI
- **ML framework:** PyTorch, TensorFlow with streaming data loaders
- **Co-deployment:** Training on same allocation as simulations

---

**Status:** Scaling method for ML on HPC-scale data
