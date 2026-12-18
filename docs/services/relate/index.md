---
title: "Relate | Agent-Native Services"
service_name: "Relate"
description: "The agent-native graph database. Make sense of connected data in milliseconds — on a graph you can see, in process, with no infrastructure to run"
permalink: /services/relate/
page_kind: service
service_slug: "relate"
category_slug: "memory-and-state"
category_label: "Memory & State"
hero_image: "/assets/images/editorial-memory.webp"
image: "/assets/images/editorial-memory.webp"
classification: "agent-native"
dossier_path: "services/memory-and-state/relate.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/memory-and-state/relate.md"
tagline: "The agent-native graph database. Make sense of connected data in milliseconds — on a graph you can see, in process, with no infrastructure to run"
verified_at: "2026-12-18"
website: "https://relatedb.ai"
repository: "https://github.com/relatedb/relate"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Memory &amp; State</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">License</span><span class="service-page__chip-value">Apache-2.0</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">Agent Skill · MCP · CLI · STDIO · http · API</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-18</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://relatedb.ai" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://relatedb.ai/docs/llms.txt" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/relatedb/relate" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/memory-and-state/relate.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

Relate (by Neo4j) is an embedded, in-memory property-graph engine written in Rust that persists as a single `.rl` file (or directory) via an fsync'd WAL and Parquet/JSON snapshots. It speaks openCypher and Cypher 25 (label expressions, quantified path patterns, path selectors, `GROUP BY`, UUIDs, unquoted Unicode identifiers) alongside vector similarity search and geospatial queries, with zero server infrastructure required.

Relate is explicitly engineered for AI agent memory and sandbox analytics: its CLI emits structured envelopes, typed errors, and row caps under agent harnesses (`relate agent-context` prints version-matched flags and exit codes), its docs are published both as Markdown (`llms.txt`) and as a Cypher graph (`graph.cypher` / `graph.json`), and its `relate-agent-memory` skill ships a bi-temporal, provenance-tracked graph schema for episodic and factual recall (`MATCH`).

---

## Agent-facing interfaces

- **Interaction pattern:** CLI / Agent Skill / MCP ⚠️ — requires installing the relate binary (verified via signed SHA256SUMS) or embedding the library; skill.md is reference documentation for driving the CLI rather than a standalone self-installer.
- **Catalog protocols:** Agent Skill, MCP, CLI, STDIO, http, API
- **MCP:** ✅ Available (local stdio and HTTP server via relate serve)
- **Agent Skill:** ✅ Available via relate skill install, npx skills add https://relatedb.ai --skill <name>, and https://relatedb.ai/.well-known/agent-skills/index.json
- **Onboarding type:** `agent-skill`

## How agents onboard

**Interaction pattern:** CLI / Agent Skill / MCP ⚠️ — requires installing the relate binary (verified via signed SHA256SUMS) or embedding the library; skill.md is reference documentation for driving the CLI rather than a standalone self-installer.

```bash
# Install the relate skill bundle for your coding agent:
npx skills add https://relatedb.ai --skill relate
# Or once the relate binary is installed:
relate skill install
relate serve --mcp stdio --database ./graph.rl --read-only
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/memory-and-state/relate.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| CLI | `relate` (`query`, `serve`, `skill install`, `agent-context`, `agent-feedback`, `pull`, `push`) |
| MCP | `relate serve --mcp stdio` and HTTP MCP (`--read-only` or writable) |
| Language Bindings | Rust, Python, JavaScript, Java, Go (in-process embedded engine) |
| Wire APIs | HTTP Query API + Neo4j Bolt protocol (`relate serve`) |
| Agent Skills / Discovery | `https://relatedb.ai/skill.md`, `https://relatedb.ai/.well-known/agent-skills/index.json`, `https://relatedb.ai/docs/llms.txt` |

---

## Verification

Last verified **2026-12-18**.

Sources:
- https://relatedb.ai
- https://relatedb.ai/llms.txt
- https://relatedb.ai/skill.md
- https://relatedb.ai/.well-known/agent-skills/index.json
- https://github.com/relatedb/relate

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/memory-and-state/' | relative_url }}"><small>Collection</small><strong>← Memory &amp; State</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
