# Finding: SciVis Reasoning Gap

**Source:** [[sources/Xu-2026-Vigil]]  
**Category:** VLM Capability Limitation

---

## Finding

**Vision-language models uniformly struggle with multi-step causal reasoning** over scientific visualizations, despite recognizing visual elements.

---

## Evidence

**VLM Figure Understanding Benchmark:**
- Dataset: 683 figures, 3,947 QA pairs from 114 papers
- 9 question categories, 10 scientific domains
- Models tested: Gemma4-31B, Qwen3.5-35B-A3B, Gemini 3.1 Flash Lite

**Results (L4 category - multi-step causal reasoning):**
- Gemma4-31B: **0%** accuracy
- Qwen3.5-35B-A3B: **0%** accuracy  
- Gemini 3.1 Flash Lite: **21%** accuracy

**L1-L3 categories** (recognition, description, comparison): Much higher accuracy (40-80%)

---

## Implication

VLMs can **recognize** scientific visuals but cannot **reason causally** over them without guidance.

**Design consequence for Vigil:**
- Don't ask agent to "scan and discover" anomalies
- Instead: Triggers flag conditions, agent **confirms or dismisses**
- Agent investigates **specific hypotheses**, not open-ended exploration

---

## Cross-Paper Connection

Relates to [[sources/Gainaru-2026-NuclearAgents]] finding that **knowledge vaults + skills** improve agent reliability — structured guidance compensates for reasoning gaps.

---

**Status:** Motivates Vigil's trigger-first architecture
