# Edison Scientific

> **"The AI Platform for scientific R&D"**

| | |
|---|---|
| **Website** | https://edisonscientific.com/ |
| **Docs** | https://docs.edisonscientific.com/ |
| **GitHub** | https://github.com/Future-House/paper-qa |
| **Stars** | [![GitHub Stars](https://img.shields.io/github/stars/Future-House/paper-qa?style=social)](https://github.com/Future-House/paper-qa) |
| **Classification** | `agent-native` |
| **Category** | [Search & Web Intelligence Services](README.md) |
| **License** | Proprietary hosted scientific agent platform (`edison-client` Python SDK and underlying `paper-qa` engine are Apache-2.0) |
| **URL onboarding** | ⚠️ Docs expose `llms.txt` and `.md` mirrors, but running scientific jobs requires an account API key (`EDISON_API_KEY`) from `platform.edisonscientific.com`. |
| **Latest-month signal** | Verified 2026-12-24: [edisonscientific.com](https://edisonscientific.com/), [platform.edisonscientific.com](https://platform.edisonscientific.com/), [docs.edisonscientific.com](https://docs.edisonscientific.com/), [docs llms.txt](https://docs.edisonscientific.com/llms.txt), [agents.md](https://docs.edisonscientific.com/agents.md), [PyPI `edison-client` 0.19.0](https://pypi.org/project/edison-client/) (Apache-2.0), and [Future-House/paper-qa](https://github.com/Future-House/paper-qa) (9,820 stars, Apache-2.0, pushed `2026-12-14`) returned HTTP 200. |
| **Verified at** | 2026-12-24 |

---

## Official Website

https://edisonscientific.com/

Platform & docs: https://platform.edisonscientific.com/ · https://docs.edisonscientific.com/ · https://docs.edisonscientific.com/llms.txt

---

## Official Repo

Open-source literature-synthesis engine: https://github.com/Future-House/paper-qa (Apache-2.0)

Python platform client: [`edison-client`](https://pypi.org/project/edison-client/) (Apache-2.0, `0.19.0` on PyPI)

---

## How to Use (Agent Onboarding)

**Interaction pattern:** `Python Client SDK (edison-client) + REST API + MCP` (⚠️ API key from `platform.edisonscientific.com` required)

Generate an API key from your profile on https://platform.edisonscientific.com/ and export `EDISON_API_KEY`, then submit asynchronous scientific research jobs via `edison-client`:

```bash
pip install edison-client
export EDISON_API_KEY="your_api_key"
```

```python
from edison_client import EdisonClient
from edison_client.models.app import JobNames

client = EdisonClient()
response = client.run_tasks_until_done({
    "job": JobNames.LITERATURE,
    "query": "Summarize recent formal methods for verifying neural network robustness."
})
```

---

## Agent Skills

**Status:** ⚠️ No standalone `SKILL.md` package published yet

Machine-readable documentation is published at https://docs.edisonscientific.com/llms.txt (with `.md` mirrors on every docs page and a GitBook docs MCP at `https://docs.edisonscientific.com/~gitbook/mcp`).

---

## MCP

**Status:** ✅ Available

| Detail | Value |
|---|---|
| **Integration** | `edison-mcp` wrapper over `edison-client` (exposes Crow/Literature, Falcon/Deep Literature, Owl/Precedent, Phoenix/Chemistry, and Finch/Data Analysis jobs as MCP tools) plus docs MCP (`https://docs.edisonscientific.com/~gitbook/mcp`) |
| **Auth** | `EDISON_API_KEY` environment variable |
| **Compatible Clients** | Claude Code, Claude Desktop, Cursor, and any stdio MCP client |

---

## What It Does

Edison Scientific (spun out of FutureHouse, the creators of PaperQA2) provides a hosted API and agent platform of specialized autonomous scientific workers: high-accuracy cited literature synthesis (`LITERATURE` / Crow and deep multi-source reviews / Falcon, backed by PaperQA3), novelty and precedent checking (`PRECEDENT` / Owl), synthesis planning and cheminformatics (`MOLECULES` / Phoenix), statistical dataset analysis (`ANALYSIS` / Finch), and end-to-end research runs (Kosmos). Calling agents delegate deep scientific research jobs asynchronously and receive auditable, source-cited reports and artifacts.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | Positioned as *"The AI Platform for scientific R&D"* with dedicated programmatic job APIs (`edison-client`), structured agent jobs (`JobNames.LITERATURE`, `PRECEDENT`, `MOLECULES`, `ANALYSIS`), and agent-readable docs (`llms.txt` + `.md` mirrors) at https://docs.edisonscientific.com/agents.md. |
| **Agent-specific primitive** | Asynchronous multi-step scientific job execution (`run_tasks_until_done`, file uploads via `astore_file_content`) covering cited literature synthesis, novelty/precedent verification ("has X been done before?"), cheminformatics, and auditable code-backed data analysis. |
| **Autonomy-compatible control plane** | Once `EDISON_API_KEY` is set, calling agents dispatch parallel literature, precedent, and analysis jobs and collect structured cited results headlessly with no per-query human interaction. |
| **M2M integration surface** | Apache-2.0 `edison-client` Python SDK, REST API, `edison-mcp` MCP server integration, `llms.txt`, and open-source `paper-qa` engine for local/self-hosted literature synthesis. |
| **Identity / delegation** | Authenticated via account-scoped `EDISON_API_KEY` from `platform.edisonscientific.com`; job outputs preserve full paper citations and auditable code/data provenance. |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **Literature & Deep Review Jobs (Crow / Falcon)** | PaperQA-backed multi-source literature search returning structured answers with verified academic citations |
| **Precedent / Novelty Checking (Owl)** | Checks whether a scientific hypothesis, method, or experimental finding has already been published |
| **Chemistry & Data Analysis Jobs (Phoenix / Finch)** | Programmatic molecule design/synthesis planning and file-uploaded statistical data analysis (`astore_file_content`) |
| **End-to-End Auditable Research (Kosmos)** | Multi-agent research runs combining literature ingestion, analysis code execution, and structured world models with full source traceability |

---

## Autonomy Model

1. Operator creates an account at `platform.edisonscientific.com` and supplies `EDISON_API_KEY` (or installs `paper-qa` locally).
2. A parent agent invokes `EdisonClient` (or `edison-mcp`) with a typed job (`LITERATURE`, `PRECEDENT`, `MOLECULES`, `ANALYSIS`) and optional uploaded datasets.
3. Edison's specialized agents execute multi-hop retrieval, evidence scoring, and analysis asynchronously.
4. The parent agent receives a structured, citation-grounded report and continues downstream reasoning or experiment planning.

---

## Identity and Delegation Model

- Uses an account-scoped API key (`EDISON_API_KEY`) generated in the Edison platform profile.
- **Honest boundaries:** Hosted platform is proprietary and billed/metered per account (though `edison-client` and `paper-qa` are Apache-2.0); no per-agent sub-key delegation model is documented; deep scientific runs are asynchronous and take longer than instant search APIs.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| **Python SDK** | `edison-client` (`0.19.0` on PyPI, Apache-2.0) |
| **MCP** | `edison-mcp` (wraps `edison-client` jobs) and docs MCP (`https://docs.edisonscientific.com/~gitbook/mcp`) |
| **Open-Source Local Engine** | `Future-House/paper-qa` (`pip install paper-qa`, Apache-2.0) |
| **Agent Docs** | https://docs.edisonscientific.com/llms.txt and `.md` page mirrors |

---

## Human-in-the-Loop Support

- Every literature synthesis, precedent check, and Kosmos analysis run attaches traceable paper citations and code provenance so scientists can audit conclusions before running wet-lab or production experiments.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **Generic web-search RAG** | Lacks specialized scientific precedent checking ("has this been done before?"), PaperQA-grade full-text passage scoring over scientific corpora, cheminformatics tools, and auditable code-backed research runs. |

---

## Use Cases

- Delegating deep literature reviews and novelty/prior-art checks from coding or research agents before designing experiments.
- Running automated biomedical, chemistry, and scientific dataset analysis pipelines with traceable citations.
