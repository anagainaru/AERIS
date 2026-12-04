# Finding: MCP Enables Orchestration

**Source:** Cross-paper pattern from [[sources/Xu-2026-Vigil]], [[sources/Lopes-2026-AERIS-Enthalpy]]  
**Category:** Infrastructure Pattern

---

## Finding

**Model Context Protocol (MCP) emerges as standard interface** for exposing scientific tools to agents, enabling dynamic workflow orchestration across domains.

---

## Evidence

**Two independent implementations:**

1. **ParaView-MCP** ([[sources/Xu-2026-Vigil]]):
   - Visualization control (20+ tools)
   - Agent-driven investigation
   - Simulation monitoring domain

2. **AERIS Enthalpy MCP** ([[sources/Lopes-2026-AERIS-Enthalpy]]):
   - Thermochemistry prediction
   - Database query wrapper
   - Nuclear science domain

**Shared pattern:**
- Domain tool → MCP server → Agent orchestration
- Agents compose tools dynamically (not rigid scripts)
- Same protocol across completely different domains

---

## Implication

**[[ServiceOrientedScientificComputing]] is accelerating:**
- Scientific tools becoming services
- Agents as orchestrators
- MCP as lingua franca for agent-tool integration

**Future:** More scientific software will expose MCP interfaces, enabling agent ecosystems.

---

## Related Findings

- [[FindingDualModelComplementarity]] — MCP enables foundation model + domain model coupling
- [[FindingAgentsReproduceDFT]] — MCP enables autonomous workflows

---

**Status:** Cross-paper architectural pattern — MCP is infrastructure convergence point
