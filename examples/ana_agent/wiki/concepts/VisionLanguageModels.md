# Vision-Language Models (VLMs)

**Category:** AI Model Class  
**Domain:** Multimodal Machine Learning

---

## Definition

Multimodal large language models capable of processing both text and images. Can reason over visual inputs, describe images, answer questions about visual content.

---

## Capabilities

1. **Visual recognition:** Identify objects, patterns, structures
2. **Spatial reasoning:** Understand layout, relationships
3. **Text-image grounding:** Connect text descriptions to visual elements
4. **Multi-turn reasoning:** Iteratively refine understanding

---

## Examples (from papers)

**Proprietary:**
- Claude Opus 5, Sonnet 4.5, Haiku 4.5 (Anthropic)
- GPT-4o, GPT-4o-mini (OpenAI)
- Gemini 3.1 Flash Lite (Google)

**Open weights:**
- Gemma4-31B
- Qwen3.5-35B-A3B

---

## SciVis Reasoning Gap

**Vigil benchmark finding** ([[sources/Xu-2026-Vigil]]):
- VLMs can **recognize** scientific visualizations
- VLMs struggle with **multi-step causal reasoning** over them
- L4 category (causal reasoning): 0% / 0% / 21% across models

**Implication:** Agents work better confirming flagged conditions than free-form discovery.

---

## Papers Using This

- [[sources/Xu-2026-Vigil]] — Multimodal LLM agents for simulation monitoring
- [[sources/Gainaru-2026-NuclearAgents]] — Foundation model evaluation

---

## Related Concepts

- [[MultimodalLLMAgents]] — Agents built on VLMs
- [[VisualizationAsAgentInterface]] — VLMs reasoning over rendered views
- [[FoundationModelInterchangeability]] — VLMs as replaceable reasoning core

---

**Status:** Core AI technology — enables visual reasoning for scientific agents
