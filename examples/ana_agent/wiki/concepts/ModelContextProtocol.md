# Model Context Protocol (MCP)

## Definition

**Model Context Protocol (MCP)** is a standardized interface that allows models, databases, and software tools to be accessed dynamically by AI agents through callable functions (tool-calling).

Rather than hard-coding workflows for each tool combination, MCP enables agents to discover, call, and chain capabilities on demand.

## Core Concept

**Before MCP:** Every new application requires custom integration code  
**With MCP:** Expose capability once as MCP server → any agent can use it

**Analogy:** Like an API, but specifically designed for agentic workflows where LLMs discover and invoke tools autonomously.

## How It Works

1. **MCP Server:** Exposes capabilities (models, databases, tools) as callable functions
2. **MCP Client:** Agent connects to server, discovers available tools
3. **Tool Calling:** Agent invokes tools with parameters, receives structured responses
4. **Chaining:** Agent chains multiple tool calls to accomplish complex tasks

## Implementations Across Papers

### In [[sources/Xu-2026-Vigil]]: ParaView-MCP

**What it exposes:** ParaView visualization capabilities

**Tools provided (~20 categories):**
- Camera control (rotate, zoom, viewpoint)
- Slicing (arbitrary planes)
- Isosurfaces (threshold-based feature isolation)
- Data queries (array inspection, range queries)
- Screenshots (base64-encoded images)
- **Vigil extensions:** streaming control (pause, resume, advance_step)

**Use case:** [[MultimodalLLMAgents]] control visualization iteratively to investigate simulation anomalies

**Architecture:** Agent → MCP → ParaView pvserver → renderings → agent

### In [[sources/Lopes-2026-AERIS-Enthalpy]]: AERIS-MCP

**What it exposes:** ML thermochemistry model + structural databases

**Tools provided (3 RAG tools):**
- Composition discovery (enumerate candidate phases)
- Structural template retrieval (query crystallographic database)
- Enthalpy prediction (dual-model: RF + NN)

**Use case:** Agents autonomously query thermodynamic data to predict phase stability, screen fuel-cladding compatibility

**Architecture:** Agent → MCP → AERIS (ML model + 48,490 DFT database) → predictions → agent

## Why MCP Matters for Scientific Computing

### Problem MCP Solves

**Traditional workflow:**
```
Scientist → writes custom script → calls Tool A
                                 → parses output
                                 → calls Tool B with reformatted data
                                 → manually integrates results
```

**With MCP:**
```
Scientist → gives task to agent
Agent → discovers MCP servers (Tool A, Tool B)
      → calls tools autonomously
      → chains results
      → returns integrated answer
```

### The "Orchestration Problem"

Both Vigil and AERIS solve **orchestration problems** with MCP:

**Vigil's problem:** Connect deterministic triggers → visualization → semantic interpretation  
**Solution:** ParaView-MCP lets agents control rendering on-demand

**AERIS's problem:** Connect atomistic models → mesoscale → engineering-scale simulations  
**Solution:** AERIS-MCP exposes ML thermochemistry as queryable service

**General pattern:** When you have isolated tools that need dynamic integration, expose them as MCP servers

## Comparison to Other Approaches

| Approach | Workflow Defined | Reusability | Agent Control |
|----------|-----------------|-------------|---------------|
| **Hard-coded scripts** | At write time | Low (per-application) | None |
| **Traditional APIs** | At write time | Medium (requires coding) | Limited |
| **MCP servers** | At runtime | High (any agent) | Full (tool discovery + calling) |

**MCP's advantage:** Agent decides *when* and *how* to use tools based on the task, not pre-scripted workflows.

## MCP in Practice

### Tool Discovery

Agent connects to MCP server → receives tool manifest:
```json
{
  "tools": [
    {
      "name": "predict_enthalpy",
      "description": "Predict formation enthalpy for a composition",
      "parameters": {
        "composition": "string (e.g., 'U3Si2')",
        "structure": "optional crystal structure"
      }
    },
    ...
  ]
}
```

Agent reads descriptions → decides which to call

### Tool Calling

Agent invokes tool with parameters:
```json
{
  "tool": "predict_enthalpy",
  "params": {
    "composition": "U3Si2",
    "structure": "P4/mbm"
  }
}
```

MCP server executes → returns result:
```json
{
  "enthalpy": -0.52,
  "unit": "eV/atom",
  "model": "RF"
}
```

Agent receives result → decides next action

### Chaining Example (from AERIS)

**Task:** "What's the most stable U-Si phase?"

**Agent workflow:**
1. Calls `enumerate_compositions("U-Si")` → gets 45 candidates
2. For each candidate:
   - Calls `get_structures("U3Si2")` → gets 50 crystal structures
   - Calls `predict_enthalpy("U3Si2", structure)` → gets ΔHf
3. Finds minimum energy per composition
4. Constructs convex hull
5. Reports stable phases

**Key:** Agent determined this workflow from task + tool descriptions. No hard-coded script.

## Architecture Pattern: Service-Oriented Scientific Computing

MCP enables a broader pattern ([[ServiceOrientedScientificComputing]]):

**Traditional monolith:**
```
Application
├─ Hardcoded model A
├─ Hardcoded model B
└─ Hardcoded integration logic
```

**MCP-based ecosystem:**
```
Agent Orchestrator
├─ MCP Server A (thermochemistry)
├─ MCP Server B (visualization)
├─ MCP Server C (data retrieval)
└─ Agent decides integration strategy
```

**Benefits:**
- Models developed independently
- Single model serves multiple use cases
- Agents discover and compose capabilities
- No per-application integration code

## Limitations & Challenges

**Current limitations:**
- Agent reasoning quality bounds what's achievable (VLMs still struggle with spatial reasoning)
- Tool discovery requires good descriptions
- Error handling when tool calls fail
- Agents can invoke tools inefficiently (too many calls, wrong sequence)

**Design decisions:**
- When to invoke agent (expensive) vs. deterministic code (cheap)
- Security: what tools to expose, what agents can access
- Versioning: MCP servers evolve, agents must handle changes

## Related Concepts

- [[MultimodalLLMAgents]] — the reasoning layer that uses MCP
- [[TriggerRenderReason]] — Vigil's architecture using ParaView-MCP
- [[AgenticWorkflows]] — autonomous agent orchestration patterns
- [[VisualizationAsAgentInterface]] — specific to ParaView-MCP use case
- [[ServiceOrientedScientificComputing]] — broader architectural pattern

## Papers Using MCP

- [[sources/Xu-2026-Vigil]] — ParaView-MCP for visualization control
- [[sources/Lopes-2026-AERIS-Enthalpy]] — AERIS-MCP for thermochemistry
- ParaView-MCP (LLNL, cited in both) — original ParaView MCP implementation

## Future Directions

**Multi-MCP orchestration:**
Can an agent coordinate across multiple MCP servers? E.g., query AERIS for thermodynamics AND Vigil's monitoring for simulation state?

**MCP standards:**
Will MCP become a standard protocol like HTTP? Or fragment into variants?

**Domain-specific MCP servers:**
Every scientific code/model/database as an MCP server → agents orchestrate entire workflows

---

**Why it matters:** MCP is emerging as the standard interface for agentic scientific computing. Any capability exposed as an MCP server becomes instantly usable by any agent, eliminating integration coding bottlenecks.
