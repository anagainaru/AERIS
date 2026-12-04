# Multimodal LLM Agents

## Definition

**Multimodal LLM agents** are vision-language models (VLMs) augmented with tool-calling capabilities, enabling them to perceive images/visualizations, reason over them, and take actions via function calls.

In scientific contexts, they inspect visualizations, query metadata, and issue structured judgments ([[sources/Xu-2026-Vigil]]).

## Capabilities in Scientific Monitoring

**What they can do:**
- Ingest visualizations (~1,500 tokens/image)
- Recognize patterns in scientific figures (heatmaps, isosurfaces, vector fields)
- Confirm flagged conditions visually
- Filter false positives (distinguish transient oscillations from true failures)
- Classify anomalies semantically ("checkerboard instability," "regime transition")
- Provide contextual interpretation (severity, affected region, trajectory)

**What they struggle with:**
- Multi-step causal reasoning over figures (0-21% accuracy on L4 questions, [[sources/Xu-2026-Vigil]]))
- Scanning complex fields for subtle anomalies (27.5% spatial reasoning)
- Chart reading under uncertainty (47.1% GPT-4o vs. 80.5% humans)

## Role in Vigil

Agents operate as **confirmers, not discoverers**:

1. **Deterministic triggers** flag potential anomalies
2. **Agent investigates** via [[ParaViewMCP]] tool calls
3. **Agent emits verdict:** confirmed/dismissed/inconclusive

**Three-phase workflow:**
1. **Observe** — summarize initial renderings before tool calls
2. **Investigate** — probe data (camera rotation, slices, isosurfaces, data queries)
3. **Confirm/Dismiss** — structured JSON verdict with reasoning

## Tool-Calling Architecture

Agents connect to ParaView via [[ModelContextProtocol]] (MCP), exposing ~20 visualization tool categories:

**Spatial context:**
- Camera rotation, zoom, viewpoint changes
- Slice planes at arbitrary positions

**Feature isolation:**
- Isosurfaces at specified thresholds
- Field coloring (map scalar to colormap)
- Line plots, region queries

**Quantitative checks:**
- Array inspection (read raw data values)
- Data-range queries (min/max/mean)
- Metadata queries (timestep, grid dimensions)

**Visual capture:**
- Screenshots returned as base64-encoded images
- Multi-view comparisons

**Vigil extensions to ParaView-MCP:**
- `get_streaming_status`, `pause_streaming`, `resume_streaming`, `advance_step`
- Allows agent to hold a triggered timestep for multi-turn inspection

## Model Comparison (Vigil Evaluation)

| Model | Type | Performance Context |
|-------|------|---------------------|
| **Claude Haiku 4.5** | Commercial (Anthropic) | Primary agent in Vigil |
| **Claude Sonnet 4.6** | Commercial (Anthropic) | MCP capability benchmark (27/30 hit rate) |
| **GPT-4o** | Commercial (OpenAI) | Supported backend |
| **Gemini 3.1 Flash Lite** | Commercial (Google) | VLM figure benchmark (56.1% overall) |
| **Gemma4-31B** | Open weights (dense) | VLM benchmark (44.1%) |
| **Qwen3.5-35B-A3B** | Open weights (MoE) | VLM benchmark (44.0%) |

**Key finding:** Uniform collapse on causal reasoning (L4 category: 0% / 0% / 21%) across dense, MoE, and commercial models → justifies "confirm, not discover" design ([[sources/Xu-2026-Vigil]]) [1]

## False-Positive Filtering

**Example from Gray-Scott:**  
Trigger fires on variance shift (statistical measure detecting regime changes). Agent examines visuals, recognizes spot pattern formation, confirms it's a **feature, not failure**, and dismisses the alert with reasoning: "This is an expected phase transition in the F/k diagram."

**Example from deliberately misconfigured trigger:**  
Trigger set too sensitive, fires on healthy LBM run. Agent views smooth velocity field, checks vorticity variance (within normal bounds), dismisses as false positive.

## Limitations & Constraints

1. **Cannot ingest raw data** — scientific fields exceed context windows by orders of magnitude
2. **Per-inference cost** — seconds of latency, metered API fees → cannot invoke at every timestep
3. **Spatial reasoning ceiling** — VLM benchmarks show 27.5% accuracy on spatial tasks
4. **Causal reasoning gap** — L4 questions 0-21% → cannot replace domain expertise entirely

**Design response:** [[TriggerGatedInference]] — invoke only when deterministic triggers fire

## Related Concepts

- [[VisualizationAsAgentInterface]] — why agents can understand data through rendering
- [[TriggerRenderReason]] — the architecture agents operate within
- [[ParaViewMCP]] — the tool-calling interface
- [[DarkWaste]] — the problem agents help detect

## Related Methods

- [[AgentDrivenVisualization]] — how agents control ParaView
- [[StructuredVerdictGeneration]] — agent output format
- [[TriggerGatedInference]] — when to invoke agents

## Papers

- [[sources/Xu-2026-Vigil]] — demonstrates multimodal agents for scientific simulation monitoring
- SciVisAgentBench (Ai et al., cited in Vigil) — 108 expert-authored visualization agent cases
- ParaView-MCP (LLNL, cited in Vigil) — MCP interface enabling agentic ParaView control

---

**Why it matters:** Multimodal LLM agents bridge the gap between hardware monitoring (no physics understanding) and domain expertise (doesn't scale). They provide physics-semantic interpretation at production scale, if architecturally constrained to confirmation rather than discovery.
