# Agent-Driven Visualization

**Category:** Interaction Pattern  
**Domain:** Scientific Visualization + AI

---

## Definition

**LLM agents programmatically controlling visualization parameters** via tool calls: camera position, slicing planes, isosurface thresholds, rendering modes. Agent explores data by adjusting view.

---

## Vigil Implementation

**ParaView-MCP tools** ([[sources/Xu-2026-Vigil]]):
- `set_camera(position, focal_point, viewup)`
- `add_slice(normal, origin)`
- `add_isosurface(field, threshold)`
- `query_point(x, y, z)` → field values
- `advance_timestep()`, `pause()`, `resume()`

**Workflow:**
1. Agent views initial rendering
2. Hypothesizes about anomaly location
3. Adjusts visualization (slice, camera, isosurface)
4. Iteratively refines understanding

---

## Advantages Over Fixed Views

**Adaptive exploration:**
- Agent decides where to look (not pre-configured)
- Multi-turn investigation (observe → hypothesize → test)
- Handles unexpected phenomena (agent adjusts strategy)

**Example:** Vigil agent testing synthetic volumes (27/30 success rate via tool use)

---

## Papers Using This

- [[sources/Xu-2026-Vigil]] — **Primary demonstration:** Agent controls ParaView

---

## Related Concepts

- [[VisualizationAsAgentInterface]] — Rendered views as agent input
- [[ParaViewMCP]] — Infrastructure enabling control
- [[MultimodalLLMAgents]] — VLMs interpret renderings
- [[ModelContextProtocol]] — Tool invocation protocol

---

**Status:** Novel interaction pattern — agents actively explore, not passively observe
