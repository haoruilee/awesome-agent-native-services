# LeanExplore

> **"A search engine for Lean 4 declarations"**

| | |
|---|---|
| **Website** | https://www.leanexplore.com/ |
| **Docs** | https://github.com/justincasher/lean-explore#readme |
| **GitHub** | https://github.com/justincasher/lean-explore |
| **Stars** | [![GitHub Stars](https://img.shields.io/github/stars/justincasher/lean-explore?style=social)](https://github.com/justincasher/lean-explore) |
| **Classification** | `agent-native` |
| **Category** | [Search & Web Intelligence Services](README.md) |
| **License** | Apache-2.0 |
| **URL onboarding** | ⚠️ Remote API or local MCP (`lean-explore mcp serve --backend local`) plus Claude Code/Codex plugin; requires CLI/package setup rather than single-URL join. |
| **Latest-month signal** | Verified 2026-12-24: [leanexplore.com](https://www.leanexplore.com/), [GitHub repo](https://github.com/justincasher/lean-explore) (88 stars, Apache-2.0, pushed `2026-12-24`), and [PyPI `lean-explore` 1.3.0](https://pypi.org/project/lean-explore/) returned HTTP 200. |
| **Verified at** | 2026-12-24 |

---

## Official Website

https://www.leanexplore.com/

Paper & technical details: https://github.com/justincasher/lean-explore/blob/main/LeanExplore.pdf

---

## Official Repo

https://github.com/justincasher/lean-explore (Apache-2.0; PyPI: [`lean-explore`](https://pypi.org/project/lean-explore/))

---

## How to Use (Agent Onboarding)

**Interaction pattern:** `MCP Server (remote API or local backend) + Python SDK + CLI + Claude Code / Codex Plugin` (⚠️ package install required)

Install the lightweight remote client or the fully local on-device backend:

```bash
# Lightweight install (connects to the remote LeanExplore API)
pip install lean-explore

# Or local self-contained search backend (on-device embeddings & reranking)
pip install "lean-explore[local]"
lean-explore data fetch
lean-explore mcp serve --backend local
```

The repository also ships a plugin for Claude Code and Codex.

---

## Agent Skills

**Status:** ✅ Available

Ships a Claude Code and Codex plugin in https://github.com/justincasher/lean-explore for theorem and declaration retrieval during Lean 4 formalization.

---

## MCP

**Status:** ✅ Available

| Detail | Value |
|---|---|
| **MCP Repo** | https://github.com/justincasher/lean-explore |
| **Launch Command** | `lean-explore mcp serve` (remote API or `--backend local`) |
| **Transport** | stdio / local MCP server |
| **Auth** | Local backend requires no API key; remote backend connects to LeanExplore's hosted search API |
| **Compatible Clients** | Claude Code, Codex, Cursor, and any MCP client |

---

## What It Does

LeanExplore is a hybrid search engine for Lean 4 declarations across Mathlib, Batteries, Std, Init, Lean, CSLib, FLT (Fermat's Last Theorem), FormalConjectures, and PhysLean. It combines semantic embeddings, BM25+ lexical matching, and dependency-graph PageRank ranking so theorem-proving agents can retrieve exact Lean 4 signatures, docstrings, source declarations, and dependency context via MCP, CLI, or Python SDK — either against the hosted API or completely offline on-device.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | Ships first-class MCP server (`lean-explore mcp serve`), local offline backend, and dedicated Claude Code and Codex plugins alongside the search index for formal-math workflows (https://github.com/justincasher/lean-explore). |
| **Agent-specific primitive** | Hybrid semantic + BM25+ + dependency-graph PageRank retrieval across 9 formal Lean 4 corpora (including Mathlib, FLT, FormalConjectures, and PhysLean), returning structured Lean signatures and dependency links tuned for premise selection. |
| **Autonomy-compatible control plane** | Once installed (`lean-explore mcp serve`), agents search declarations, inspect signatures, and follow dependencies autonomously during proof loops with no human clicks; supports fully offline execution (`--backend local`). |
| **M2M integration surface** | MCP server (`lean-explore mcp serve`), CLI (`lean-explore`), Python library (`lean-explore` on PyPI), hosted search API, and Claude Code/Codex plugin. |
| **Identity / delegation** | Read-only declaration retrieval; local backend operates with zero credentials and remote backend uses standard client access with no external write permissions. |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **Hybrid Premise Search** | Combines dense semantic embeddings, BM25+ lexical matching, and PageRank over Lean declaration dependency graphs |
| **Multi-Corpus Formal Index** | Covers Mathlib, Batteries, Std, Init, Lean, CSLib, FLT, FormalConjectures, and PhysLean |
| **Dual Remote / Local MCP Backend** | Switch seamlessly between lightweight remote API queries and zero-key offline on-device retrieval (`--backend local`) |
| **Declaration Dependency Traversal** | Returns formal type signatures, source locations, and referenced declarations for agent context |

---

## Autonomy Model

1. Operator installs `lean-explore` (remote or `[local]` with `lean-explore data fetch`) and registers `lean-explore mcp serve` (or the Claude Code/Codex plugin).
2. During formalization or theorem proving, the agent translates informal mathematical concepts into natural-language or type-signature queries.
3. LeanExplore returns ranked Lean 4 declarations with exact names, modules, and signatures.
4. The agent imports and applies the retrieved lemmas in its Lean 4 proof loop (commonly paired with `lean-lsp-mcp`).

---

## Identity and Delegation Model

- Read-only search service; local mode requires no credentials or network calls after `lean-explore data fetch`.
- **Honest boundaries:** Read-only premise retrieval (does not compile or verify proofs itself — pair with `lean-lsp-mcp`, `Kimina Lean Server`, or `Harmonic Aristotle` for kernel verification); no per-agent multi-tenant identity or audit log.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| **MCP** | `lean-explore mcp serve` (remote API or `--backend local`) |
| **CLI & Python SDK** | `pip install lean-explore` (`1.3.0` on PyPI) |
| **Plugin** | Official Claude Code and Codex plugin in the repository |
| **Web UI** | Companion browser search interface at https://www.leanexplore.com/ |

---

## Human-in-the-Loop Support

- Read-only retrieval requires no human confirmation during proof search; humans review the resulting Lean 4 code and imports.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **General web search / GitHub grep** | Returns outdated Mathlib 3/4 snippets, raw HTML docs, or literal substring hits without semantic + dependency-PageRank ranking across modern Lean 4 libraries. |

---

## Use Cases

- Finding obscure Mathlib, PhysLean, or FLT lemma names by natural-language description inside Claude Code or Codex theorem-proving loops.
- Running offline, reproducible premise retrieval for formal-math agents and benchmark evaluations.
