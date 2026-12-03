# Scientific agent skeleton

<img width="1070" height="397" alt="Screenshot 2026-12-03 at 9 24 15 AM" src="https://github.com/user-attachments/assets/979f59d9-5ee8-401f-8880-1767bf9504ee" />

The single-agent topology from the figure mirrors established agent-design patterns in which a reasoning model is surrounded by tools, retrieval, and memory [Anthropic]. We used this topology to build four specialized agents, covering different stages of the fuel development cycle, from fabrication and material specifications to irradiation performance analysis and computational modeling [CS Paper][Domain Science Paper].

This repo presents an empty skeleton with the relevant skills and tools to build similar agents and a guide on what are the steps to build an expert in other domain science fields.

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



```md
# [AGENT_NAME]

<!-- Documentation for humans to be filled by the domain scientist -->

## Overview

[Brief 2-3 sentence description of what this agent does and who it's for]

## Domain

This agent specializes in [domain area], supporting research in:

- [Research area 1]
- [Research area 2]
- [Research area 3]

## Quick Start

### Prerequisites

- Python [version]
- [Other dependencies]
- Access to [required data/systems]

### Installation

```bash
# Clone or navigate to this agent directory
cd [agent-name]

# Install dependencies
[installation commands]

# Set up configuration (if needed)
[configuration steps]
```

### Running the Agent

```bash
# Launch Claude Code in this directory
claude
```

## Project Structure

```
[agent-name]/
├── wiki/           # Knowledge base - the agent reads this first
├── data/           # Input datasets and ground truth
├── reports/        # Generated analysis outputs
├── scripts/        # Automation utilities
└── .claude/        # Agent configuration and skills
```

## Key Capabilities

- **[Capability 1]**: [Description]
- **[Capability 2]**: [Description]
- **[Capability 3]**: [Description]

## Usage Examples

### Example 1: [Common Task]

```
[Description of task]
[Example prompt or command]
```

### Example 2: [Common Task]

```
[Description of task]
[Example prompt or command]
```

## Knowledge Base

The `wiki/` directory contains compiled domain knowledge organized by:

- `[section-1]/` — [what's in this section]
- `[section-2]/` — [what's in this section]
- `[section-3]/` — [what's in this section]

Start with `wiki/index.md` for a complete catalog.

## Contributing

[Guidelines for adding new sources, updating knowledge, etc.]

## Citation

[How to cite this agent or its outputs]

## License

[License information]

## Contact

[Maintainer information]
```
