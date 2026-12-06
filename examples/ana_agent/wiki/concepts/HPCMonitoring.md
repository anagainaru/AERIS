# HPC Monitoring

**Category:** Systems Infrastructure  
**Domain:** High-Performance Computing

---

## Definition

Production monitoring systems tracking **execution health** of HPC resources: CPU/GPU utilization, memory, network, I/O bandwidth, job scheduling, power consumption. Monitors *how* simulations run, not *what* they compute.

---

## Production Tools

**LDMS (Lightweight Distributed Metric Service):**
- Hardware sensor data
- Real-time metric collection at scale

**XDMoD (XD Metrics on Demand):**
- Job-level analytics
- Resource utilization reports
- Historical trends

---

## Limitations (Vigil Context)

Existing HPC monitoring:
- ✅ Detects crashes, hangs, resource exhaustion
- ❌ Cannot detect **scientifically invalid results**
- ❌ No physics semantics
- ❌ Treats simulation as black box

This gap motivates [[sources/Xu-2026-Vigil]]'s approach to **science-aware monitoring**.

---

## Papers Referencing This

- [[sources/Xu-2026-Vigil]] — Contrasts with science-aware monitoring
- [[sources/Brewer-2026-AICoupledHPC]] — Context for AI-HPC integration

---

## Related Concepts

- [[In-SituMonitoring]] — Application-level monitoring
- [[DarkWaste]] — Failure mode HPC monitoring misses
- [[ReactiveMonitoring]] — Event-driven monitoring paradigm

---

**Status:** Established HPC infrastructure — provides context for Vigil's novelty
