# Accelerated Fuel Qualification

**Category:** Application Goal  
**Domain:** Nuclear Energy + AI

---

## Definition

**Using AI agents and ML models to accelerate nuclear fuel qualification** by automating property screening, predicting thermochemistry, and validating candidates computationally before expensive physical testing.

---

## AERIS Approach

**Agentic automation:**
1. Agents query materials databases
2. Extract candidate structures
3. Compute formation enthalpies (via AERIS Enthalpy MCP)
4. Validate phase stability
5. Screen out unstable candidates

**Result:** Narrow candidate pool before irradiation testing.

---

## Traditional vs. AI-Accelerated

| **Traditional** | **AI-Accelerated** |
|-----------------|-------------------|
| Decades per fuel | Months for screening |
| Manual expert work | Autonomous agents |
| Sequential testing | Parallel screening |
| Expensive physical tests | Cheap computational pre-screening |

---

## Papers Using This

- [[sources/Lopes-2026-AERIS-Enthalpy]] — **Primary paper:** Agents reproduce DFT studies autonomously
- [[sources/Gainaru-2026-NuclearAgents]] — AERIS framework for nuclear science agents

---

## Related Concepts

- [[NuclearFuelQualification]] — Application domain
- [[DFTFormationEnthalpies]] — Key computed property
- [[AutonomousAgentReproduction]] — Agents reproduce published studies
- [[AgenticWorkflows]] — Orchestration pattern

---

## Technical Components

**AERIS Enthalpy stack:**
- MCP server exposing ML thermochemistry model
- Knowledge vault (materials databases)
- Verification agent (validate against literature)
- Skill library (DFT workflow procedures)

---

**Status:** Flagship AERIS application — demonstrates agentic AI for nuclear science
