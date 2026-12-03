# Scientific agent skeleton

The single-agent topology from the figure mirrors established agent-design patterns in which a reasoning model is surrounded by tools, retrieval, and memory [[Anthropic](https://www.anthropic.com/engineering/building-effective-agents)]. 
We used this topology to build four specialized agents, covering different stages of the fuel development cycle, from fabrication and material specifications to irradiation performance analysis and computational modeling [[CS Paper](https://www.computer.org/csdl/proceedings-article/sc-w/2026/122100a599/2lkuEeuI5So)] [Domain Science Paper].

<img width="1070" height="397" alt="Screenshot 2026-12-03 at 9 24 15 AM" src="https://github.com/user-attachments/assets/979f59d9-5ee8-401f-8880-1767bf9504ee" />

This repo presents an empty skeleton with the relevant skills and tools to build similar agents and a guide on what are the steps to build an expert in other domain science fields.

## Architecture

The architecture consists of six primary components: 
1) _Foundation LLM_: the interchangeable reasoning core that plans, decomposes tasks, and decides which knowledge and skills to invoke
2) _Knowledge Vault_: a structured, continuously updated repository of trusted domain references
3) _Skill Library_: reusable procedural units that encapsulate validated, recurring operations
4) _Models_: domain or surrogate models that skills invoke to generate or validate quantitative data
5) _Hooks_: event-triggered routines for error handling, notification, and continual learning
6) _Persistent Memory_: a log of interactions, plans, and outcomes that supports reuse and auditing

The resources in this repo will be complemented by resources specific to a domain science and added over a foundation model to create the single agent.

## Resources in this repo

The files in this repo can be organized into 4 categories:

1. Core Documentation
- `CLAUDE.md` - Agent instructions with fillable placeholders
- `README.md` - Human-facing project documentation
- `TEMPLATE_GUIDE.md` - Step-by-step setup guide (15 min quickstart)
- `.gitignore` - Standard ignore patterns

2. Agent Configuration
- `.claude/settings.json` - list of configured hooks
- `.claude/hooks/immutability-guard.sh` - Blocks writes to protected dirs
- `.claude/hooks/load-memory.sh` - Displays memory at session start
- `.claude/memory/handoff.md` - Work state tracking template
- `.claude/skills/README.md` - Skills creation guide
- `.claude/skills/deep-read-template/skill.md` - Generic deep-read skill
- `.claude/skills/deep-read-template/instructions.md` - 4-phase extraction procedure
- `.mcp.json` - MCP server integration template

3. Knowledge Base
- `wiki/index.md` - Auto-generated catalog template
- `wiki/hot.md` - Recent context cache (~500 words)
- `wiki/overview.md` - Project structure explanation

4. Automation
- `scripts/validate_structure.py` - Validates agent setup
- `scripts/README.md` - Scripts documentation

### Knowledge vault

The folder structure of the knowledge vault contains 3 main folders (but this can be flexible):
- `papers/raw` contains the raw articles, reports, documents
-  `data/` contains excel tables or other databases or file formats
```
data/
├── ground_truth/       # Validated reference data (read-only)
├── raw/                # Unprocessed input files
├── processed/          # Cleaned/transformed data
├── extracted/          # Outputs from deep-read/extraction skills
```
-  `wiki/` processed concepts from the raw papers (more details below) + a `log.md` file with the log of papers added

<img width="1356" height="375" alt="Screenshot 2026-12-03 at 10 04 08 AM" src="https://github.com/user-attachments/assets/1343c1f5-38a9-4171-a9f0-263969b61d37" />

There are three steps used to build the knowledge vault. For each paper added in the `raw/` folder:
- the `extract_pdf_text.py` script extracts structural information (sections, figures, tables components from a paper). This is a very simplistic script that does coarse grain extraction. The `Ana agent` in the example section is using this script.

The fuel agents in the following section are using [[MinerU](https://github.com/opendatalab/mineru)] for a more complex structural extraction. 
In order to use the same configuration  as the example agents, install MinerU (one-time, ~15 min) using pip or from the repo and download the models: `./env/bin/mineru-models-download -s modelscope -m pipeline`. Once this step is done, use `scripts/run_mineru_all.py` and `scripts/ingest_mineru.py`.

- the `deep-read` skill parses the documents and extracts semantic concepts. It identifies concepts, findings, methods, methods, sources from every document.
- the `obsidian` skill stored in `.obsidian` creates wiki pages and wiki links.
```
wiki/
├── concepts/       # List of extracted concepts with details on each
├── findings/       # List of extracted findings with details on each
├── methods/        # List of extracted methods with details on each
├── sources/        # List of documents with details on each
```

## Guide on how to personalize this repo

More details in `TEMPLATE_GUIDE.md`.

1. Copy template
```
cp -r skeleton-agent my-research-agent
cd my-research-agent
```
2. Validate structure
`python scripts/validate_structure.py`

3. Fill placeholders in CLAUDE.md and README.md

```
(Follow TEMPLATE_GUIDE.md for detailed instructions)
```

4. Start your LLM and start adding documents in `papers/raw` and datasets in `data/raw` and `data/ground_truth`
   
```
claude
```

6. Once the documents are parsed and wiki is created, Obsidian can be used to visualize the knowledge graph

```
(Open Vault in Obsidian and point it to the root folder of the agent)
```

## Examples

The simplest example to start with is in folder `example/ana_agent`. Instead of storing the raw papers the `data/raw` folder contains the list of papers added to the knowledge vault. The example uses 9 papers and extracts concepts automatically without the help of an ontology (coming soon). It stores the semantic and structural data into md files and not yet a database (coming soon). 

The knowledge graph visualized with Obsidian looks like:
<img width="824" height="782" alt="Screenshot 2026-12-03 at 11 26 23 AM" src="https://github.com/user-attachments/assets/ae2dc70e-ee54-44bb-9e48-dfeb692704f3" />

There are no specific skills, hooks or validation to this repo. It is a basic example of building the knowledge graph.

More examples coming soon

## Reference papers

Please cite our paper if you are using this skeleton to build your agents:
```bibtex
@INPROCEEDINGS {,
author = { Gainaru, Ana and Odbadrakh, Togo and Finney, Cade and Diaz Abreu, Angel and Kirby, Miguel and Linton, Kory and Adorno Lopes, Denise },
booktitle = { SC26-W: Workshops of the International Conference for High Performance Computing, Networking, Storage and Analysis },
title = {{ AI Agents for Nuclear Science: Evaluation of Vaults, Skills, and Multi-Agent Verification }},
year = {2026},
volume = {},
ISSN = {},
pages = {620-626},
doi = {10.1109/SCW72768.2026.00108},
url = {https://doi.ieeecomputersociety.org/10.1109/SCW72768.2026.00108},
publisher = {IEEE Computer Society},
address = {Los Alamitos, CA, USA},
month =Nov
}
```

**Acknowledgements**

<img width="439" height="64" alt="Screenshot 2026-12-03 at 9 47 40 AM" src="https://github.com/user-attachments/assets/4bde6bd9-0f86-4f19-b1bf-be2178c6f0d9" />

This research was supported by the Laboratory Directed Research and Development Program of Oak Ridge National Laboratory, and is based upon work supported by the U.S. Department of Energy, Office of Science, Office of Advanced Scientific Computing Research, via the RAPIDS Institute under the Scientific Discovery through Advanced Computing (SciDAC) program through Los Alamos National Laboratory. 
