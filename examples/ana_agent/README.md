# Ana Agent — Personal Research Knowledge Assistant

A Claude Code agent that transforms your personal research papers into an interconnected knowledge graph.

## Overview

Ana Agent builds a living, queryable knowledge base from your research papers. Drop a PDF in `papers/raw/`, and the agent extracts concepts, methods, and findings while linking them to your existing knowledge graph.

## Features

- **Automated Paper Ingestion**: Systematic extraction of key information
- **Knowledge Graph Construction**: Bidirectionally linked concepts, methods, and findings
- **Citation Tracking**: Full provenance from claims back to source papers
- **Cross-Paper Synthesis**: Discover connections across your research corpus
- **Queryable Wiki**: Ask questions and get answers grounded in your papers

## Quick Start

### Setup

```bash
# Navigate to ana_agent directory
cd ana_agent

# Launch Claude Code
claude
```

### Ingest Your First Paper

1. Place a research paper (PDF) in `papers/raw/`:
   ```bash
   cp ~/Downloads/my-paper.pdf papers/raw/
   ```

2. Tell Claude to ingest it:
   ```
   Please ingest the new paper in papers/raw/
   ```

3. The agent will:
   - Deep-read the paper systematically
   - Create `wiki/sources/my-paper.md` with structured notes
   - **Create node files** for ALL concepts/methods/findings (not just wikilinks)
   - Extract concepts → `wiki/concepts/<ConceptName>.md`
   - Extract methods → `wiki/methods/<MethodName>.md`
   - Extract findings → `wiki/findings/<FindingTopic>.md`
   - Build citation map → `papers/citemaps/my-paper.tsv`
   - Verify all wikilinks resolve (no broken links)
   - Update knowledge graph indices

4. Verification:
   ```bash
   # Check that all links work
   ./scripts/verify_wikilinks.sh
   
   # Should show: ✅ All wikilinks verified — no broken links!
   ```

### Query Your Knowledge

Once papers are ingested:

```
What papers discuss [concept]?
How does [Method A] compare to [Method B]?
Show me all findings related to [topic]
What connections exist between [Paper 1] and [Paper 2]?
```

## Project Structure

```
ana_agent/
├── papers/
│   ├── raw/              ← DROP PAPERS HERE
│   └── citemaps/         Citation tracking per paper
│
├── wiki/                 Your knowledge graph
│   ├── index.md          Master catalog (read first)
│   ├── hot.md            Recent updates cache
│   ├── sources/          Per-paper deep-read notes
│   ├── concepts/         Concept nodes (linked)
│   ├── methods/          Methodology nodes (linked)
│   └── findings/         Key findings (linked)
│
├── data/                 Structured extracts
├── reports/              Generated analyses
└── sessions/             Work tracking
```

## How It Works

### The Ingestion Pipeline

```
papers/raw/paper.pdf
   ↓
   Deep-Read (systematic extraction)
   ↓
   wiki/sources/paper.md (structured notes)
   ↓
   Extract & Link
   ├─ Concepts → wiki/concepts/
   ├─ Methods → wiki/methods/
   └─ Findings → wiki/findings/
   ↓
   Update graph indices
```

### The Knowledge Graph

Nodes are connected via **wikilinks** (`[[Node Name]]`):

- Papers link to concepts they define/use
- Concepts link to related concepts
- Methods link to papers that use them
- Findings link to supporting concepts and methods

**Example:**

```
[[Transformer Architecture]]
  ├─ defined in [[Vaswani-2017]]
  ├─ related to [[Attention Mechanism]]
  ├─ used by [[BERT]], [[GPT]]
  └─ enables [[Parallel Processing]]
```

### Citation Provenance

Every claim traces back to its source:

```markdown
Transformers achieve 28.4 BLEU on WMT14 ([[Vaswani-2017]]) [5]
                                            ↑              ↑
                                        wiki page     citation #
```

Citation maps (`papers/citemaps/<paper>.tsv`) link `[5]` to the exact location in the paper.

## Workflow Examples

### Ingesting Multiple Papers

```
# Place papers in raw/
papers/raw/
├── Vaswani-2017.pdf
├── Devlin-2018.pdf
└── Brown-2020.pdf

# Ingest them
Please ingest all papers in papers/raw/
```

The agent processes each systematically, building cross-references as it goes.

### Finding Connections

```
What connections exist between Transformers and BERT?
```

The agent traverses the graph:
```
[[Transformer Architecture]] ([[Vaswani-2017]])
  → used by [[BERT]] ([[Devlin-2018]])
  → both use [[Attention Mechanism]]
  → BERT adds [[Bidirectional Training]]
```

### Concept Evolution Tracking

```
How has the definition of [concept] evolved across papers?
```

The agent compares definitions from multiple sources, showing how understanding has developed.

## Best Practices

1. **One paper at a time initially**: Let the agent build context before batch ingestion
2. **Review wiki/hot.md**: Check recent extractions for accuracy
3. **Refine connections**: Guide the agent to strengthen weak links
4. **Ask synthesis questions**: "What patterns emerge across these 5 papers?"
5. **Maintain TODO.md**: Track papers queued for ingestion

## Knowledge Graph Growth

As you add papers, the graph becomes richer:

- **10 papers**: Basic concept clusters
- **25 papers**: Clear methodological themes
- **50+ papers**: Deep interconnections, emergent patterns

The more papers ingested, the more powerful the cross-referencing becomes.

## Technical Details

- **Agent Framework**: Claude Code with custom skills
- **Storage**: Markdown files with wikilink graph structure
- **Citation System**: Dual-reference (wiki page + source location)
- **Skills**: `deep-read-template` for systematic paper processing

## Contributing

To extend Ana Agent:

1. Add custom skills in `.claude/skills/`
2. Configure automation hooks in `.claude/settings.json`
3. Extend wiki schema in `wiki/`

## Maintenance

Periodically:
- Review and consolidate concept nodes (merge duplicates)
- Strengthen weak connections (add missing links)
- Validate citation maps (ensure accuracy)
- Archive completed sessions

## Support

Ana Agent uses standard Claude Code features. For help:
- In-session: type `/help`
- Documentation: https://github.com/anthropics/claude-code

---

**Ready to start?** Drop a PDF in `papers/raw/` and begin building your knowledge graph.
