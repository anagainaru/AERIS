# Service-Oriented Scientific Computing

**Category:** Architecture Pattern  
**Domain:** Scientific Infrastructure

---

## Definition

**Exposing scientific computational resources as network services** with standardized interfaces. Tools, models, databases, and simulations become queryable endpoints rather than standalone executables.

---

## MCP Pattern

**Model Context Protocol** ([[sources/Xu-2026-Vigil]], [[sources/Lopes-2026-AERIS-Enthalpy]]) embodies this:
- ParaView → visualization service
- AERIS Enthalpy → thermochemistry service
- Databases → query services

**Benefit:** Agents compose services dynamically, not via rigid workflows.

---

## Characteristics

1. **Interface standardization:** Common protocol (e.g., MCP, REST API)
2. **Location transparency:** Service can run anywhere (local, remote, cloud)
3. **Dynamic composition:** Agents assemble workflows on-demand
4. **Reusable components:** Services shared across projects

---

## Papers Using This

- [[sources/Xu-2026-Vigil]] — ParaView as service via MCP
- [[sources/Lopes-2026-AERIS-Enthalpy]] — Thermochemistry model as service
- Implicit in [[sources/Gainaru-2026-NuclearAgents]] AERIS architecture

---

## Related Concepts

- [[ModelContextProtocol]] — Agent-service protocol
- [[MCPServerDeployment]] — Infrastructure pattern
- [[AgenticWorkflows]] — Agents orchestrate services

---

## Evolution

**Traditional:** Monolithic simulation codes  
**SOA:** Modular services composed via agents

**Trend:** Scientific computing → microservices architecture

---

**Status:** Architectural shift — MCP accelerates adoption for agentic workflows
