# Mehta et al. 2025 — Command-and-Control for In Situ Workflows

**Citation:** Kshitij Mehta, Eric Suchyta, Frédéric Suter, Ana Gainaru, Norbert Podhorszki, Scott Klasky. "Enabling Command-and-Control in Advanced In Situ Workflows." ICPP Companion '25, September 08-11, 2025, San Diego, CA, USA.

**Source:** `papers/raw/3750720.3757296.pdf`  
**Paper Type:** In situ workflows / HPC systems  
**Date Added:** 2026-12-02

---

## Abstract & Core Problem

**Problem:** Scientific workflows increasingly require **command-and-control** — dynamically directing, coordinating, and regulating workflow components in near real-time. Most workflow management systems (WMS) lack support for automated feedback loops between analysis/visualization and simulation components.

**Solution:** WMS-agnostic command-and-control system that:
- Establishes communication channels between WMS and workflow components
- Defines signals and event handlers for runtime control
- Enables monitor-detect-trigger cycles
- Supports graceful termination, adaptive data reduction, event-triggered analysis

---

## Key Contributions

1. **Functional requirements** for command-and-control in in situ workflows
2. **Client-server architecture** interfacing with WMS and workflow components
3. **API + built-in signals** for monitor-detect-trigger cycles
4. **Three use cases:** graceful termination with checkpoint, dynamic data reduction, event-triggered analysis

---

## Concepts

- [[CommandAndControl]] — dynamically direct, coordinate, regulate system components
- [[InSituWorkflows]] — analyze/visualize data as it's generated (vs. post-hoc)
- [[ComputationalSteering]] — modify experiment parameters at runtime with immediate feedback
- [[MonitorDetectTrigger]] — cycle for reactive control systems
- [[AutomatedFeedbackLoops]] — analysis components interact with simulation components

---

## Connections

**Relates to [[sources/Xu-2026-Vigil]]:**
- Vigil monitors simulations for correctness
- This paper enables *controlling* simulations based on monitoring
- Both address real-time interaction with running simulations
- Shared pattern: monitor → decide → act

**Shared concept:** [[In-SituMonitoring]] (Vigil's trigger phase operates in-situ)

---

**Tags:** #in-situ #command-control #workflows #HPC #autonomous-science

**Status:** ✅ Lightweight extraction — connects to Vigil's monitoring domain
