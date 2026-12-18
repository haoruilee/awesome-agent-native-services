# Relate

> **"The agent-native graph database. Make sense of connected data in milliseconds — on a graph you can see, in process, with no infrastructure to run."**

| | |
|---|---|
| **Website** | https://relatedb.ai |
| **Docs** | https://relatedb.ai/docs/llms.txt |
| **GitHub** | https://github.com/relatedb/relate |
| **Stars** | [![GitHub Stars](https://img.shields.io/github/stars/relatedb/relate?style=social)](https://github.com/relatedb/relate) |
| **Classification** | `agent-native` |
| **Category** | [Memory & State Services](README.md) |
| **License** | Apache-2.0 |
| **Latest-month signal** | Checked 2026-12-18: [relatedb.ai](https://relatedb.ai), [relatedb.ai/llms.txt](https://relatedb.ai/llms.txt), [relatedb.ai/skill.md](https://relatedb.ai/skill.md), and [relatedb.ai/.well-known/agent-skills/index.json](https://relatedb.ai/.well-known/agent-skills/index.json) return HTTP 200. [relatedb/relate](https://github.com/relatedb/relate) (by Neo4j) is Apache-2.0, 861 stars, pushed 2026-12-18. |
| **Verified at** | 2026-12-18 |

---

## Official Website

https://relatedb.ai

---

## Official Repo

https://github.com/relatedb/relate

---

## How to Use (Agent Onboarding)

**Interaction pattern:** CLI / Agent Skill / MCP ⚠️ — requires installing the `relate` binary (verified via signed `SHA256SUMS`) or embedding the library; `skill.md` is reference documentation for driving the CLI rather than a standalone self-installer.

**Quickest verified path:**

```bash
# Install the relate skill bundle for your coding agent:
npx skills add https://relatedb.ai --skill relate
# Or once the relate binary is installed:
relate skill install
relate serve --mcp stdio --database ./graph.rl --read-only
```

---

## Agent Skills

**Status:** ✅ Available via `relate skill install`, `npx skills add https://relatedb.ai --skill <name>`, and [`https://relatedb.ai/.well-known/agent-skills/index.json`](https://relatedb.ai/.well-known/agent-skills/index.json)

```bash
npx skills add https://relatedb.ai --skill relate relate-agent-memory relate-graphrag
```

| Skill | What It Teaches the Agent |
|---|---|
| `relate` | Single-binary CLI flags, output envelopes, exit codes, Cypher querying, Python client, and agent safety rules |
| `relate-agent-memory` | Graph schema for long-term agent memory (entities, episodes, bi-temporal facts with provenance, superseding corrections, tool-call audit trail) |
| `relate-graphrag` | Combining Cypher graph traversal with vector similarity search over a local `.rl` store |

---

## MCP

**Status:** ✅ Available (local stdio and HTTP server via `relate serve`)

| Detail | Value |
|---|---|
| **Command** | `relate serve --mcp stdio --database ./graph.rl --read-only` |
| **Transport** | stdio or HTTP (`relate serve` with optional Bearer credential auth) |
| **MCP Docs** | https://relatedb.ai/docs/guides/agents/connect-over-mcp.md |
| **Compatible Clients** | Claude Code, Claude Desktop, Cursor, Codex, Windsurf, Gemini CLI, Cline, OpenCode, Claude Agent SDK |

---

## What It Does

Relate (by Neo4j) is an embedded, in-memory property-graph engine written in Rust that persists as a single `.rl` file (or directory) via an fsync'd WAL and Parquet/JSON snapshots. It speaks openCypher and Cypher 25 (label expressions, quantified path patterns, path selectors, `GROUP BY`, UUIDs, unquoted Unicode identifiers) alongside vector similarity search and geospatial queries, with zero server infrastructure required.

Relate is explicitly engineered for AI agent memory and sandbox analytics: its CLI emits structured envelopes, typed errors, and row caps under agent harnesses (`relate agent-context` prints version-matched flags and exit codes), its docs are published both as Markdown (`llms.txt`) and as a Cypher graph (`graph.cypher` / `graph.json`), and its `relate-agent-memory` skill ships a bi-temporal, provenance-tracked graph schema for episodic and factual recall (`MATCH`).

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | `llms.txt`: *"relate, the embedded Cypher graph database (relatedb.ai) — The agent-native graph database."* Docs include dedicated *"Agent-native by design"* and *"Give an agent a memory"* guides ([llms.txt](https://relatedb.ai/llms.txt), [agent-native.md](https://relatedb.ai/docs/concepts/agent-native.md)) |
| **Agent-specific primitive** | Single-file `.rl` bi-temporal agent memory graph (`relate-agent-memory` with entities, episodes, superseded facts, provenance, and tool-call audit trail), version-pinned `relate agent-context` introspection, agent-harness row caps, and built-in `relate agent-feedback` friction reporting |
| **Autonomy-compatible control plane** | Agents create, query (`MATCH`), snapshot, pull/push Neo4j slices, and serve read-only or writable `.rl` memory files in-process or over local MCP without human intervention |
| **M2M integration surface** | `relate` CLI (structured envelopes & typed exit codes), `relate serve` MCP (stdio and HTTP), HTTP Query API, Bolt protocol, embedded libraries (Rust, Python, JS, Java, Go), `llms.txt`, `.well-known/agent-skills/index.json` |
| **Identity / delegation** | Supports `--read-only` MCP serving by default to prevent unintended writes, optional auth token for `relate serve` HTTP/MCP/Bolt, and provenance + bi-temporal fact superseding inside `relate-agent-memory` |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **Single-file `.rl` graph** | Portable embedded graph store persisted with fsync'd WAL and Parquet/JSON snapshots |
| **Cypher 25 + vector + geo** | Full property-graph traversal (`MATCH`), quantified path patterns, vector similarity, and geospatial queries in one engine |
| **`relate-agent-memory` model** | Structured graph schema tracking entities, episodes, provenance, two time axes, and superseded corrections without destructive deletes |
| **Agent-native CLI & envelopes** | Typed errors, row caps under agent harnesses, and `relate agent-context` self-description |
| **Read-only / authenticated MCP** | `relate serve --mcp stdio --read-only` (or HTTP with token auth) for safe agent querying |

---

## Autonomy Model

```
Operator or build script installs relate binary and agent skill bundle
    ↓
Agent loads relate / relate-agent-memory skill (verified against .well-known/agent-skills/index.json)
    ↓
Agent opens or queries ./graph.rl via CLI or read-only MCP (`relate serve --mcp stdio --read-only`)
    ↓
Episodes, entities, and provenance-linked facts are written and recalled via Cypher MATCH + vector search
    ↓
Snapshots can be committed as .rl files or synced with Neo4j/Aura (`relate pull` / `push`)
```

---

## Identity and Delegation Model

- **Read-only by default in MCP guides**: Every documented coding-agent MCP snippet opens `relate serve` with `--read-only` unless write access is explicitly configured.
- **Transport security**: `relate serve` binds to loopback by default and supports a configured auth credential across HTTP Query API, MCP over HTTP, and Bolt.
- **Provenance & audit**: The `relate-agent-memory` schema models fact provenance, bi-temporal validity (superseding rather than deleting stale facts), and an audit trail of tool calls inside the `.rl` store.
- **Boundary**: Local/embedded graph engine; it does not mint cloud-issued per-agent OAuth identities.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| CLI | `relate` (`query`, `serve`, `skill install`, `agent-context`, `agent-feedback`, `pull`, `push`) |
| MCP | `relate serve --mcp stdio` and HTTP MCP (`--read-only` or writable) |
| Language Bindings | Rust, Python, JavaScript, Java, Go (in-process embedded engine) |
| Wire APIs | HTTP Query API + Neo4j Bolt protocol (`relate serve`) |
| Agent Skills / Discovery | `https://relatedb.ai/skill.md`, `https://relatedb.ai/.well-known/agent-skills/index.json`, `https://relatedb.ai/docs/llms.txt` |

---

## Human-in-the-Loop Support

Local `.rl` graph files are inspectable by humans directly, `relate pull` lets teams freeze golden Neo4j slices for offline testing, and `--read-only` MCP ensures agents cannot mutate production or golden memory files without explicit write grants.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **Server-based graph databases (hosted Neo4j)** | Require running and administering a separate database daemon/cluster rather than an embedded `.rl` file an agent can create, query, commit, and discard in milliseconds |
| **Plain vector stores (FAISS, Chroma)** | Store flat chunk embeddings without multi-hop relationship traversal, bi-temporal fact superseding, or provenance graphs |
| **SQLite** | Tabular relational storage lacks native Cypher pattern matching, quantified path queries, and built-in `relate-agent-memory` / `.well-known/agent-skills` ergonomics |

---

## Use Cases

- **Persistent coding-agent memory** — store code relationships, architecture decisions, and episode/fact provenance in a single committable `.rl` file
- **Local GraphRAG** — combine vector similarity entry points with Cypher graph traversal in one binary without a sidecar DB
- **Ephemeral sandbox analytics** — load JSON/Parquet data into `:memory:`, run graph queries, print JSON results, and exit
