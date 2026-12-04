# MCP Server Deployment

**Category:** Infrastructure Pattern  
**Domain:** Agent-Tool Integration

---

## Definition

**Deployment pattern for exposing domain tools to agents via Model Context Protocol servers.** Wraps computational resources (models, databases, visualization) as MCP endpoints.

---

## Deployment Examples from Papers

**ParaView-MCP** ([[sources/Xu-2026-Vigil]]):
- ParaView pvserver process
- FastMCP stdio transport
- 20+ visualization tools exposed

**AERIS Enthalpy MCP** ([[sources/Lopes-2026-AERIS-Enthalpy]]):
- ML thermochemistry model
- Query formation enthalpy predictions
- Database access wrapper

---

## Architecture Pattern

```
Agent (LLM) ←MCP protocol→ MCP Server ←→ Domain Tool
```

**MCP server role:**
- Tool catalog (available operations)
- Request handling (agent invocations)
- Result marshaling (back to agent)

---

## Papers Using This

- [[sources/Xu-2026-Vigil]] — ParaView-MCP deployment
- [[sources/Lopes-2026-AERIS-Enthalpy]] — Thermochemistry MCP server
- Cross-paper pattern in both AERIS and Vigil

---

## Related Concepts

- [[ModelContextProtocol]] — Protocol specification
- [[ParaViewMCP]] — Specific implementation
- [[ServiceOrientedScientificComputing]] — Broader SOA pattern

---

## Deployment Considerations

1. **Transport:** stdio, HTTP, WebSocket
2. **Lifecycle:** Start/stop with agent session
3. **Authentication:** Access control for tools
4. **Scaling:** Single vs. multi-user servers

---

**Status:** Emerging infrastructure pattern — standardizes agent-tool integration
