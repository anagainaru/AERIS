# Silent Data Corruption

**Category:** Hardware Error / Reliability  
**Domain:** HPC Systems

---

## Definition

Bit-flips and hardware-induced errors that alter data values without triggering crashes or error codes. Data becomes incorrect silently, corrupting results without detection.

---

## Characteristics

- **Source:** Cosmic rays, voltage fluctuations, aging hardware
- **Detection:** Difficult — requires checksums, ECC, algorithm-based fault tolerance
- **Consequence:** Simulation computes with corrupt data → invalid results

---

## Contrast with Dark Waste

| **SDC (Silent Data Corruption)** | **Dark Waste** |
|----------------------------------|----------------|
| Hardware-induced errors | Algorithm/parameter errors |
| Bit-level corruption | Physics-level incorrectness |
| Stochastic occurrence | Deterministic from setup |
| Smoothness-based detection | Physics-semantic detection |

---

## Papers Using This

- [[sources/Xu-2026-Vigil]] — Contrasts Vigil's physics-aware approach with SDC detectors

---

## Related Concepts

- [[DarkWaste]] — Distinct failure mode (not hardware-induced)
- [[PhysicsAwareTriggers]] — Different detection approach than SDC methods

---

## Detection Approaches (Existing)

**ABFT (Algorithm-Based Fault Tolerance):**
- Checksums over numerical arrays
- Smooth-field assumptions

**SDC Detectors:**
- Statistical anomaly detection
- Can catch bit-flips but miss converging-to-wrong-answer

---

**Status:** Established HPC reliability concept — provides contrast for Vigil's scope
