# Wiki Overview — Ana Agent Knowledge Graph

**Last updated:** 2026-12-02

> Project structure, organization, and how the knowledge graph is layered.

---

## Purpose

This wiki is a **personal research knowledge graph** that grows with each paper you ingest. Rather than re-reading PDFs, you query this structured, interconnected knowledge base that links concepts, methods, and findings across all your papers.

---

## Organization Principles

The knowledge graph uses **four node types** organized by their role:

1. **Sources** (`sources/`): Per-paper deep-read notes with bibliographic info
2. **Concepts** (`concepts/`): Theoretical frameworks, definitions, key ideas
3. **Methods** (`methods/`): Experimental/analytical techniques and approaches
4. **Findings** (`findings/`): Empirical results, conclusions, observations

Nodes are connected via **wikilinks** (`[[Node Name]]`) to form a dense, queryable graph.

---

## Page Layers

The knowledge graph has three conceptual layers:

### Layer 1: Index & Navigation
- `index.md` — Master catalog of all nodes
- `hot.md` — Recent updates cache
- `overview.md` — This file (structure guide)
- `log.md` — Full change history

### Layer 2: Content Nodes
- **Source nodes** (`sources/<paper>.md`) — Deep-read notes for each paper
- **Concept nodes** (`concepts/<Concept>.md`) — Definitions and relationships
- **Method nodes** (`methods/<Method>.md`) — Techniques and applications
- **Finding nodes** (`findings/<Finding>.md`) — Results and evidence

### Layer 3: Cross-References
- Wikilinks connect nodes bidirectionally
- Citations trace back to specific paper locations via `papers/citemaps/`

---

## Naming Conventions

- **Source pages**: `sources/<paper-name>.md` (matches the filename in `papers/raw/`)
- **Concept pages**: `concepts/<ConceptName>.md` (CamelCase, descriptive)
- **Method pages**: `methods/<MethodName>.md` (CamelCase, descriptive)
- **Finding pages**: `findings/<TopicName>.md` (CamelCase, topic-based)

**Examples:**
- `sources/Vaswani-2017.md` (deep-read of Attention is All You Need paper)
- `concepts/TransformerArchitecture.md` (the transformer concept)
- `methods/AttentionMechanism.md` (the attention method)
- `findings/NMTPerformance.md` (neural machine translation results)

---

## Cross-Referencing

The power of the knowledge graph comes from dense cross-referencing:

### Forward Links (what this node uses)
Every node links to:
- **Source papers** that defined or used it: `([[sources/Paper-2017]])`
- **Related concepts**: `[[Related Concept]]`
- **Applied methods**: `[[Method Name]]`
- **Supporting findings**: `[[Finding Topic]]`

### Backward Links (what uses this node)
Maintained manually or via backlink queries:
- "This concept is used by [[Paper A]], [[Paper B]]"
- "This method appears in [[Finding X]], [[Finding Y]]"

### Citation Links
Factual claims link to:
- Wiki page: `([[sources/Paper]])`
- Citation number: `[5]` (mapped in `papers/citemaps/<paper>.tsv`)

**Full citation example:**
```markdown
Transformers achieve 28.4 BLEU ([[sources/Vaswani-2017]]) [5]
```

---

## Update Policy

### When ingesting a new paper:
1. Create `sources/<paper>.md` with deep-read notes
2. Extract concepts → create or **update** `concepts/<Concept>.md`
3. Extract methods → create or **update** `methods/<Method>.md`
4. Extract findings → create or **update** `findings/<Finding>.md`
5. Create `papers/citemaps/<paper>.tsv` with citation map
6. Update `index.md`, `hot.md`, `log.md`

### When a concept/method/finding already exists:
- **Add** the new paper's perspective to existing node
- **Link** to the new source: `([[sources/new-paper]])`
- **Compare** definitions or approaches if they differ
- **Synthesize** across papers to show evolution or consensus

### When contradictions are found:
- Document both perspectives in the relevant node
- Flag with "⚠️ Conflicting evidence:" section
- Link to both source papers
- Note conditions or context that may explain the difference

---

## Reading Strategy (for Claude)

**Every session:**
1. Read `wiki/hot.md` → recent context
2. Read `wiki/index.md` → find relevant nodes
3. Read `wiki/overview.md` → understand structure (if first time)

**For user queries:**
1. Identify topic → check `index.md` for matching nodes
2. Read all relevant concept/method/finding nodes
3. Follow wikilinks to related nodes
4. Read source papers (`sources/<paper>.md`) for deeper detail
5. Synthesize answer with citations

**For paper ingestion:**
1. Deep-read paper with `/ana_agent:deep-read-template`
2. Extract and create/update nodes
3. Build wikilinks to existing graph
4. Update indices

---

## Coverage Map

**Current Status:**

- **Total papers:** 0 (empty graph)
- **Total concepts:** 0
- **Total methods:** 0
- **Total findings:** 0

**Graph density:** N/A (awaiting first paper)

---

## Special Conventions

### Units and Precision
- Always include units explicitly (e.g., "5.2 mm" not "5.2")
- Preserve precision from source (don't round unless necessary)

### Citation Format
- Primary: `([[wiki-page]])`
- Secondary: `[n]` (citation number)
- Full: `[claim] ([[wiki-page]]) [n]`

### Wikilinks
- Use `[[PageName]]` format (double brackets)
- Match actual filenames (without .md extension)
- Create links liberally to build dense graph
- Prefer CamelCase for multi-word node names

### Node Creation Threshold
- Create a new concept node if mentioned in 2+ papers OR central to 1 paper
- Create a method node if it's a reusable technique (not paper-specific)
- Create a finding node if it synthesizes results across papers OR is a major conclusion

---

## Growth Pattern

The knowledge graph grows organically:

**1-5 papers:** Basic nodes, sparse connections  
**6-15 papers:** Concept clusters emerge, methods solidify  
**16-30 papers:** Dense cross-referencing, patterns visible  
**30+ papers:** Rich graph, emergent insights, strong synthesis capability

---

## Maintenance

Periodically:
- **Consolidate** duplicate concept nodes (merge similar ones)
- **Strengthen** weak links (add missing cross-references)
- **Prune** outdated or irrelevant nodes (if superseded)
- **Validate** citations (check that `[n]` maps correctly)

---

**Status:** ✅ Structure initialized, ready for first paper ingestion.
