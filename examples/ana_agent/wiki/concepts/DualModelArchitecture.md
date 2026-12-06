# Dual Model Architecture

**Category:** System Design Pattern  
**Domain:** AERIS Framework

---

## Definition

**Separation of reasoning model from domain model** in AERIS architecture. Foundation LLM orchestrates, while specialized models (thermochemistry, structure optimization) provide quantitative predictions.

---

## AERIS Components

**Two model types:**

1. **Foundation LLM** (reasoning):
   - Plans workflows
   - Decomposes tasks
   - Invokes tools
   - Interprets results

2. **Domain Models** (quantitative):
   - AERIS Enthalpy (formation enthalpy)
   - Structure optimizers (DFT surrogates)
   - Property predictors (ML models)

---

## Complementarity

**Foundation model:** Flexible, broad, compositional reasoning  
**Domain model:** Specialized, accurate, quantitative predictions

**Together:** Foundation model decides *when* and *how* to query domain models.

---

## Papers Using This

- [[sources/Lopes-2026-AERIS-Enthalpy]] — AERIS Enthalpy as domain model
- [[sources/Gainaru-2026-NuclearAgents]] — AERIS architecture with both model types

---

## Related Concepts

- [[FoundationModelInterchangeability]] — Foundation model is replaceable
- [[ModelContextProtocol]] — Interface between models
- [[AgenticWorkflows]] — Foundation model orchestrates

---

## Why Not Single Model?

**Fine-tuning limitations:**
- Foundation models poor at precise quantitative prediction
- Domain models lack compositional reasoning

**Dual architecture:** Each model type does what it's best at.

---

**Status:** AERIS design principle — separation of reasoning from domain computation
