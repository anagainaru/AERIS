# Visualization as Agent Interface

## Core Insight

**Agents cannot ingest raw scientific data** (too large for context windows), but they **can ingest visualizations** — lossy encodings that discard precision, preserve structure, and present fixed-size inputs regardless of field size ([[sources/Xu-2026-Vigil]]).

**Key addition:** Give the agent **control of the visualization** itself, letting it re-encode the same data through slices, isosurfaces, viewpoints until questions become decidable.

## Why Raw Data Doesn't Work

A single output field from a production simulation exceeds any context window by orders of magnitude:

- **Context window:** ~200K tokens (Claude 3.5 Sonnet, ~2026)
- **Scientific field:** 1024³ grid × 8 bytes/cell = 8 GB ≫ context limit
- **Grid growth outpaces context growth:** Gap widens, doesn't close

**Therefore:** No LLM will ever ingest raw scientific arrays directly.

## Visualizations as Lossy Encodings

**What scientists already use:**  
Render fields as images (heatmaps, isosurfaces, vector glyphs) → ~1,500 tokens/image

**Properties:**
- **Discard precision** — floating-point values → RGB pixels
- **Preserve structure** — spatial patterns, gradients, features remain visible
- **Fixed size** — 1024² image is 1,500 tokens whether from 128³ or 1024³ grid

**Limitation of static rendering:**  
A fixed visualization answers only the question it was made for. "Show me the full volume" tells you nothing about the boundary layer.

## Agent-Controlled Re-Encoding

**Solution:** Let the agent **drive the visualization** via tool calls:

**Spatial exploration:**
- Rotate camera to different viewpoints
- Slice at arbitrary planes (XY, YZ, XZ, oblique)
- Zoom into regions of interest

**Feature isolation:**
- Adjust isosurface thresholds (Q-criterion > 0 → vortex cores)
- Change colormaps (highlight low/high values)
- Apply filters (gradients, magnitudes)

**Quantitative probes:**
- Query data ranges (min/max/mean)
- Inspect specific array values
- Read metadata (timestep, grid dimensions)

**Example workflow from Vigil:**
1. Agent sees initial volume render (full field)
2. Notices asymmetry in one region
3. Requests slice through that plane
4. Sees localized spike
5. Queries data range → confirms spike is 10× above baseline
6. Issues verdict: "Confirmed: localized instability in wake region"

The agent **iteratively re-encodes** the same data until it can answer the question.

## Contrast with Static Analysis

| Approach | Fixed Rendering | Agent-Controlled Rendering |
|----------|-----------------|----------------------------|
| **Views** | Pre-determined (e.g., "slice at z=0.5") | Agent selects dynamically |
| **Colormaps** | Fixed at render time | Agent adjusts for feature isolation |
| **Regions** | Full domain or hard-coded ROI | Agent zooms into suspicious areas |
| **Decidability** | Answers only the question it was made for | Iterates until question becomes decidable |

## Control vs. Acuity

**Key distinction from Vigil:**

> "We identify **control of the representation**, rather than raw visual acuity, as the binding constraint on what an agent can understand." ([[sources/Xu-2026-Vigil]]) [1]

Improving VLM spatial reasoning from 27% → 50% helps, but doesn't solve the problem. Giving the agent **tools to re-slice the data** solves it.

## Implementation: ParaView + MCP

Vigil realizes this via [[ParaViewMCP]]:

- ParaView renders fields (volumes, isosurfaces, slices)
- Model Context Protocol exposes ParaView functions as callable tools
- Agent invokes tools: `camera_rotate(azimuth=90)`, `slice(plane='XY', position=0.3)`, `isosurface(field='Q', value=0.1)`
- ParaView returns new screenshots as base64-encoded images
- Agent inspects and decides next action

**~20 tool categories** available (see [[ParaViewMCP]] for full list)

## Generalization

This pattern applies beyond HPC simulation monitoring:

**Experimental data streams:**
- Telescope images → agent requests different wavelength filters
- Particle detector → agent requests projections onto different planes

**Medical imaging:**
- CT scan → agent requests slices at different depths, adjusts windowing

**Climate/weather:**
- Global model → agent zooms to regions, switches variables (temp → pressure → humidity)

Anywhere the **data is too large to ingest** but **can be rendered interactively**.

## Related Concepts

- [[MultimodalLLMAgents]] — the reasoning layer
- [[TriggerRenderReason]] — the architecture using this interface
- [[ParaViewMCP]] — the tool-calling protocol
- [[AgentDrivenVisualization]] — the method implementing this

## Papers

- [[sources/Xu-2026-Vigil]] — demonstrates visualization as agent interface across 4 HPC codes
- ParaView-MCP (LLNL, cited in Vigil) — the tool that enables this

---

**Why it matters:** This insight solves the fundamental "data too big for context" problem in scientific AI. Agents don't need to ingest terabytes of arrays — they need to **interactively probe** those arrays through visualizations they control.
