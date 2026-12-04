# Foundation Model Interchangeability

**Category:** AI Architecture Principle  
**Domain:** Scientific AI / AERIS Framework

---

## Definition

**Design principle where the foundation LLM is a replaceable reasoning core**, not a trained artifact. Domain knowledge resides in vaults/skills, not model weights. Swap models without retraining.

---

## AERIS Design Philosophy

**Separation of concerns:**
- **Foundation model:** General reasoning (planning, decomposition, decisions)
- **Knowledge vault:** Domain facts (persistent, durable)
- **Skill library:** Validated procedures (persistent, durable)

**Result:** Replace foundation model → agent capabilities persist

---

## Demonstrated in Practice

**AERIS evaluation across 5 foundation models:**
1. Claude Opus 5
2. Claude Sonnet 4.5
3. GPT-4o
4. Gemini 3.1
5. (Additional model from paper)

**Finding:** Vaults + skills provide **model-agnostic benefits** (1.2-1.5× quality improvement)

---

## Papers Using This

- [[sources/Gainaru-2026-NuclearAgents]] — **Core design principle** of AERIS
- [[sources/Vigil]] — Vigil also uses multiple VLMs (Haiku, GPT-4o, Gemini)

---

## Related Concepts

- [[KnowledgeVaults]] — Durable domain knowledge
- [[SkillLibrary]] — Durable procedures
- [[VisionLanguageModels]] — Interchangeable foundation models

---

## Advantages

1. **Future-proof:** Upgrade to better models as released
2. **Cost-performance trade-offs:** Choose model per task
3. **Avoid lock-in:** Not dependent on single vendor
4. **Portable:** Agent infrastructure outlives any one model

---

## Contrast with Fine-Tuning

**Fine-tuning:** Bake domain knowledge into weights → locked to model  
**Interchangeability:** Domain knowledge external → swap models freely

---

**Status:** Strategic AERIS architecture decision — enables long-term agent evolution
