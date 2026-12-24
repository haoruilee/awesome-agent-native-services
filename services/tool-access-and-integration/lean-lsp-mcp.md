# lean-lsp-mcp

> **"Lean Theorem Prover MCP"**

| | |
|---|---|
| **Website** | https://github.com/oOo0oOo/lean-lsp-mcp |
| **Docs** | https://github.com/oOo0oOo/lean-lsp-mcp#readme |
| **GitHub** | https://github.com/oOo0oOo/lean-lsp-mcp |
| **Stars** | [![GitHub Stars](https://img.shields.io/github/stars/oOo0oOo/lean-lsp-mcp?style=social)](https://github.com/oOo0oOo/lean-lsp-mcp) |
| **Classification** | `agent-native` |
| **Category** | [Tool Access & Integration Services](README.md) |
| **License** | MIT |
| **URL onboarding** | ⚠️ Local MCP server (`uvx lean-lsp-mcp`) running against a local Lean 4 (`lake`) project; no one-URL cloud join. |
| **Latest-month signal** | Verified 2026-12-24: [GitHub repository](https://github.com/oOo0oOo/lean-lsp-mcp) (590 stars, MIT, pushed `2026-11-03`) and [PyPI `lean-lsp-mcp` 0.33.0](https://pypi.org/project/lean-lsp-mcp/) returned HTTP 200. |
| **Verified at** | 2026-12-24 |

---

## Official Website

https://github.com/oOo0oOo/lean-lsp-mcp

PyPI package: https://pypi.org/project/lean-lsp-mcp/

---

## Official Repo

https://github.com/oOo0oOo/lean-lsp-mcp (MIT; built on [`leanclient`](https://github.com/oOo0oOo/leanclient))

---

## How to Use (Agent Onboarding)

**Interaction pattern:** `Local MCP Server (stdio / Streamable HTTP)` (⚠️ local Lean 4 project & `uv` required)

Ensure the target Lean 4 project is built (`lake build`), then register `lean-lsp-mcp` with any MCP host:

```bash
# Claude Code
claude mcp add lean-lsp -- uvx lean-lsp-mcp
```

```json
{
  "mcpServers": {
    "lean-lsp": {
      "command": "uvx",
      "args": ["lean-lsp-mcp"]
    }
  }
}
```

---

## Agent Skills

**Status:** ⚠️ No separate `SKILL.md` bundled in the repository

Tool descriptions and workflow guidance are exposed directly through MCP tool schemas; community Lean 4 agent skills commonly pair with `lean-lsp-mcp`.

---

## MCP

**Status:** ✅ Available

| Detail | Value |
|---|---|
| **MCP Repo** | https://github.com/oOo0oOo/lean-lsp-mcp |
| **Package** | `lean-lsp-mcp` (`0.33.0` on PyPI, launched via `uvx lean-lsp-mcp`) |
| **Transport** | stdio (default) or HTTP |
| **Auth** | Local process (no API key required for local Lean LSP; optional external premise-search tools hit public Mathlib search endpoints) |
| **Compatible Clients** | Claude Code, Cursor, VS Code, Codex, and any stdio/HTTP MCP client |

---

## What It Does

`lean-lsp-mcp` bridges coding and reasoning AI agents directly to a live Lean 4 Language Server Protocol (LSP) session via `leanclient`. Instead of blindly editing `.lean` files and running slow full-project builds, an agent inspects exact tactic proof states (`lean_goal`, `lean_term_goal`), reads real-time compiler diagnostics and hover types, tests multiple candidate tactics in one call without mutating the file, and queries external Mathlib theorem-search engines (`LeanSearch`, `Loogle`, `Lean Finder`, and `Lean Hammer`).

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | README opens with *"MCP server that allows agentic interaction with the Lean theorem prover via the Language Server Protocol using leanclient. This server provides a range of tools for LLM agents to understand, analyze and interact with Lean projects."* (https://github.com/oOo0oOo/lean-lsp-mcp) |
| **Agent-specific primitive** | Structured proof-state inspection (`lean_goal` / `lean_term_goal`), compiler diagnostics at arbitrary cursor positions, speculative multi-tactic probing, and integrated Mathlib premise search (`LeanSearch`, `Loogle`, `Lean Finder`, `Lean Hammer`) in one MCP surface. |
| **Autonomy-compatible control plane** | Once connected to a local Lean workspace, an agent iterates autonomously through lemma discovery, tactic probing, and compiler verification with zero human clicks; constrained to the local project workspace. |
| **M2M integration surface** | Native MCP server (`uvx lean-lsp-mcp`, stdio & HTTP) returning structured JSON diagnostics and proof states. |
| **Identity / delegation** | Local zero-key stdio tool executing within the developer's local workspace and OS user permissions; no separate per-agent identity or cloud audit log. |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **Proof State & Term Goal Inspection** | Queries the Lean 4 LSP for remaining proof goals and expected term types at any line/column |
| **Live Compiler Diagnostics & Hover** | Fetches type-checker errors, warnings, and hover documentation without a full `lake build` |
| **Multi-Tactic Probing** | Tests multiple candidate tactic snippets at a proof position and reports which close or advance the goal |
| **Integrated Mathlib Premise Search** | Calls `LeanSearch`, `Loogle`, `Lean Finder`, and `Lean Hammer` directly from the same MCP server |

---

## Autonomy Model

1. A human builds the Lean 4 workspace (`lake build`) and registers `uvx lean-lsp-mcp` in the MCP host.
2. The agent inspects diagnostics and proof goals at `sorry` locations in a `.lean` file.
3. When stuck, the agent queries `LeanSearch` / `Loogle` / `Lean Finder` through the same MCP server to locate Mathlib lemmas and tests candidate tactics.
4. The agent writes verified tactic steps back to the file and confirms zero errors and zero `sorry` warnings via live LSP diagnostics.

---

## Identity and Delegation Model

- Runs locally under the host user's OS process and filesystem scope; no cloud account or API key is required for local LSP operations.
- **Honest boundaries:** Local developer tool rather than a multi-tenant hosted service; no per-agent credential isolation or centralized audit trail; optional external theorem-search tools send query strings to public third-party search services (`LeanSearch`, `Loogle`, etc.).

---

## Protocol Surface

| Interface | Detail |
|---|---|
| **MCP** | `uvx lean-lsp-mcp` over stdio (or HTTP transport) |
| **LSP Bridge** | Connects directly to the local Lean 4 language server via `leanclient` |
| **External Search Connectors** | Built-in tool wrappers for `LeanSearch`, `Loogle`, `Lean Finder`, and `Lean Hammer` |

---

## Human-in-the-Loop Support

- Works inside standard coding-agent hosts (Claude Code, Cursor, VS Code), where file edits and terminal actions follow the host's approval policy while read-only LSP inspection runs freely.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **VS Code Lean 4 Infoview** | Designed for a human cursor hovering inside an IDE pane; not directly queryable as a structured tool call by a headless or terminal AI agent. |
| **Plain shell `lake build`** | Slow batch compilation that does not expose interactive per-position tactic proof states, hover types, or integrated Mathlib premise search. |

---

## Use Cases

- Empowering Claude Code, Cursor, or custom reasoning agents (such as Ax-Prover-style loops) to formalize mathematics and prove Lean 4 theorems interactively.
- Automating Mathlib lemma lookup and proof repair in formal-verification repositories.
