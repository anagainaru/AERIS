# ParaView MCP

**Category:** Interface / Tool Integration  
**Domain:** Scientific Visualization + AI Agents

---

## Definition

Model Context Protocol (MCP) server that exposes ParaView visualization capabilities to LLM agents through a standardized tool interface. Enables agents to programmatically control visualization pipelines, camera positioning, filters, and data queries.

---

## Core Capabilities

**Tool Categories** (20+ tools):
- **Camera control:** Set viewpoint, zoom, rotation
- **Slicing:** Create data planes at specified coordinates
- **Isosurfaces:** Extract surfaces at threshold values
- **Volume rendering:** Transparency, transfer functions
- **Queries:** Point probes, region statistics
- **Streaming control:** Pause, resume, advance timestep

---

## Papers Using This

- [[sources/Xu-2026-Vigil]] — Agent-controlled visualization for simulation monitoring
- [[sources/Lopes-2026-AERIS-Enthalpy]] — MCP pattern for thermochemistry model access

---

## Related Concepts

- [[ModelContextProtocol]] — Standardized agent-tool protocol
- [[VisualizationAsAgentInterface]] — Agents reasoning over rendered views
- [[AgentDrivenVisualization]] — LLM-controlled vis parameter exploration

---

## Technical Details

**Transport:** stdio-based FastMCP 3.0  
**Visualization Engine:** ParaView 5.13.3 (OSMesa headless)  
**Deployment:** pvserver process exposes tools, agent invokes via MCP client

---

## Cross-Paper Insights

ParaView-MCP demonstrates the broader pattern of **domain tools as MCP servers**. The same architecture appears in:
- AERIS Enthalpy (thermochemistry calculations)
- Vigil (visualization control)

This suggests MCP is becoming a standard interface layer between foundation models and scientific computing tools.

---

**Status:** Extracted from Vigil paper — represents HPC-to-agent interface pattern
