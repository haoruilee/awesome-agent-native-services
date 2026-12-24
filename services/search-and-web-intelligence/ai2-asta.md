# Ai2 Asta

> **"Advancing Scientific AI with Agents & Benchmarks"**

| | |
|---|---|
| **Website** | https://asta.allen.ai/ |
| **Docs** | https://allenai.org/asta/resources/mcp |
| **GitHub** | https://github.com/allenai/asta-bench |
| **Stars** | [![GitHub Stars](https://img.shields.io/github/stars/allenai/asta-bench?style=social)](https://github.com/allenai/asta-bench) |
| **Classification** | `agent-native` |
| **Category** | [Search & Web Intelligence Services](README.md) |
| **License** | Hosted Scientific Corpus MCP service operated by the Allen Institute for AI (Ai2); `allenai/asta-bench` evaluation suite is Apache-2.0 |
| **URL onboarding** | ⚠️ Hosted MCP endpoint (`https://asta-tools.allen.ai/mcp/v1`) answers `initialize` directly, with an Ai2 API key (`x-api-key`) requested via the Ai2 developer portal for sustained usage. |
| **Latest-month signal** | Verified 2026-12-24: [asta.allen.ai](https://asta.allen.ai/), [allenai.org/asta](https://allenai.org/asta), [Asta MCP docs](https://allenai.org/asta/resources/mcp), and [allenai/asta-bench](https://github.com/allenai/asta-bench) (146 stars, Apache-2.0) returned HTTP 200; `POST https://asta-tools.allen.ai/mcp/v1` `initialize` returned HTTP 200 (`Asta Scientific Corpus Tools` `1.12.3`). |
| **Verified at** | 2026-12-24 |

---

## Official Website

https://asta.allen.ai/

Program overview & MCP resource guide: https://allenai.org/asta · https://allenai.org/asta/resources/mcp

---

## Official Repo

https://github.com/allenai/asta-bench (Apache-2.0; open scientific agent benchmark & evaluation harness accompanying Asta)

---

## How to Use (Agent Onboarding)

**Interaction pattern:** `Remote MCP (Streamable HTTP)` (⚠️ API key via Ai2 portal recommended for production quotas)

Connect any Streamable HTTP MCP client to `https://asta-tools.allen.ai/mcp/v1` (passing `x-api-key` from the Ai2 developer portal for authenticated rate limits):

```bash
claude mcp add --transport http asta https://asta-tools.allen.ai/mcp/v1 \
  --header "x-api-key: $ASTA_API_KEY"
```

---

## Agent Skills

**Status:** ⚠️ No standalone `SKILL.md` repository published yet

MCP tool schemas are exposed directly from `https://asta-tools.allen.ai/mcp/v1` (`Asta Scientific Corpus Tools`).

---

## MCP

**Status:** ✅ Available

| Detail | Value |
|---|---|
| **Hosted Endpoint** | `https://asta-tools.allen.ai/mcp/v1` |
| **Server Info** | `Asta Scientific Corpus Tools` (`1.12.3`, verified via `initialize`) |
| **Transport** | Streamable HTTP (`Accept: application/json, text/event-stream`) |
| **Auth** | `x-api-key` header (requested via Ai2 developer portal) |
| **Docs** | https://allenai.org/asta/resources/mcp |
| **Compatible Clients** | Claude Code, Cursor, Codex, and any Streamable HTTP MCP client |

---

## What It Does

Ai2 Asta is the Allen Institute for AI's open-science agent ecosystem and hosted **Asta Scientific Corpus Tools** MCP server. Built specifically for trustworthy scientific AI agents, the MCP surface exposes the Semantic Scholar scholarly graph (225M+ papers and 80M+ authors) plus a passage-level full-text snippet search index spanning 12M+ publications, paired with `asta-bench` for reproducible agent evaluation.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | Positioned explicitly as *"Advancing Scientific AI with Agents & Benchmarks"* (https://allenai.org/asta) with a dedicated hosted MCP server (`Asta Scientific Corpus Tools`) engineered for autonomous scientific agents. |
| **Agent-specific primitive** | Passage-level full-text scientific snippet retrieval across 12M+ papers combined with multi-identifier resolution (DOI, arXiv, CorpusID, PMID, PMCID, ACL, MAG, URL) and citation-graph traversal formatted directly for agent reasoning. |
| **Autonomy-compatible control plane** | Once configured with an `x-api-key`, scientific agents traverse citations, resolve identifiers, verify claims against full-text snippets, and filter by venue/date headlessly without human clicks. |
| **M2M integration surface** | Hosted Streamable HTTP MCP (`https://asta-tools.allen.ai/mcp/v1`) plus open-source `asta-bench` evaluation harness. |
| **Identity / delegation** | Authenticated via Ai2 developer portal `x-api-key`; read-only scholarly corpus access with no external write or mutation risk. |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **Multi-ID Paper Resolution (`get_paper` / `get_papers`)** | Resolves papers uniformly by Semantic Scholar ID, CorpusID, DOI, arXiv ID, PMID, PMCID, ACL ID, MAG ID, or URL |
| **Full-Text Snippet Retrieval** | Sparse and dense passage-level search over 12M+ full-text scientific publications for grounded citation verification |
| **Scholarly Citation Graph Navigation** | Traverses references, citations, venues, dates, and author graphs across 225M+ papers and 80M+ authors |
| **Reproducible Evaluation (`asta-bench`)** | Apache-2.0 scientific-agent benchmark suite for measuring literature and discovery reliability |

---

## Autonomy Model

1. Operator configures `https://asta-tools.allen.ai/mcp/v1` (with an `x-api-key` from Ai2).
2. A research agent queries passage-level full-text snippets across 12M+ papers to locate primary experimental evidence rather than relying on abstracts alone.
3. The agent resolves exact DOIs/arXiv IDs and walks forward/backward citations to verify prior art and check for contradictions.
4. All evidence is returned with structured bibliographic identifiers for inline attribution.

---

## Identity and Delegation Model

- Uses an account-level `x-api-key` issued through Ai2's developer portal.
- **Honest boundaries:** Read-only scientific literature corpus (does not execute lab code or persist private agent state); hosted corpus index is operated by Ai2 (non-profit research institute) rather than self-hostable; no per-agent sub-key hierarchy or audit-log export.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| **MCP** | Hosted Streamable HTTP at `https://asta-tools.allen.ai/mcp/v1` (`x-api-key`) |
| **Web Workspace** | Companion scientific assistant interface at https://asta.allen.ai/ |
| **Evaluation Suite** | Open-source `asta-bench` at https://github.com/allenai/asta-bench (Apache-2.0) |

---

## Human-in-the-Loop Support

- Read-only scholarly verification runs autonomously; researchers inspect the cited DOIs, snippets, and benchmark scores produced by the agent.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **General web search engines** | Miss paywalled/indexed citation graphs, lack multi-ID scholarly resolution (CorpusID/PMID/arXiv/DOI), and do not return structured passage-level full-text scientific snippets via MCP. |

---

## Use Cases

- Grounding literature reviews, grant proposals, and scientific coding agents with passage-level citations across 225M+ papers.
- Benchmarking and auditing scientific AI agents with reproducible literature-retrieval tools (`asta-bench`).
