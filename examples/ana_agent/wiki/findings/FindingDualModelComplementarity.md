# Finding: Dual Model Complementarity

**Source:** [[sources/Lopes-2026-AERIS-Enthalpy]], [[sources/Gainaru-2026-NuclearAgents]]  
**Category:** AERIS Architecture Validation

---

## Finding

**Foundation LLMs and specialized domain models are complementary**, not substitutes. Combining them (dual architecture) outperforms either alone.

---

## Evidence

**AERIS Enthalpy demonstration:**
- Foundation model: Plans workflows, decomposes tasks, orchestrates
- Domain model (AERIS Enthalpy MCP): Predicts formation enthalpies (quantitative)
- **Agents successfully reproduce published DFT studies** using both

**Failure modes when isolated:**
- **Foundation model alone:** Poor at precise quantitative predictions, makes numerical errors
- **Domain model alone:** No reasoning, can't compose workflows

**Together:** Foundation model decides *when* to query domain model, interprets results in context.

---

## AERIS Framework Evaluation

**Knowledge vaults + skills improve quality 1.2-1.5×** (from [[sources/Gainaru-2026-NuclearAgents]]):
- Tested across 5 foundation models
- Model-agnostic benefits

---

## Implication

**Separation of reasoning from quantitative prediction** is architectural strength:
- Foundation models: Flexible reasoning, compositional planning
- Domain models: Accurate quantitative predictions
- MCP interface: Enables dynamic coupling

---

**Status:** Validates [[DualModelArchitecture]] design principle
