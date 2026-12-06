# Autonomous Agent Reproduction

**Category:** AI Capability  
**Domain:** Scientific AI / Computational Science

---

## Definition

**Agents autonomously reproducing published computational studies** without human intervention. Agent reads paper, extracts methods, executes workflow, validates results against literature.

---

## AERIS Demonstration

**Formation enthalpy reproduction** ([[sources/Lopes-2026-AERIS-Enthalpy]]):
1. Agent reads published DFT paper
2. Extracts material structures from databases
3. Queries AERIS Enthalpy MCP for predictions
4. Compares results to published values
5. Validates agreement

**Result:** Agents successfully reproduce published studies autonomously.

---

## Significance

**Scientific reproducibility:**
- Automates validation of literature claims
- Enables large-scale reproduction studies
- Tests computational methods at scale

**Research acceleration:**
- Agents extend published work to new materials
- Autonomous exploration of parameter spaces

---

## Papers Using This

- [[sources/Lopes-2026-AERIS-Enthalpy]] — **Primary demonstration:** Agents reproduce DFT studies
- [[sources/Gainaru-2026-NuclearAgents]] — AERIS framework enables reproduction

---

## Related Concepts

- [[AgenticWorkflows]] — Orchestration capability
- [[CorrectnessVerification]] — Validation step
- [[KnowledgeVaults]] — Source of literature references
- [[DFTFormationEnthalpies]] — Property being reproduced

---

## Technical Requirements

1. **Paper understanding:** Extract methods from text
2. **Data access:** Query databases/repositories
3. **Computation:** Invoke models/tools
4. **Validation:** Compare to published results
5. **Reporting:** Document agreement/discrepancies

---

**Status:** Demonstrated capability — path toward autonomous computational science
