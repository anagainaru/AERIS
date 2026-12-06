# Retrieval-Augmented Generation (RAG)

**Category:** AI Architecture Pattern  
**Domain:** Foundation Models / Information Retrieval

---

## Definition

**Pattern where foundation models query external knowledge bases** during generation, grounding outputs in retrieved documents. Separates parametric knowledge (in weights) from non-parametric knowledge (in corpus).

---

## Architecture

```
User query → Retrieval (search corpus) → Context → LLM generation
```

**Key components:**
1. **Corpus:** Documents, databases, structured knowledge
2. **Retriever:** Search/indexing (vector embeddings, BM25)
3. **Generator:** Foundation model using retrieved context

---

## Advantages

1. **Up-to-date:** Update corpus without retraining model
2. **Verifiable:** Citations to source documents
3. **Specialized:** Domain knowledge in corpus, not weights
4. **Scalable:** Add knowledge by adding documents

---

## Knowledge Vaults Connection

**Knowledge vaults** ([[sources/Gainaru-2026-NuclearAgents]]) are **structured RAG**:
- Curated domain repositories (not just indexed docs)
- Validated and maintained (not raw web scrapes)
- Agent queries vault for factual grounding

---

## Papers Using This

- [[sources/Gainaru-2026-NuclearAgents]] — Knowledge vaults embody RAG pattern
- Implicit in [[sources/Lopes-2026-AERIS-Enthalpy]] — agents query databases

---

## Related Concepts

- [[KnowledgeVaults]] — Structured implementation of RAG
- [[FoundationModelInterchangeability]] — RAG separates model from knowledge
- [[CorrectnessVerification]] — RAG enables citation tracing

---

**Status:** Foundation model architecture pattern — underlies knowledge vault design
