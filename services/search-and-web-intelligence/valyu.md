# Valyu

> **"Search API and agents for knowledge work"**

| | |
|---|---|
| **Website** | https://www.valyu.ai/ |
| **Docs** | https://docs.valyu.ai/home |
| **GitHub** | https://github.com/valyu-network/valyu-py |
| **Stars** | [![GitHub Stars](https://img.shields.io/github/stars/valyu-network/valyu-py?style=social)](https://github.com/valyu-network/valyu-py) |
| **Classification** | `agent-native` |
| **Category** | [Search & Web Intelligence Services](README.md) |
| **License** | Proprietary hosted search and DeepResearch service (`valyu-py` SDK repo is public on GitHub with no SPDX license file reported) |
| **URL onboarding** | ⚠️ Machine-readable docs at `docs.valyu.ai/llms.txt` and `AGENTS.md`, but live Search/MCP calls require OAuth 2.1 sign-in or a Valyu API key (`x-api-key` / Bearer) from `platform.valyu.ai`. |
| **Latest-month signal** | Verified 2026-12-24: [valyu.ai](https://www.valyu.ai/), [docs.valyu.ai/home](https://docs.valyu.ai/home), [llms.txt](https://docs.valyu.ai/llms.txt), [AGENTS.md](https://docs.valyu.ai/AGENTS.md), and [valyu-network/valyu-py](https://github.com/valyu-network/valyu-py) (pushed `2026-12-21`) returned HTTP 200; `POST https://mcp.valyu.ai/mcp` returned JSON-RPC 401 advertising OAuth 2.1 and Bearer/`X-API-Key` auth. |
| **Verified at** | 2026-12-24 |

---

## Official Website

https://www.valyu.ai/

Documentation & agent guides: https://docs.valyu.ai/home · https://docs.valyu.ai/llms.txt · https://docs.valyu.ai/AGENTS.md

---

## Official Repo

https://github.com/valyu-network/valyu-py (Official Python SDK; companion TypeScript SDK and MCP integration documented at https://docs.valyu.ai/home)

---

## How to Use (Agent Onboarding)

**Interaction pattern:** `Remote MCP (Streamable HTTP + OAuth 2.1 or API Key) + REST API + SDKs` (⚠️ account sign-in or API key required)

Connect an MCP host to `https://mcp.valyu.ai/mcp` (supports OAuth 2.1 or `Authorization: Bearer <VALYU_API_KEY>` / `X-API-Key`), or query the REST API directly at `https://api.valyu.ai/v1/search` (filtering academic corpora such as `valyu/valyu-arxiv` and `valyu/valyu-pubmed`):

```bash
claude mcp add --transport http valyu https://mcp.valyu.ai/mcp
```

Coding agents can ingest https://docs.valyu.ai/llms.txt or https://docs.valyu.ai/AGENTS.md (every docs page also supports `.md`).

---

## Agent Skills

**Status:** ⚠️ No separate `SKILL.md` package published; official `AGENTS.md` and `llms.txt` available

Read https://docs.valyu.ai/AGENTS.md and https://docs.valyu.ai/llms.txt for direct coding-agent integration instructions.

---

## MCP

**Status:** ✅ Available

| Detail | Value |
|---|---|
| **Hosted Endpoint** | `https://mcp.valyu.ai/mcp` |
| **Transport** | Streamable HTTP |
| **Auth** | OAuth 2.1 (with protected-resource metadata) or `Authorization: Bearer <VALYU_API_KEY>` / `X-API-Key` |
| **Docs** | https://docs.valyu.ai/home |
| **Compatible Clients** | Claude, Claude Code, ChatGPT, Cursor, Codex, and any Streamable HTTP MCP client |

---

## What It Does

Valyu is a search, DeepResearch, and monitoring API built specifically for AI agents doing academic, scientific, and financial knowledge work. Rather than scraping generic web pages alone, a single API or hosted MCP call queries curated full-text indexes — including arXiv (`valyu/valyu-arxiv`), PubMed (`valyu/valyu-pubmed`), clinical trials, patents, SEC filings, and market data — returning citation-backed passages for immediate reasoning or producing asynchronous DeepResearch deliverables (cited reports plus CSV, Excel, PowerPoint, Word, or PDF outputs).

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | Official `llms.txt`: *"Valyu is the search and research layer for AI doing knowledge work. One API finds evidence in filings, papers, trials, patents, market data and the web, and returns it with citations."* (https://docs.valyu.ai/llms.txt); ships `AGENTS.md` and Cloudflare `/.well-known/search` discovery for coding agents. |
| **Agent-specific primitive** | Domain-targeted academic & proprietary passage retrieval (`included_sources: ["academic"]`, `valyu/valyu-arxiv`, `valyu/valyu-pubmed`), citation-backed DeepResearch jobs with structured file deliverables, and Valyu Monitor API for ongoing topic tracking. |
| **Autonomy-compatible control plane** | Once authorized via OAuth 2.1 or an API key (`platform.valyu.ai`), agents execute scoped multi-source searches and asynchronous DeepResearch reports headlessly under account usage/billing caps. |
| **M2M integration surface** | Hosted Streamable HTTP MCP (`https://mcp.valyu.ai/mcp`), REST API (`https://api.valyu.ai`), Python/TypeScript SDKs, `llms.txt`, `AGENTS.md`, and `.md` docs mirrors. |
| **Identity / delegation** | OAuth 2.1 for interactive MCP clients and account-scoped API keys (`x-api-key` / Bearer) for server-side agents. |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **Academic & Proprietary Search (`/v1/search`)** | Queries curated full-text indexes (`valyu/valyu-arxiv`, `valyu/valyu-pubmed`, patents, trials, SEC filings) with passage-level citations |
| **DeepResearch Tasks** | Asynchronous multi-step research synthesis outputting cited reports plus CSV, Excel, PowerPoint, Word, or PDF artifacts |
| **Hosted MCP (`mcp.valyu.ai/mcp`)** | Streamable HTTP tool server exposing academic, web, and filing retrieval directly to MCP hosts |
| **Monitor API** | Continuous agent-readable tracking for new papers, filings, and domain updates |

---

## Autonomy Model

1. Operator signs in via OAuth 2.1 (MCP) or creates an API key at `platform.valyu.ai`.
2. Agent queries `/v1/search` or `mcp.valyu.ai/mcp` targeting academic corpora (`arXiv`, `PubMed`, patents) to pull citation-backed evidence passages.
3. For comprehensive syntheses, the agent launches an asynchronous DeepResearch job and consumes the resulting cited report and structured tables/CSVs.

---

## Identity and Delegation Model

- Interactive MCP hosts authenticate via OAuth 2.1; programmatic agents pass account-scoped `Authorization: Bearer` or `x-api-key` headers (kept server-side per docs).
- **Honest boundaries:** Proprietary hosted search index and billing; account-level API keys rather than separate per-agent identities; `valyu-py` GitHub repo currently lacks an SPDX license file.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| **MCP** | Hosted Streamable HTTP at `https://mcp.valyu.ai/mcp` (OAuth 2.1 or Bearer/`X-API-Key`) |
| **REST API** | `https://api.valyu.ai` (`x-api-key`) — Search, DeepResearch, and Monitor endpoints |
| **SDKs** | Python (`valyu-network/valyu-py`) and TypeScript SDKs |
| **Agent Docs** | https://docs.valyu.ai/llms.txt, https://docs.valyu.ai/AGENTS.md, and `.md` on every page |

---

## Human-in-the-Loop Support

- One-time OAuth 2.1 approval or API key creation connects the agent; every search passage and DeepResearch report carries inline citations for human verification.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **General web-only search APIs** | Lack dedicated full-text indexes for arXiv, PubMed, patents, clinical trials, and SEC filings paired with cited DeepResearch file deliverables and native OAuth 2.1 MCP. |

---

## Use Cases

- Grounding academic and scientific agents across arXiv preprints, PubMed biomedical papers, clinical trials, and patents in a single API call.
- Automating end-to-end research briefs and structured CSV/report deliverables via DeepResearch and hosted MCP.
