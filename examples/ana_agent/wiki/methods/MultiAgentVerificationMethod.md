# Multi-Agent Verification Method

**Category:** Quality Control Method  
**Domain:** Scientific AI / AERIS  
**Source:** [[sources/Gainaru-2026-NuclearAgents]]

---

## Method Description

**Cross-validation of agent outputs using independent verification agents** that trace citations and validate claims against trusted sources.

---

## Procedure

### Phase 1: Worker Agent Execution
1. Agent performs research/computation task
2. Generates outputs with citations
3. Claims reference source documents/databases

### Phase 2: Verification Agent Review
1. Extract all claims and citations from worker output
2. Trace each citation to source
3. Validate quantitative values against references
4. Flag unsupported or incorrect claims
5. Generate verification report

### Phase 3: Adjudication
- **Pass:** All claims validated → accept output
- **Revise:** Some claims flagged → worker agent iterates
- **Reject:** Major errors → restart or escalate

---

## Benefits

1. **Error detection:** Catches hallucinations and computational mistakes
2. **Trust:** Enables autonomous workflows (outputs verified before use)
3. **Traceability:** Every claim traceable to source
4. **Scalability:** Automated vs. manual expert review

---

## AERIS Implementation

**Verification Agent** (component #5):
- Citation tracing
- Database cross-checks
- Multi-agent cross-validation
- Reduces relative grading error vs. human evaluation

---

## Applications

- [[sources/Gainaru-2026-NuclearAgents]] — AERIS nuclear science agents
- [[sources/Lopes-2026-AERIS-Enthalpy]] — Validate reproduced DFT studies

---

## Related Methods

- [[CorrectnessVerification]] — Concept
- [[MultiAgentSystems]] — Architecture
- [[AgenticWorkflows]] — Context

---

**Status:** Quality control methodology — bridges agent autonomy with scientific rigor
