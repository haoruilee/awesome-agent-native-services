# RustXNG

> **"Fast, self-hosted metasearch and web extraction infrastructure for humans and AI agents, written in Rust."**

| | |
|---|---|
| **Website** | https://github.com/RustXNG/RustXNG |
| **Docs** | https://github.com/RustXNG/RustXNG#http-api-and-mcp |
| **GitHub** | https://github.com/RustXNG/RustXNG |
| **Stars** | [![GitHub Stars](https://img.shields.io/github/stars/RustXNG/RustXNG?style=social)](https://github.com/RustXNG/RustXNG) |
| **Classification** | `agent-native` |
| **Category** | [Search & Web Intelligence Services](README.md) |
| **License** | AGPL-3.0 |
| **Latest-month signal** | Checked 2026-12-18: [RustXNG/RustXNG](https://github.com/RustXNG/RustXNG) returns HTTP 200, AGPL-3.0, 1,020 stars, pushed 2026-12-18, latest release `v0.70.1` (2026-12-17). |
| **Verified at** | 2026-12-18 |

---

## Official Website

https://github.com/RustXNG/RustXNG

---

## Official Repo

https://github.com/RustXNG/RustXNG

---

## How to Use (Agent Onboarding)

**Interaction pattern:** CLI / Self-hosted MCP ⚠️ — requires installing the `rustxng` binary or running its Docker container locally/on a server.

**Quickest verified path:**

```bash
cargo install rustxng --locked
# or Docker:
docker run --rm -p 127.0.0.1:29483:29483 -e SEARXNG_PORT=29483 ghcr.io/rustxng/rustxng:0.70.1 --bind 0.0.0.0 --port 29483
```

Then start the built-in stdio MCP server (`rustxng mcp`), or query the HTTP API (`GET /search?q=...&format=json`, `POST /mcp` when `mcp.http = true`).

---

## Agent Skills

**Status:** ⚠️ Not yet published as an `npx skills add` package.

Search community skills: `npx clawhub@latest search rustxng`. See https://agentskills.io/specification to contribute one.

---

## MCP

**Status:** ✅ Available (built-in stdio and optional Streamable HTTP)

| Detail | Value |
|---|---|
| **Command** | `rustxng mcp` (stdio) or `POST /mcp` (`[mcp] http = true`) |
| **Transport** | stdio and Streamable HTTP (optional `mcp.auth_token` Bearer auth + `mcp.allowed_hosts`) |
| **Tools** | Read-only `search` (ranked results + snippets + optional `explain`), `read_page` (session-scoped passages with `offset`/`next_offset`), `scrape_page` (Markdown, metadata, links, records, fingerprint) |
| **Token Budgets** | Supports `tokenizer` (`cl100k_base` / `o200k_base`) and `max_payload_tokens` caps on `structuredContent` |

---

## What It Does

RustXNG is a single-binary AGPL-3.0 metasearch and web grounding engine written in Rust, inspired by SearXNG and built for AI agents as well as human operators. It merges ranked results from multiple upstream search providers (configured via `--profile`), supports an optional local Tantivy index (with crawl and Wikipedia dump import for zero-external-network search), and converts pages into clean Markdown, links, JSON-LD, definition lists, and tables via `/scrape`, `/crawl`, `/map`, and `/extract`.

For agent workflows, RustXNG ships a read-only MCP server over both stdio (`rustxng mcp`) and Streamable HTTP (`POST /mcp`) with exact tokenizer-aware `max_payload_tokens` payload budgeting, query-narrowed passage retrieval (`read_page`), `explain=1` ranking breakdowns, and strict fetch guardrails (loopback default binding, RFC 9309 `robots.txt` enforcement, and public-IP checks on every fetch and redirect).

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | README: *"Fast, self-hosted metasearch and web extraction infrastructure for humans and AI agents, written in Rust."* GitHub description: *"Self-hosted metasearch and grounding engine for AI agents, based on SearXNG."* ([GitHub](https://github.com/RustXNG/RustXNG)) |
| **Agent-specific primitive** | Tokenizer-budgeted MCP tools (`cl100k_base`/`o200k_base` + `max_payload_tokens`), session-constrained `read_page` (only fetches URLs returned by `search` in the same session, with `offset`/`next_offset` pagination and query-focused passages), `explain=1` score/query-understanding JSON, and unified `/scrape`/`/crawl`/`/map`/`/extract` Markdown extraction |
| **Autonomy-compatible control plane** | Agents search, narrow passages, scrape Markdown, and query local Tantivy indexes autonomously with zero per-call human intervention, bounded by SSRF checks, `robots.txt`, `max_results_per_domain`, and token limits |
| **M2M integration surface** | Built-in MCP (stdio + Streamable HTTP with `auth_token`), REST API (`/search`, `/scrape`, `/crawl`, `/map`, `/extract`, `/healthz`, `/readyz`, `/stats`, `/metrics`), and Rust crate/CLI (`--check-config`, `--check-engines`) |
| **Identity / delegation** | Loopback-only default bind (`127.0.0.1`), `mcp.auth_token` Bearer auth + `mcp.allowed_hosts` validation for non-loopback HTTP MCP, and session-scoped URL allow-binding (`read_page`/`scrape_page` cannot read arbitrary URLs outside `search` results) |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **Metasearch (`GET /search`, `search`)** | Merges multiple search engines into one ranked JSON list with per-engine health/suspension reporting and `explain=1` score breakdowns |
| **Web extraction (`/scrape`, `/crawl`, `/map`, `/extract`)** | Structure-preserving Markdown, sitemap discovery, bounded robots-compliant crawls, and JSON-LD/table extraction |
| **Session-scoped `read_page`** | Returns query-focused passages (default 4,000 chars, up to 20,000 with `offset`/`next_offset`) strictly from URLs discovered via `search` in the current session |
| **Tokenizer-aware payload caps** | Enforces `max_payload_tokens` (`cl100k_base` or `o200k_base`) on MCP `structuredContent` |
| **Local Tantivy index** | Optional local search index populated from crawls or Wikipedia dumps requiring no external search engines |

---

## Autonomy Model

```
Operator starts rustxng locally or in Docker (or agent invokes `rustxng mcp` via stdio)
    ↓
Agent calls `search` (optionally with `explain: true` and `max_payload_tokens`)
    ↓
Agent calls `read_page` or `scrape_page` on a returned search URL (SSRF + robots.txt checked)
    ↓
RustXNG returns Markdown, structured tables/JSON-LD, or paginated passages within the token budget
```

---

## Identity and Delegation Model

- **Session-bound URL scope**: Over MCP, `read_page` and `scrape_page` are restricted to URLs returned by `search` within the same session rather than acting as an open arbitrary-URL fetcher.
- **Network & host guardrails**: Binds to `127.0.0.1` by default, checks destination and every redirect against non-public IP ranges, enforces RFC 9309 `robots.txt`, and checks `mcp.auth_token` + `mcp.allowed_hosts` when exposed over HTTP.
- **Boundary**: Self-hosted engine without multi-tenant cloud user accounts or external per-agent OAuth issuance.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| MCP | `rustxng mcp` (stdio) and `POST /mcp` (Streamable HTTP with `auth_token` and `max_payload_tokens`) |
| HTTP API | `/search`, `/scrape`, `/crawl`, `/map`, `/extract`, `/healthz`, `/readyz`, `/stats`, `/metrics` |
| CLI | `rustxng` (`--bind`, `--port`, `--profile`, `--check-config`, `--check-engines`, `mcp`) |
| Container | `ghcr.io/rustxng/rustxng:0.70.1` (AMD64 / ARM64) |

---

## Human-in-the-Loop Support

Once installed and configured (`--profile`, optional `mcp.auth_token`), searches and extractions run autonomously; operators verify configuration pre-flight via `--check-config` / `--check-engines` and inspect `/healthz`, `/readyz`, `/stats`, and `/metrics` (plus an optional web search UI).

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **Stock SearXNG** | Built primarily as a human meta-search web app without built-in `/scrape`/`/crawl`/`/extract` Markdown extraction, Tantivy local indexing, or tokenizer-budgeted MCP `read_page` tools |
| **Plain `curl` / `BeautifulSoup`** | Has no multi-engine metasearch merging, redirect SSRF protection, query-narrowed passage extraction, or token-capped MCP responses |
| **Cloud-only search APIs** | Cannot run offline/air-gapped on a local Tantivy + Wikipedia index or keep all search and fetch traffic strictly on self-hosted loopback infrastructure |

---

## Use Cases

- **Private agent web grounding** — give Claude Code, Codex, or local agents web search and Markdown page reading with zero external telemetry
- **Token-budgeted research loops** — cap MCP responses cleanly via `max_payload_tokens` and `read_page` passage offsets
- **Offline / internal corpus grounding** — search crawled docs or Wikipedia dumps from a local Tantivy index when outbound internet access is disabled
