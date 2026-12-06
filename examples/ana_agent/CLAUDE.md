# CLAUDE.md — Ana Agent

This file provides guidance to Claude Code when working in `ana_agent/`.

---

## Identity & Domain

**Ana Agent** — Personal Research Knowledge Assistant

This agent manages and builds a knowledge graph from personal research papers related to data management, AI and agentic frameworks.
Core capabilities:

- **Paper Ingestion:** Process research papers into structured knowledge
- **Knowledge Graph Construction:** Build interconnected concepts from paper content
- **Cross-Reference Analysis:** Link concepts, methods, and findings across papers
- **Citation Tracking:** Maintain provenance of all extracted knowledge
- **Domain Synthesis:** Compile insights across multiple papers

---

## Project Overview

Ana Agent is a personal research assistant that transforms individual research papers into an interconnected knowledge graph. The agent reads papers placed in `papers/raw/`, extracts key concepts, methods, findings, and relationships, then builds a structured wiki that links these elements across all ingested papers.

The knowledge graph grows with each paper, creating a queryable, interconnected knowledge base that reveals patterns, connections, and insights across your personal research corpus.

---

## Repository Structure

```
ana_agent/
├── CLAUDE.md              # This file — agent instructions
├── README.md              # Project overview for humans
│
├── .claude/               # Claude-specific configuration
│   ├── settings.json      # Hooks, permissions, configuration
│   ├── skills/            # Custom capabilities (deep-read-template)
│   └── memory/            # Persistent context
│
├── wiki/                  # THE KNOWLEDGE BASE
│   ├── index.md           # Master catalog — read FIRST every query
│   ├── overview.md        # Project structure and layers
│   ├── concepts/          # Concept nodes extracted from papers
│   ├── methods/           # Methodology nodes
│   ├── findings/          # Key findings and results
│   ├── sources/           # Per-paper deep-reads
│   └── log.md             # Change log
│
├── papers/                # Paper management
│   ├── raw/               # **DROP PAPERS HERE** — inbox for new papers
│   └── README.md          # Citation framework documentation
│
├── data/                  # Structured data extracts
├── scripts/               # Automation utilities
├── reports/               # Generated analysis outputs
└── sessions/              # Session tracking
    └── TODO.md            # Current work items
```

**Key directory roles:**
- `papers/raw/` — **Inbox for new papers** — place PDFs/documents here for ingestion
- `wiki/` — Living knowledge graph built from all papers
- `wiki/sources/` — Deep-read notes for each paper
- `wiki/concepts/` — Concept nodes that link across papers
- `wiki/methods/` — Methodological approaches extracted from papers
- `wiki/findings/` — Key results and conclusions

---

## Paper Ingestion Pipeline

**Every paper added to `papers/raw/` goes through this pipeline:**

```
papers/raw/<paper_name>.pdf
   │
   ├─ Track 1: Deep-Read (Primary)
   │            Agent uses deep-read-template skill
   │            Produces: wiki/sources/<paper_name>.md
   │            Contains: 
   │              - Bibliographic info
   │              - Abstract & key questions
   │              - Methods summary
   │              - Main findings
   │              - Concepts & definitions
   │              - Connections to existing wiki
   │
   ├─ Track 2: Knowledge Graph Update
   │            Extract concepts, methods, findings
   │            Create/update nodes in wiki/concepts/, wiki/methods/, wiki/findings/
   │            Link to source paper
   │            Cross-reference with existing nodes
   │
   └─ Track 3: Citation Mapping
                Create papers/citemaps/<paper_name>.tsv
                Map citation numbers to locations
                Update wiki/index.md with new paper entry
```

### Track 1: Deep-Read Process

Use the `ana_agent:deep-read-template` skill (invoke with `/ana_agent:deep-read-template`).

**Output format:** `wiki/sources/<paper_name>.md`

**Required sections:**
1. **Metadata**: Authors, year, title, source
2. **Abstract & Core Questions**: What problem does this address?
3. **Methods**: How was the work done?
4. **Main Findings**: What did they discover?
5. **Key Concepts**: Important definitions, terms, frameworks
6. **Connections**: Links to other papers in the knowledge graph
7. **My Notes**: Personal insights and questions

### Track 2: Knowledge Graph Construction

**CRITICAL:** After creating `wiki/sources/<paper>.md`, you MUST immediately create node files for ALL concepts, methods, and findings mentioned in the source paper. **Do not just create wikilinks — create the actual files.**

#### Step-by-Step Node Creation:

1. **Scan source paper for wikilinks:** Identify all `[[ConceptName]]`, `[[MethodName]]`, `[[FindingX]]` references
2. **Check if node exists:** `ls wiki/concepts/<Name>.md wiki/methods/<Name>.md wiki/findings/<Name>.md`
3. **Create missing nodes:** Use templates below
4. **Verify all wikilinks resolve:** No broken links should remain

#### Concept Node Template (`wiki/concepts/<ConceptName>.md`):

```markdown
# Concept Name

**Category:** [Pattern/Technology/Framework]  
**Domain:** [Scientific field]

---

## Definition

[Clear 1-2 sentence definition]

---

## Key Properties

1. [Property 1]
2. [Property 2]
3. [Property 3]

---

## Papers Using This

- [[sources/Paper1]] — [How it's used]
- [[sources/Paper2]] — [How it's used]

---

## Related Concepts

- [[RelatedConcept1]] — [Relationship]
- [[RelatedConcept2]] — [Relationship]

---

## Technical Details

[Implementation details, examples, formulas if applicable]

---

**Status:** [Brief note on where concept appears]
```

#### Method Node Template (`wiki/methods/<MethodName>.md`):

```markdown
# Method Name

**Category:** [Methodology type]  
**Domain:** [Application area]  
**Source:** [[sources/PrimaryPaper]]

---

## Method Description

[What this method does]

---

## Procedure

### Step 1: [Phase name]
- [Action 1]
- [Action 2]

### Step 2: [Phase name]
- [Action 1]
- [Action 2]

---

## Applications

- [[sources/Paper1]] — [Application context]
- [[sources/Paper2]] — [Application context]

---

## Related Methods

- [[OtherMethod]] — [Relationship]

---

**Status:** [Brief note on method provenance]
```

#### Finding Node Template (`wiki/findings/<FindingTopic>.md`):

```markdown
# Finding: [Topic/Result]

**Source:** [[sources/PrimaryPaper]]  
**Category:** [Result type]

---

## Finding

[Clear statement of what was found]

---

## Evidence

[Quantitative results, measurements, observations]

**Key numbers:**
- [Metric 1]: [Value] ([[sources/Paper]] [citation])
- [Metric 2]: [Value] ([[sources/Paper]] [citation])

---

## Implication

[What this means, why it matters]

---

## Cross-Paper Connection

[How this relates to other findings/papers]

---

**Status:** [Brief note on finding significance]
```

#### Node Creation Rules:

1. **Naming:** Use CamelCase for concepts/methods/findings (matches wikilink format)
2. **Coverage:** Create nodes for ALL wikilinks in source paper (do not leave broken links)
3. **Completeness:** Fill in template sections — do not leave empty placeholders
4. **Cross-references:** Link to source papers and related nodes
5. **Verification:** After creation, grep for `\[\[<Name>\]\]` and verify file exists

### Track 3: Citation Tracking

Create citation map: `papers/citemaps/<paper_name>.tsv`

```tsv
cite_num	location	description
1	p.5, para 2	Definition of X
2	Table 1	Experimental results
3	Fig 3	Model comparison
```

---

## MANDATORY Agent Workflow (every task, no exceptions)

```
1. READ FIRST — before any task:
   ├── wiki/index.md        → Catalog of all papers and nodes
   └── wiki/overview.md     → Knowledge graph structure

2. FOR PAPER INGESTION (MANDATORY STEPS — DO NOT SKIP):
   
   Step 2a. Create source document:
   ├── Invoke /ana_agent:deep-read-template on papers/raw/<paper>
   └── Create wiki/sources/<paper>.md with deep-read notes
   
   Step 2a.5. VERIFY claims before propagating (CRITICAL - catches hallucinations):
   ├── Run: python3 scripts/verify_source_claims.py wiki/sources/<paper>.md papers/raw/<paper>.txt
   ├── Review verification report
   ├── Fix ANY unsupported claims:
   │   ├── Remove hallucinated definitions/acronyms
   │   ├── Mark inferences with "[inference]" tag
   │   └── Mark uncertainties with "(?)"
   └── Re-run until 0 unsupported claims (must pass before continuing)

   Step 2b. Extract and CREATE all node files (do not leave broken links):
   ├── Scan source paper for ALL [[ConceptName]], [[MethodName]], [[FindingX]] wikilinks
   ├── For EACH wikilink, check if file exists
   ├── Create wiki/concepts/<Concept>.md for every concept (use template from Track 2)
   ├── Create wiki/methods/<Method>.md for every method (use template from Track 2)
   ├── Create wiki/findings/<Finding>.md for every finding (use template from Track 2)
   └── VERIFY: Run grep to ensure no broken wikilinks remain
   
   Step 2c. Update indices:
   ├── Create papers/citemaps/<paper>.tsv (citation map)
   ├── Update wiki/index.md (add paper to sources list, update stats)
   ├── Update wiki/hot.md (add recent activity)
   └── Append to wiki/log.md (document ingestion)
   
   **CRITICAL RULE:** Every [[wikilink]] in source paper MUST have a corresponding .md file.
   Test with: `grep -oh "\[\[[A-Z][^]]*\]\]" wiki/sources/<paper>.md | sort -u`
   Then verify each resolves to a file in concepts/, methods/, or findings/.

3. FOR QUERIES:
   ├── Read wiki/index.md to find relevant nodes
   ├── Read relevant wiki/concepts/, wiki/methods/, wiki/findings/
   ├── Read wiki/sources/<paper>.md for specific papers
   └── Synthesize answer with cross-references

4. WRITE FINDINGS BACK:
   ├── New paper source notes → wiki/sources/<paper>.md
   ├── New concept → wiki/concepts/<Concept>.md
   ├── New method → wiki/methods/<Method>.md
   ├── New finding → wiki/findings/<Finding>.md
   ├── Citation map → papers/citemaps/<paper>.tsv
   └── Always update: wiki/index.md, wiki/hot.md, wiki/log.md (new entries at TOP)

5. SESSION CLOSE:
   ├── Update sessions/TODO.md
   └── Append to wiki/log.md (newest at TOP)
```

---

## Knowledge Graph Structure

The wiki uses **bidirectional wikilinks** (`[[Node Name]]`) to create an interconnected graph:

**Link Types:**
- Concept → Paper: `[[source-paper-name]]` shows which paper defined/used it
- Concept → Concept: `[[Related Concept]]` shows conceptual relationships
- Method → Paper: `[[paper-name]]` shows which papers use this method
- Finding → Concept/Method: Links evidence to theoretical framework

**Example Concept Node:**

```markdown
# Neural Network Regularization

## Definition
Techniques to prevent overfitting in neural networks ([[Goodfellow-2016]]).

## Related Concepts
- [[Overfitting]]
- [[Dropout]]
- [[Batch Normalization]]

## Papers Using This
- [[Goodfellow-2016]]: Dropout regularization
- [[Ioffe-2015]]: Batch normalization approach
- [[Srivastava-2014]]: Comprehensive dropout analysis

## Cross-Paper Insights
Regularization effectiveness varies by architecture...
```

---

## Citation Framework

Every fact must be traceable to its source paper.

### Citation Format

```markdown
[CLAIM/VALUE] ([[WikiPage]]) [n]
```

**Example:**
```markdown
Dropout reduces overfitting by 20% ([[Srivastava-2014]]) [3]
```

Where:
- `([[WikiPage]])` = wiki source page (usually `[[sources/<paper>]]`)
- `[n]` = citation number mapped in `papers/citemaps/<paper>.tsv`

### Numeric Values Must Include:
1. The value with explicit units
2. Wiki page reference `([[page]])`
3. Citation number `[n]`
4. Context (conditions, dataset, etc.)

---

## Hard Rules

### Immutability
- **papers/raw/ is READ-ONLY** — never edit files here
- Once a paper is ingested, its raw file should not be modified

### Naming Conventions
- Paper source notes: `wiki/sources/<paper-name>.md` (matches raw filename)
- Concept nodes: `wiki/concepts/<ConceptName>.md` (CamelCase)
- Method nodes: `wiki/methods/<MethodName>.md` (CamelCase)
- Finding nodes: `wiki/findings/<TopicName>.md` (CamelCase)
- Citation maps: `papers/citemaps/<paper-name>.tsv` (matches source name)

### Wikilink Style
- Use `[[PageName]]` format (double brackets)
- Page names should match the actual file names (without .md extension)
- Create links liberally to build dense graph

### Output Requirements
- Every paper ingestion must produce:
  - `wiki/sources/<paper>.md`
  - At least one concept/method/finding node
  - `papers/citemaps/<paper>.tsv`
  - Updates to `wiki/index.md`, `wiki/hot.md`, `wiki/log.md`

---

## Skills

### Input/Ingestion Skills
- **ana_agent:deep-read-template**: Systematic paper ingestion with section-by-section extraction

Invoke with:
```
/ana_agent:deep-read-template papers/raw/<paper_name>.pdf
```

---

## Quick Start for New Sessions

**Every session, start with:**
1. Read `wiki/hot.md` — recent additions and context
2. Read `wiki/index.md` — find papers and nodes
3. Check `sessions/TODO.md` — pending ingestion/tasks

**To ingest a new paper:**
1. User places PDF in `papers/raw/`
2. Follow `INGESTION_CHECKLIST.md` step-by-step (MANDATORY)
3. Extract PDF → Create source note → Extract ALL nodes → Verify links → Update indices
4. Run verification: `./scripts/verify_wikilinks.sh` (must show ✅ no broken links)

**Critical ingestion rules:**
- ✅ **CREATE FILES for all wikilinks** (not just the wikilink text)
- ✅ **Use templates** from Track 2 for concepts/methods/findings
- ✅ **Verify no broken links** before finishing
- ✅ **Update statistics** in wiki/index.md

**To query the knowledge graph:**
1. Read `wiki/index.md` to locate relevant nodes
2. Read concept/method/finding pages
3. Cross-reference sources as needed
4. Synthesize answer with citations

