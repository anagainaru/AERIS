# Finding: ParaView MCP Capability

**Source:** [[sources/Xu-2026-Vigil]]  
**Category:** Agent Tool Use Effectiveness

---

## Finding

**Agents with ParaView-MCP tool access successfully investigate 90% of synthetic anomalies** through iterative visualization control.

---

## Evidence

**Synthetic Volume Benchmark:**
- 30 synthetic 64³ VTK volumes
- Planted anomalies: hotspots, cavities, blobs
- Agent: Claude Sonnet 4.6
- Tool budget: 20-turn cap

**Results:**
- **27/30 cases solved (90% success)**
- **7.8 average tool calls per case**
- Convergence pattern: Quick on accessible targets, exploratory when uncertain

---

## Tool Use Pattern

**Successful workflow:**
1. Initial overview rendering
2. Hypothesis formation
3. Targeted slicing/isosurface adjustment
4. Region queries for quantitative values
5. Confirmation or revision

**Failed cases (3/30):**
- Anomalies too subtle at rendering resolution
- Required domain knowledge agent lacked

---

## Implication

**Agent-driven visualization is viable** for iterative data investigation when tools enable parameter control.

**Key enabler:** [[ModelContextProtocol]] provides standardized tool interface.

---

**Status:** Demonstrates agent tool-use capability for scientific visualization
